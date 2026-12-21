# ag-grabber

Mirrors Fortinet administration guides (public PDFs on docs.fortinet.com) as
chapter-split Markdown, for the shared knowledge server alongside
[og-grabber](https://github.com/ZYQ9/og-grabber) (ordering guides) and
[ds-grabber](https://github.com/ZYQ9/ds-grabber) (datasheets).

## Run it

```bash
uv sync                      # requests, pymupdf
python ag_grabber.py         # every guide in products.json
python ag_grabber.py --list-only
python ag_grabber.py --force # reconvert even if the PDF is unchanged
python -m unittest discover -s tests
```

Add products or versions in `products.json`. `slug` is the docs.fortinet.com
product path (`/product/<slug>/<minor>`); the latest patch of each minor is used.

## Output

```
admin_guides/
  manifest.json                  versions, PDF ETag/sha256, per-file hashes
  fortigate/7.6/
    README.md                    chapters in order
    sd-wan/index.md              chapter intro + its sections in order
    sd-wan/sd-wan-rules.md       one file per level-2 bookmark
```

Each file has front matter (product, version, chapter, title, page range,
source PDF) and `<!-- page N -->` markers, so a citation is `source_pdf#page=N`.
Paths use the minor version, so git diffs show what changed between patches.

## How it works

- Discovery reads docs.fortinet.com with a 2 s delay (its `robots.txt`
  `Crawl-delay`). The site returns HTTP 500 to non-browser user agents, so a
  browser user agent is sent, as og-grabber does.
- An unchanged PDF ETag skips the download. PDFs are deleted after conversion.
- `ag_convert.py` splits on the PDF bookmarks and reads the PDF's own fonts:
  Consolas 9.0 lines are CLI blocks (indentation kept); bold text, or any
  text 11.5 pt or larger, is a heading (FortiSwitchOS guides have no bold
  font). Tables are rebuilt from the filled cell rectangles Fortinet draws;
  a one-column box (a note) becomes a `>` quote. Page headers and footers
  are dropped. FortiOS 7.6.9 (4,852 pages) converts in about 10 s.
- Output is staged in the system temp folder and synced in file by file,
  because OneDrive locks folders it is uploading and blocks folder renames.

Current set (`products.json`): FortiOS, FortiSwitchOS, FortiAP (FortiWiFi
and FortiAP Configuration Guide), FortiManager, FortiAnalyzer; 8.0 and 7.6
of each. 10 guides, 16,708 pages, 28 MB of Markdown.
