#!/usr/bin/env python3
"""ag-grabber: mirror Fortinet administration guides as chapter-split Markdown.

For each guide and minor version in products.json:
  1. find the latest patch on docs.fortinet.com/product/<slug>/<minor>
  2. find the guide's PDF link on its document page
  3. skip it if the PDF's ETag matches manifest.json (no download)
  4. otherwise download, hash, convert with ag_convert.py, delete the PDF
  5. record versions, hashes and per-file text hashes in manifest.json

Output: admin_guides/<slug>/<minor>/... (paths stay stable across patch
releases, so git diffs show what changed between, say, 7.6.8 and 7.6.9).

Usage:
    python ag_grabber.py                 # everything in products.json
    python ag_grabber.py --only fortigate
    python ag_grabber.py --force         # convert even if unchanged
    python ag_grabber.py --list-only     # discovery only
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests

import ag_convert

ROOT = Path(__file__).resolve().parent
PRODUCTS_FILE = ROOT / "products.json"
OUTPUT_ROOT = ROOT / "admin_guides"
MANIFEST_FILE = OUTPUT_ROOT / "manifest.json"

DOCS = "https://docs.fortinet.com"
# docs.fortinet.com answers HTTP 500 to non-browser user agents (checked
# 2026-12-20), so this matches og-grabber's browser user agent.
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}
CRAWL_DELAY = 2.0  # robots.txt: Crawl-delay: 2
ALLOWED_PDF_HOSTS = {"fortinetweb.s3.amazonaws.com", "docs.fortinet.com"}
PLACEHOLDER_PATCH = 90  # e.g. 7.6.99 is listed but links to the latest real patch


class Docs:
    """docs.fortinet.com session that honours the crawl delay."""

    def __init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
        self.last = 0.0

    def get(self, url: str) -> str:
        wait = CRAWL_DELAY - (time.time() - self.last)
        if wait > 0:
            time.sleep(wait)
        response = self.session.get(url, timeout=60)
        self.last = time.time()
        response.raise_for_status()
        return response.text


def version_key(version: str) -> list[int]:
    return [int(part) for part in version.split(".")]


def latest_patch(html: str, slug: str, minor: str, guide: str) -> str | None:
    pattern = rf"/document/{re.escape(slug)}/({re.escape(minor)}\.\d+)/{re.escape(guide)}\b"
    versions = {v for v in re.findall(pattern, html)
                if int(v.rsplit(".", 1)[1]) < PLACEHOLDER_PATCH}
    return max(versions, key=version_key) if versions else None


def find_pdf_url(html: str, page_url: str) -> str | None:
    links = re.findall(r"""href=["']([^"']+\.pdf)["']""", html, flags=re.I)
    links += re.findall(r"https?://[^\"'\s<>]+\.pdf", html, flags=re.I)
    for link in links:
        url = urljoin(page_url, link)
        parsed = urlparse(url)
        if parsed.scheme == "https" and parsed.hostname in ALLOWED_PDF_HOSTS:
            return url
    return None


def discover(docs: Docs, entry: dict, minor: str) -> dict:
    slug, guide = entry["slug"], entry["guide"]
    product_url = f"{DOCS}/product/{slug}/{minor}"
    version = latest_patch(docs.get(product_url), slug, minor, guide)
    if not version:
        raise RuntimeError(f"No {guide} found for {slug} {minor} at {product_url}")
    guide_url = f"{DOCS}/document/{slug}/{version}/{guide}"
    pdf_url = find_pdf_url(docs.get(guide_url), guide_url)
    if not pdf_url:
        raise RuntimeError(f"No PDF link on {guide_url}")
    if version not in Path(urlparse(pdf_url).path).name:
        print(f"  note: PDF name {Path(pdf_url).name} does not mention {version}")
    return {"product": entry["product"], "slug": slug, "guide": guide,
            "guide_title": entry.get("guide_title", guide), "minor": minor,
            "version": version, "guide_url": guide_url, "pdf_url": pdf_url}


def head(url: str) -> dict:
    response = requests.head(url, headers=HEADERS, timeout=60, allow_redirects=True)
    response.raise_for_status()
    return {"etag": response.headers.get("ETag", "").strip('"'),
            "last_modified": response.headers.get("Last-Modified", ""),
            "size": int(response.headers.get("Content-Length", 0) or 0)}


def download(url: str, path: Path) -> str:
    digest = hashlib.sha256()
    with requests.get(url, headers=HEADERS, timeout=300, stream=True) as response:
        response.raise_for_status()
        with path.open("wb") as handle:
            for chunk in response.iter_content(1 << 20):
                handle.write(chunk)
                digest.update(chunk)
    return digest.hexdigest()


def load_manifest() -> dict:
    if MANIFEST_FILE.exists():
        return json.loads(MANIFEST_FILE.read_text(encoding="utf-8"))
    return {"guides": {}}


def save_manifest(manifest: dict) -> None:
    MANIFEST_FILE.parent.mkdir(parents=True, exist_ok=True)
    manifest["generated"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    MANIFEST_FILE.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                             encoding="utf-8", newline="\n")


def process(info: dict, manifest: dict, force: bool) -> str:
    key = f"{info['slug']}/{info['guide']}/{info['minor']}"
    out_dir = OUTPUT_ROOT / info["slug"] / info["minor"]
    old = manifest["guides"].get(key, {})
    remote = head(info["pdf_url"])

    unchanged = (old.get("version") == info["version"] and old.get("etag") == remote["etag"]
                 and remote["etag"] and out_dir.exists())
    if unchanged and not force:
        return "unchanged (same ETag)"

    with tempfile.TemporaryDirectory() as tmp:
        pdf = Path(tmp) / Path(urlparse(info["pdf_url"]).path).name
        started = time.time()
        pdf_sha = download(info["pdf_url"], pdf)
        fetched = time.time() - started
        if (not force and old.get("pdf_sha256") == pdf_sha
                and old.get("version") == info["version"] and out_dir.exists()):
            old.update(etag=remote["etag"], last_modified=remote["last_modified"])
            return "unchanged (same PDF hash; ETag updated)"
        meta = {"product": info["product"], "version": info["version"],
                "guide": info["guide_title"], "pdf_url": info["pdf_url"],
                "guide_url": info["guide_url"]}
        result = ag_convert.convert(pdf, out_dir, meta)

    old_files = old.get("files", {})
    changed = sum(1 for path, sha in result["files"].items() if old_files.get(path) != sha)
    removed = sum(1 for path in old_files if path not in result["files"])
    manifest["guides"][key] = {
        **{k: info[k] for k in ("product", "slug", "guide", "minor", "version",
                                "guide_url", "pdf_url")},
        "etag": remote["etag"], "last_modified": remote["last_modified"],
        "pdf_bytes": remote["size"], "pdf_sha256": pdf_sha, "pages": result["pages"],
        "bookmarks": result["bookmarks"],
        "unmatched_bookmarks": result["unmatched_bookmarks"],
        "converted_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "files": result["files"],
    }
    return (f"converted {info['version']}: {result['pages']} pages -> "
            f"{len(result['files'])} files ({changed} new/changed, {removed} removed); "
            f"download {fetched:.0f}s, convert {result['seconds']}s")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", help="limit to one product slug, e.g. fortigate")
    parser.add_argument("--force", action="store_true", help="convert even if unchanged")
    parser.add_argument("--list-only", action="store_true", help="discover, don't download")
    args = parser.parse_args()

    entries = json.loads(PRODUCTS_FILE.read_text(encoding="utf-8"))["guides"]
    if args.only:
        entries = [e for e in entries if e["slug"] == args.only]
    docs, manifest, failures = Docs(), load_manifest(), 0
    for entry in entries:
        for minor in entry["minors"]:
            label = f"{entry['product']} {minor} {entry['guide']}"
            try:
                info = discover(docs, entry, minor)
                print(f"{label}: latest {info['version']} -> {info['pdf_url']}")
                if not args.list_only:
                    print(f"  {process(info, manifest, args.force)}")
                    save_manifest(manifest)
            except (requests.RequestException, RuntimeError, OSError) as error:
                failures += 1
                print(f"{label}: FAILED - {error}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
