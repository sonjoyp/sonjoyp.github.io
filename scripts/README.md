# scripts/

Utility scripts for the Academic Pages template.

## `make-og-image.py`

Generates the default Open Graph / social preview image at
`images/og-image.png` (1200x630 PNG) used by `_includes/seo.html` when a page
does not define its own header image. This is the card shown when a link to the
site is shared on LinkedIn, Slack, X, etc. Upstream's version draws an
"Academic Pages" card; this one draws a personal card (name, role, research
topics, domain, avatar) in the maroon theme colors. Edit the text constants at
the top of the script when the role or focus changes, then rerun it.

```
python scripts/make-og-image.py
```

Requirements:

- Python 3 with [Pillow](https://python-pillow.org) (`pip install Pillow`)
- A TrueType font in `FONT_DIR` (default `C:/Windows/Fonts` on Windows,
  `/usr/share/fonts/truetype/dejavu` elsewhere). Tried in order: Segoe UI,
  DejaVu Sans, Liberation Sans, Arial. The script stops with an error if none
  is found.
- The avatar at `images/Sonjoy_Paul.jpg` (the sidebar photo)

The output is byte-reproducible for a given Pillow version and font file, and is
committed to the repo, so the build itself does not need Pillow. The committed
card was generated on Windows with Segoe UI and Pillow 10.1.0.
