import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import ag_convert as ac  # noqa: E402
import ag_grabber as ag  # noqa: E402


def el(kind, text, y0, x0=57.0, size=None):
    element = {"kind": kind, "text": text, "x0": x0, "y0": y0, "y1": y0 + 11}
    if size:
        element["size"] = size
    return element


class HelperTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(ac.slugify("User & Authentication"), "user-and-authentication")
        self.assertEqual(ac.slugify("SD-WAN"), "sd-wan")
        self.assertEqual(ac.slugify("!!!"), "section")

    def test_truncated_bookmark_matches_full_heading(self):
        self.assertTrue(ac.title_matches(
            "Interfaces in non-management VDOMs as the source IP address of the DNS condit...",
            "Interfaces in non-management VDOMs as the source IP address of the DNS conditional forwarding"))
        self.assertFalse(ac.title_matches("Network...", "Network settings"))  # prefix too short
        self.assertTrue(ac.title_matches("SD-WAN  rules", "sd-wan rules"))

    def test_join_lines_keeps_cli_tokens_whole(self):
        self.assertEqual(ac.join_lines("the `minimum-sla-`", "`meet-members` is met"),
                         "the `minimum-sla-meet-members` is met")
        self.assertEqual(ac.join_lines("set hold-", "down-time"), "set hold-down-time")
        self.assertEqual(ac.join_lines("one", "two"), "one two")

    def test_redact_secrets(self):
        self.assertEqual(ac.redact_secrets('set access-key "LTAIKmERWEuEOChg"'),
                         'set access-key "<alibaba-access-key-id>"')
        self.assertEqual(ac.redact_secrets('set access-key "AKIAIJNKE75ANVN5AEQA"'),
                         'set access-key "<aws-access-key-id>"')
        self.assertEqual(ac.redact_secrets("set secret-key xxxxx"), "set secret-key xxxxx")

    def test_inline_markdown(self):
        spans = [{"text": "Set ", "font": "Inter-Regular", "flags": 0},
                 {"text": "status ", "font": "Consolas", "flags": 0},
                 {"text": "to enable", "font": "Inter-Bold", "flags": 16}]
        self.assertEqual(ac.inline_markdown(spans), "Set `status` **to enable**")

    def test_table_markdown_escapes_pipes(self):
        self.assertEqual(ac.table_markdown([["a|b", None], ["c", "d\ne"]]),
                         "| a\\|b |  |\n|---|---|\n| c | d e |")


class TableTests(unittest.TestCase):
    @staticmethod
    def line(text, x0, y0):
        return {"bbox": (x0, y0, x0 + 40, y0 + 10),
                "spans": [{"text": text, "font": "Inter-Regular", "flags": 0, "size": 9.5}]}

    def test_note_touching_table_is_split_off_as_quote(self):
        R = ac.pymupdf.Rect
        note = [R(57, 100, 90, 140), R(90, 100, 555, 140)]       # icon cell + text cell
        table = [R(57, 140, 206, 160), R(206, 140, 555, 160),     # header row
                 R(57, 160, 206, 180), R(206, 160, 555, 180)]
        group = note + table
        self.assertEqual(len(ac.table_clusters(group)), 1)       # they touch
        lines = [self.line("Note text", 100, 110),
                 self.line("Name", 60, 145), self.line("Value", 210, 145),
                 self.line("a", 60, 165), self.line("b", 210, 165)]
        self.assertEqual(ac.build_table(group, lines),
                         "> Note text\n\n| Name | Value |\n|---|---|\n| a | b |")

    def test_single_wide_box_is_not_a_table(self):
        R = ac.pymupdf.Rect
        self.assertEqual(ac.table_clusters([R(57, 100, 555, 200)]), [])  # CLI background


class BuilderTests(unittest.TestCase):
    toc = [(1, "Chapter", 1), (2, "Section A", 1), (3, "Sub", 2), (2, "Section B", 2)]

    def build(self, pages):
        builder = ac.Builder(self.toc)
        for number, elements in pages:
            builder.add_page(number, elements)
        return builder

    def test_splits_on_bookmarks_and_indents_cli(self):
        builder = self.build([
            (1, [el("heading", "Chapter", 60, size=18.0),
                 el("text", "Intro.", 90),
                 el("heading", "Section A", 120, size=18.0),
                 el("code", "config system sdwan", 150, x0=81),
                 el("code", "set status enable", 162, x0=101)]),
            (2, [el("code", "end", 60, x0=81),
                 el("heading", "Sub", 90, size=12.0),
                 el("heading", "Section B", 130, size=18.0),
                 el("text", "B text", 160)]),
        ])
        sections = builder.finish()
        self.assertEqual([(s.level, s.title) for s in sections],
                         [(1, "Chapter"), (2, "Section A"), (2, "Section B")])
        body = "\n".join(sections[1].lines)
        self.assertIn("```\nconfig system sdwan\n    set status enable\nend\n```", body)
        self.assertIn("<!-- page 2 -->", body.split("```")[-1])  # marker after the block
        self.assertIn("## Sub", body)
        self.assertEqual(sections[1].end_page, 2)
        self.assertEqual(builder.forced, [])

    def test_missing_heading_is_placed_at_page_start(self):
        builder = self.build([
            (1, [el("heading", "Chapter", 60, size=18.0), el("heading", "Section A", 90, size=18.0)]),
            (2, [el("text", "no headings here", 60)]),
            (3, [el("text", "more", 60)]),
        ])
        builder.finish()
        self.assertEqual(builder.forced, ["p2 L3 Sub", "p2 L2 Section B"])

    def test_table_continued_on_next_page_is_merged(self):
        builder = ac.Builder([(1, "Chapter", 1)])
        builder.add_page(1, [el("heading", "Chapter", 60, size=18.0),
                             el("table", "| a | b |\n|---|---|\n| c | d |", 90)])
        builder.add_page(2, [el("table", "| e | f |\n|---|---|", 60)])
        lines = builder.finish()[0].lines
        self.assertIn("| a | b |\n|---|---|\n| c | d |\n| e | f |", lines)


class DiscoveryTests(unittest.TestCase):
    def test_latest_patch_skips_placeholder(self):
        html = " ".join(f'href="/document/fortigate/7.6.{p}/administration-guide"'
                        for p in (0, 2, 10, 9, 99))
        html += ' href="/document/fortigate/7.4.8/administration-guide"'
        self.assertEqual(ag.latest_patch(html, "fortigate", "7.6", "administration-guide"), "7.6.10")
        self.assertIsNone(ag.latest_patch(html, "fortigate", "7.2", "administration-guide"))

    def test_pdf_url_only_from_allowed_hosts(self):
        html = ('<a href="https://evil.example.com/x.pdf">x</a>'
                '<a href="https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/'
                'abc/FortiOS-7.6.9-Administration_Guide.pdf">pdf</a>')
        self.assertTrue(ag.find_pdf_url(html, "https://docs.fortinet.com/x").endswith(
            "FortiOS-7.6.9-Administration_Guide.pdf"))
        self.assertIsNone(ag.find_pdf_url('<a href="http://docs.fortinet.com/a.pdf">', "https://docs.fortinet.com/"))


if __name__ == "__main__":
    unittest.main()
