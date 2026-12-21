#!/usr/bin/env python3
"""Convert a Fortinet administration guide PDF into chapter-split Markdown.

Layout written to OUT_DIR:
    README.md                    guide index (chapters in order)
    <chapter-slug>/index.md      chapter intro + its sections in order
    <chapter-slug>/<section>.md  one file per level-2 bookmark; level-3+
                                 bookmarks become headings inside it

The PDF's bookmark outline decides the split. Text is read from the PDF's
own fonts (pymupdf, no OCR), so it is fast:
  - Consolas 9.0 lines are CLI blocks, kept line by line with indentation
  - bold Inter lines are headings; bookmark titles are matched to them
  - page header (chapter name) and footer (guide name, page, Fortinet Inc.)
    are dropped
  - each page starts with <!-- page N --> so chunks can cite pdf#page=N

Usage:
    python ag_convert.py PDF OUT_DIR --product FortiOS --version 7.6.9 \
        --pdf-url URL --guide-url URL [--workers N]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf

HEADER_MAX_Y = 55.0       # running header (chapter name) sits at y≈39
FOOTER_MIN_Y = 735.0      # footer lines sit at y≈741 and y≈756
CODE_FONT = "Consolas"
CODE_BLOCK_MAX_SIZE = 9.3  # 9.0 = CLI block; 9.5 = inline command in prose
INDENT_PT_PER_SPACE = 5.0  # CLI blocks indent 20 pt per level -> 4 spaces
PARA_GAP = 5.0             # vertical gap (pt) that starts a new paragraph
HEADING_MIN_SIZE = 9.9     # bold Inter at 10, 12, 18 pt = headings
LARGE_HEADING_SIZE = 11.5  # any font this size or larger = heading
PAGES_PER_TASK = 50


# ---------------------------------------------------------------- helpers
def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip().casefold()


def title_matches(bookmark: str, heading: str) -> bool:
    """Bookmark titles over ~80 characters are cut short and end in '...'."""
    bookmark, heading = norm(bookmark), norm(heading)
    if bookmark.endswith("..."):
        prefix = bookmark[:-3].rstrip()
        return len(prefix) >= 20 and heading.startswith(prefix)
    return bookmark == heading


def slugify(text: str) -> str:
    text = text.casefold().replace("&", " and ")
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return text[:80].rstrip("-") or "section"


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def is_bold(span: dict) -> bool:
    return bool(span["flags"] & 16) or "Bold" in span["font"]


def is_code_font(span: dict) -> bool:
    return span["font"].startswith(CODE_FONT)


def is_heading(spans: list[dict]) -> bool:
    """Bold text at 10 pt or more, or any text at 11.5 pt or more.

    FortiOS, FortiManager and FortiAnalyzer guides use bold Inter headings.
    FortiSwitchOS uses Microsoft Sans Serif, which has no bold, so its
    headings are only larger (12-27 pt against 9.5 pt body text).
    """
    if any(is_code_font(s) for s in spans):
        return False
    size = max(s["size"] for s in spans)
    return ((all(is_bold(s) for s in spans) and size >= HEADING_MIN_SIZE)
            or min(s["size"] for s in spans) >= LARGE_HEADING_SIZE)


def inline_markdown(spans: list[dict]) -> str:
    """Render spans with `code`, **bold** and *italic* marks."""
    parts: list[list[str]] = []
    for span in spans:
        text = span["text"]
        if not text or span["font"].startswith("Wingdings"):
            continue
        if is_code_font(span):
            style = "code"
        elif is_bold(span):
            style = "bold"
        elif "Italic" in span["font"]:
            style = "italic"
        else:
            style = ""
        if parts and parts[-1][0] == style:
            parts[-1][1] += text
        else:
            parts.append([style, text])
    out = []
    for style, text in parts:
        core = text.strip()
        if not style or not core:
            out.append(text)
            continue
        mark = {"code": "`", "bold": "**", "italic": "*"}[style]
        lead = text[: len(text) - len(text.lstrip())]
        trail = text[len(text.rstrip()):]
        out.append(f"{lead}{mark}{core}{mark}{trail}")
    return "".join(out)


def join_lines(previous: str, following: str) -> str:
    """Join two wrapped lines of one paragraph.

    A trailing hyphen means a CLI token was split (min-sla- / meet-members),
    so no space is added; an inline-code span split the same way is fused.
    """
    if previous.endswith("-`") and following.startswith("`"):
        return previous[:-1] + following[1:]
    if previous.endswith("-"):
        return previous + following
    return f"{previous} {following}"


def clean_cell(cell) -> str:
    return re.sub(r"\s+", " ", (cell or "")).replace("|", "\\|").strip()


def table_markdown(rows: list[list]) -> str:
    rows = [[clean_cell(c) for c in row] for row in rows]
    rows = [row for row in rows if any(row)]
    if not rows:
        return ""
    width = max(len(row) for row in rows)
    rows = [row + [""] * (width - len(row)) for row in rows]
    lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
    lines += ["| " + " | ".join(row) + " |" for row in rows[1:]]
    return "\n".join(lines)


# ------------------------------------------------------ page extraction
# Fortinet guides draw every table cell as a filled rectangle, and cells in
# a row touch side by side. CLI blocks also sit on a filled rectangle, but a
# single full-width one. So a table is a group of touching filled rectangles
# with at least two side by side. This replaces pymupdf's find_tables(),
# which took ~0.3 s a page (≈20 min for FortiOS) and fought over all cores.
def filled_cells(page) -> list:
    cells = []
    for drawing in page.get_drawings():
        rect = drawing["rect"]
        if (drawing.get("fill") is not None and drawing.get("color") is None
                and HEADER_MAX_Y < rect.y0 < FOOTER_MIN_Y
                and rect.width > 5 and rect.height > 5):
            cells.append(pymupdf.Rect(rect))
    return cells


def table_clusters(cells: list) -> list[list]:
    """Group touching cells; keep groups with two cells side by side."""
    parent = list(range(len(cells)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, a in enumerate(cells):
        grown = a + (-1, -1, 1, 1)
        for j in range(i + 1, len(cells)):
            if grown.intersects(cells[j]):
                parent[find(i)] = find(j)
    groups: dict[int, list] = {}
    for i, cell in enumerate(cells):
        groups.setdefault(find(i), []).append(cell)

    def side_by_side(group: list) -> bool:
        return any(abs(a.y0 - b.y0) < 1 and abs(a.x1 - b.x0) < 1.5
                   for a in group for b in group if a is not b)

    return [g for g in groups.values() if len(g) >= 2 and side_by_side(g)]


def cell_text(cell, lines: list[dict]) -> str:
    parts = []
    for line in lines:
        x0, y0, x1, y1 = line["bbox"]
        if cell.contains(pymupdf.Point((x0 + x1) / 2, (y0 + y1) / 2)):
            spans = [s for s in line["spans"] if s["text"]]
            text = inline_markdown(spans).strip()
            if spans and spans[0]["font"].startswith("Wingdings"):
                text = "• " + text
            parts.append(text)
    return " ".join(p for p in parts if p)


def build_table(group: list, lines: list[dict]) -> str:
    """Turn a group of touching cells into Markdown tables or notes.

    Rows are cells sharing a top edge. The group is split wherever the row's
    column layout changes, because a note box (icon cell + text cell) can
    touch the table under it. Empty columns are dropped, and a part left
    with one column (a note) becomes a quote.
    """
    rows: dict[int, list] = {}
    for cell in group:
        rows.setdefault(round(cell.y0), []).append(cell)
    bands: list[list[list]] = []
    previous_layout = None
    for top in sorted(rows):
        row = sorted(rows[top], key=lambda c: c.x0)
        layout = tuple(round(c.x0) for c in row)
        if layout != previous_layout:
            bands.append([])
            previous_layout = layout
        bands[-1].append(row)

    pieces = []
    for band in bands:
        grid = [[cell_text(cell, lines) for cell in row] for row in band]
        keep = [i for i in range(len(grid[0])) if any(row[i] for row in grid)]
        grid = [[row[i] for i in keep] for row in grid]
        grid = [row for row in grid if any(row)]
        if not grid:
            continue
        if len(keep) == 1:
            pieces.append("\n>\n".join(f"> {row[0]}" for row in grid))
        else:
            pieces.append(table_markdown(grid))
    return "\n\n".join(p for p in pieces if p)


def extract_page(page) -> list[dict]:
    """Return the page's content as ordered elements (no header/footer)."""
    elements: list[dict] = []
    all_lines = [line for block in page.get_text("dict")["blocks"]
                 for line in block.get("lines", [])
                 if any(s["text"].strip() for s in line["spans"])]

    table_boxes = []
    for group in table_clusters(filled_cells(page)):
        box = pymupdf.Rect(group[0])
        for cell in group[1:]:
            box |= cell
        markdown = build_table(group, all_lines)
        if markdown:
            table_boxes.append(box)
            elements.append({"kind": "table", "x0": box.x0, "y0": box.y0,
                             "y1": box.y1, "text": markdown})

    for line in all_lines:
        x0, y0, x1, y1 = line["bbox"]
        if y0 < HEADER_MAX_Y or y0 > FOOTER_MIN_Y:
            continue
        center = pymupdf.Point((x0 + x1) / 2, (y0 + y1) / 2)
        if any(box.contains(center) for box in table_boxes):
            continue
        spans = [s for s in line["spans"] if s["text"]]
        visible = [s for s in spans if s["text"].strip()]
        base = {"x0": x0, "y0": y0, "y1": y1}
        if all(is_code_font(s) and s["size"] < CODE_BLOCK_MAX_SIZE for s in visible):
            text = "".join(s["text"] for s in spans).rstrip()
            elements.append({**base, "kind": "code", "text": text})
        elif visible[0]["font"].startswith("Wingdings"):
            rest = spans[spans.index(visible[0]) + 1:]
            elements.append({**base, "kind": "bullet",
                             "text": inline_markdown(rest).strip()})
        elif is_heading(visible):
            size = round(max(s["size"] for s in visible), 1)
            text = re.sub(r"\s+", " ", "".join(s["text"] for s in spans)).strip()
            elements.append({**base, "kind": "heading", "size": size, "text": text})
        else:
            elements.append({**base, "kind": "text",
                             "text": inline_markdown(spans).strip()})

    elements.sort(key=lambda e: (round(e["y0"], 1), e["x0"]))
    return merge_wrapped_headings(elements)


def merge_wrapped_headings(elements: list[dict]) -> list[dict]:
    """Join a heading that wraps onto a second line."""
    merged: list[dict] = []
    for element in elements:
        prev = merged[-1] if merged else None
        if (prev and element["kind"] == "heading" and prev["kind"] == "heading"
                and prev["size"] == element["size"]
                and element["y0"] - prev["y1"] < 4):
            joiner = "" if prev["text"].endswith("-") else " "
            prev["text"] = f"{prev['text']}{joiner}{element['text']}"
            prev["y1"] = element["y1"]
        else:
            merged.append(element)
    return merged


def _extract_range(task: tuple[str, int, int]) -> list[tuple[int, list[dict]]]:
    path, start, stop = task
    doc = pymupdf.open(path)
    return [(number + 1, extract_page(doc[number])) for number in range(start, stop)]


def extract_pages(path: str, page_count: int, first_page: int, workers: int):
    """Yield (page_number, elements) in page order, in parallel."""
    tasks = [(path, start, min(start + PAGES_PER_TASK, page_count))
             for start in range(first_page - 1, page_count, PAGES_PER_TASK)]
    if workers <= 1:
        for task in tasks:
            yield from _extract_range(task)
        return
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(_extract_range, tasks):
            yield from result


# -------------------------------------------------------------- assembly
@dataclass
class Section:
    level: int                 # 1 = chapter (index.md), 2 = section file
    title: str
    chapter: str
    start_page: int
    end_page: int = 0
    lines: list[str] = field(default_factory=list)


class Builder:
    """Turn page elements into Sections, splitting on bookmark titles."""

    def __init__(self, toc: list[tuple[int, str, int]]):
        self.toc = toc
        self.ptr = 0
        self.sections: list[Section] = []
        self.current: Section | None = None
        self.chapter = ""
        self.para: dict | None = None
        self.code: list[tuple[float, str]] | None = None
        self.pending_marker: str | None = None
        self.forced: list[str] = []
        self.page = 0

    # -- output helpers
    def _emit(self, text: str) -> None:
        if self.current is not None:
            self.current.lines.append(text)
            self.current.end_page = self.page

    def flush_para(self) -> None:
        if self.para:
            prefix = "- " if self.para["kind"] == "bullet" else ""
            self._emit(prefix + self.para["text"])
            self._emit("")
        self.para = None

    def flush_code(self) -> None:
        if self.code:
            base = min(x for x, _ in self.code)
            self._emit("```")
            for x, text in self.code:
                spaces = round((x - base) / INDENT_PT_PER_SPACE)
                self._emit(" " * spaces + text.lstrip())
            self._emit("```")
            self._emit("")
        self.code = None
        if self.pending_marker:
            self._emit(self.pending_marker)
            self.pending_marker = None

    def flush(self) -> None:
        self.flush_para()
        self.flush_code()

    # -- bookmarks
    def start_entry(self, entry: tuple[int, str, int], forced: bool = False) -> None:
        self.flush()
        level, title, page = entry
        if forced:
            self.forced.append(f"p{page} L{level} {title}")
        if level <= 2:
            if level == 1:
                self.chapter = title
            self.current = Section(level, title, self.chapter, self.page, self.page)
            self.sections.append(self.current)
            self._emit(f"# {title}")
            self._emit("")
            self._emit(f"<!-- page {self.page} -->")
            self._emit("")
        else:
            self._emit("#" * (level - 1) + f" {title}")
            self._emit("")

    def match_heading(self, text: str) -> bool:
        """Match a heading to the next bookmark (tolerates 2 missed ones)."""
        for ahead in range(3):
            index = self.ptr + ahead
            if index >= len(self.toc):
                return False
            level, title, page = self.toc[index]
            if page > self.page:
                return False
            if title_matches(title, text):
                for skipped in self.toc[self.ptr:index]:
                    self.start_entry(skipped, forced=True)
                self.start_entry(self.toc[index])
                self.ptr = index + 1
                return True
        return False

    # -- main loop
    def add_page(self, page: int, elements: list[dict]) -> None:
        self.page = page
        # Bookmarks whose page has already passed without a matching heading.
        while self.ptr < len(self.toc) and self.toc[self.ptr][2] < page:
            self.start_entry(self.toc[self.ptr], forced=True)
            self.ptr += 1

        marker = f"<!-- page {page} -->"
        if self.code is not None:
            self.pending_marker = marker
        else:
            self.flush_para()
            self._emit(marker)
            self._emit("")

        skip_next = False
        for index, element in enumerate(elements):
            if skip_next:
                skip_next = False
                continue
            kind = element["kind"]
            if kind == "heading":
                if self.match_heading(element["text"]):
                    continue
                # A title can continue in a smaller label on the next line,
                # e.g. "...using FortiAI" (18 pt) + "EXAMPLE" (14.4 pt).
                following = elements[index + 1] if index + 1 < len(elements) else None
                if (following and following["kind"] == "heading"
                        and self.match_heading(f"{element['text']} {following['text']}")):
                    skip_next = True
                    continue
            if kind == "code":
                self.flush_para()
                if self.code is None:
                    self.code = []
                self.code.append((element["x0"], element["text"]))
                continue
            self.flush_code()
            if kind == "heading":
                self.flush_para()
                if element["size"] >= 11.5:
                    self._emit(f"### {element['text']}")
                else:
                    self._emit(f"**{element['text']}**")
                self._emit("")
            elif kind == "table":
                self.flush_para()
                if not self.continue_table(element["text"]):
                    self._emit(element["text"])
                    self._emit("")
            elif kind == "bullet":
                self.flush_para()
                self.para = dict(element)
            else:  # text
                if (self.para and element["y0"] - self.para["y1"] < PARA_GAP):
                    self.para["text"] = join_lines(self.para["text"], element["text"])
                    self.para["y1"] = element["y1"]
                else:
                    self.flush_para()
                    self.para = dict(element)

    def continue_table(self, markdown: str) -> bool:
        """Append a table that continues from the previous page.

        If only page markers sit between this table and the previous one and
        the column counts match, add the rows (the new part has no real
        header) and move the page marker below the merged table.
        """
        if self.current is None:
            return False
        lines = self.current.lines
        i = len(lines) - 1
        markers = []
        while i >= 0 and (not lines[i].strip() or lines[i].startswith("<!-- page")):
            if lines[i].startswith("<!-- page"):
                markers.append(lines[i])
            i -= 1
        new_rows = markdown.split("\n")
        if i < 0 or not markers or not lines[i].startswith("|"):
            return False
        last_row = lines[i].rsplit("\n", 1)[-1]
        if last_row.count(" | ") != new_rows[0].count(" | "):
            return False
        lines[i] = "\n".join([lines[i], new_rows[0], *new_rows[2:]])
        del lines[i + 1:]
        lines.append("")
        for marker in reversed(markers):
            lines.extend([marker, ""])
        self.current.end_page = self.page
        return True

    def finish(self) -> list[Section]:
        self.flush()
        return self.sections


# ---------------------------------------------------------------- output
# The guides' CLI examples hold sample cloud key IDs in real key formats.
# They are not live keys, but secret scanners flag them, so mask them.
SECRET_PATTERNS = [
    (re.compile(r"\bLTAI[A-Za-z0-9]{12,30}\b"), "<alibaba-access-key-id>"),
    (re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"), "<aws-access-key-id>"),
]


def redact_secrets(text: str) -> str:
    for pattern, placeholder in SECRET_PATTERNS:
        text = pattern.sub(placeholder, text)
    return text


def front_matter(fields: dict) -> str:
    lines = ["---"]
    for key, value in fields.items():
        lines.append(f"{key}: {json.dumps(value, ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def unique(slug: str, used: set[str]) -> str:
    candidate, n = slug, 2
    while candidate in used:
        candidate, n = f"{slug}-{n}", n + 1
    used.add(candidate)
    return candidate


def tidy(lines: list[str]) -> str:
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def write_output(sections: list[Section], out_dir: Path, meta: dict) -> dict[str, str]:
    """Write Markdown into out_dir. Returns path -> sha256.

    Files are staged in the system temp folder, outside any synced folder,
    then synced into out_dir file by file (see sync_dir).
    """
    staging = Path(tempfile.mkdtemp(prefix="ag-convert-"))

    chapters: list[dict] = []
    chapter_slugs: set[str] = set()
    for section in sections:
        if section.level == 1 or not chapters:
            slug = unique(slugify(section.chapter or section.title), chapter_slugs)
            chapters.append({"slug": slug, "title": section.chapter or section.title,
                             "index": section if section.level == 1 else None,
                             "children": [], "used": {"index"}})
        if section.level == 2:
            chapters[-1]["children"].append(section)

    files: dict[str, str] = {}

    def write(rel: str, text: str) -> None:
        text = redact_secrets(text)
        path = staging / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        files[rel] = sha256_text(text)

    guide_index = [f"# {meta['product']} {meta['version']} {meta['guide']}", "",
                   f"Source: [{meta['pdf_url']}]({meta['pdf_url']})", ""]
    for chapter in chapters:
        index = chapter["index"]
        child_links = []
        for child in chapter["children"]:
            slug = unique(slugify(child.title), chapter["used"])
            rel = f"{chapter['slug']}/{slug}.md"
            fields = {**base_fields(meta), "chapter": chapter["title"], "title": child.title,
                      "pages": [child.start_page, child.end_page]}
            write(rel, front_matter(fields) + tidy(child.lines))
            child_links.append(f"- [{child.title}]({slug}.md) (p. {child.start_page})")

        start = index.start_page if index else chapter["children"][0].start_page
        end = index.end_page if index else start
        body = tidy(index.lines) if index else f"# {chapter['title']}\n"
        if child_links:
            body += "\n## Sections\n\n" + "\n".join(child_links) + "\n"
        fields = {**base_fields(meta), "chapter": chapter["title"], "title": chapter["title"],
                  "pages": [start, end]}
        write(f"{chapter['slug']}/index.md", front_matter(fields) + body)
        guide_index.append(f"- [{chapter['title']}]({chapter['slug']}/index.md) (p. {start})")

    write("README.md", "\n".join(guide_index) + "\n")
    try:
        sync_dir(staging, out_dir)
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    return files


def sync_dir(staging: Path, out_dir: Path) -> None:
    """Make out_dir match staging without renaming folders.

    Sync clients such as OneDrive briefly lock folders they are uploading,
    so renaming or deleting a whole folder there fails with "Access is
    denied". Only changed files are written, files that are gone are
    deleted, and then empty folders are removed.
    """
    fresh = {p.relative_to(staging) for p in staging.rglob("*") if p.is_file()}
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in [p for p in out_dir.rglob("*") if p.is_file()]:
        if old.relative_to(out_dir) not in fresh:
            old.unlink()
    for rel in sorted(fresh):
        source, target = staging / rel, out_dir / rel
        if target.exists() and target.read_bytes() == source.read_bytes():
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    for folder in sorted((p for p in out_dir.rglob("*") if p.is_dir()), reverse=True):
        if not any(folder.iterdir()):
            folder.rmdir()


def base_fields(meta: dict) -> dict:
    return {"product": meta["product"], "version": meta["version"], "guide": meta["guide"],
            "source_pdf": meta["pdf_url"], "source_page": meta.get("guide_url", "")}


# ------------------------------------------------------------------ main
def convert(pdf_path: Path, out_dir: Path, meta: dict, workers: int | None = None) -> dict:
    started = time.time()
    doc = pymupdf.open(pdf_path)
    toc = [(level, title.strip(), page) for level, title, page in doc.get_toc() if page > 0]
    if not toc:
        raise RuntimeError(f"{pdf_path.name} has no bookmark outline; cannot split it.")
    page_count = doc.page_count
    doc.close()

    workers = workers or min(8, max(1, (os.cpu_count() or 2) - 1))
    builder = Builder(toc)
    for page, elements in extract_pages(str(pdf_path), page_count, toc[0][2], workers):
        builder.add_page(page, elements)
    sections = builder.finish()
    files = write_output(sections, out_dir, meta)

    return {
        "pages": page_count,
        "bookmarks": len(toc),
        "files": files,
        "unmatched_bookmarks": builder.forced,
        "seconds": round(time.time() - started, 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("out_dir", type=Path)
    parser.add_argument("--product", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--guide", default="Administration Guide")
    parser.add_argument("--pdf-url", default="")
    parser.add_argument("--guide-url", default="")
    parser.add_argument("--workers", type=int, default=None)
    args = parser.parse_args()

    meta = {"product": args.product, "version": args.version, "guide": args.guide,
            "pdf_url": args.pdf_url or args.pdf.name, "guide_url": args.guide_url}
    result = convert(args.pdf, args.out_dir, meta, args.workers)
    size = sum((args.out_dir / rel).stat().st_size for rel in result["files"])
    print(f"{result['pages']} pages, {result['bookmarks']} bookmarks -> "
          f"{len(result['files'])} files, {size / 1e6:.1f} MB in {result['seconds']} s")
    if result["unmatched_bookmarks"]:
        print(f"{len(result['unmatched_bookmarks'])} bookmarks placed at page start "
              f"(no matching heading):")
        for item in result["unmatched_bookmarks"][:20]:
            print(f"  {item}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
