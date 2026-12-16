#!/usr/bin/env python3
"""Generate the site's 1200x630 Open Graph / social preview card.

_includes/seo.html uses images/og-image.png as the preview image for every page
that has no header image, so this card is what LinkedIn, Slack, X, etc. show
when someone shares a link to the site. Upstream academicpages ships an
"Academic Pages" branded card here; this version replaces it with a personal
card in the site's Aggie maroon palette (colors from
_sass/theme/_maroon_light.scss) and the sidebar avatar.

Usage:
    python scripts/make-og-image.py

Writes images/og-image.png. Requires Pillow and a TrueType font. Fonts are
looked up in FONT_DIR (default: C:/Windows/Fonts on Windows, else
/usr/share/fonts/truetype/dejavu); the first family found wins, in the order
Segoe UI, DejaVu Sans, Liberation Sans, Arial. Output is byte-reproducible for
a given Pillow version and font file. The committed card was generated on
Windows with Segoe UI and Pillow 10.1.0.

Edit the text constants below when the role or focus changes.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --- card text (keep in sync with author.bio / description in _config.yml) ---
NAME = "Sonjoy Kumar Paul"
ROLE_LINES = ["Ph.D. Student, Computer Science & Engineering", "Texas A&M University"]
TOPICS = ["Cybersecurity", "Cognitive Security", "Brainwave Privacy"]
DOMAIN = "sonjoyp.github.io"
AVATAR = os.path.join(REPO_ROOT, "images", "Sonjoy_Paul.jpg")

# --- palette: maroon light theme ---
W, H = 1200, 630
BG = (250, 248, 246)          # --global-bg-color  #faf8f6
MAROON = (80, 0, 0)           # --maroon           #500000
TEXT = (43, 43, 43)           # --global-text-color #2b2b2b
GREY = (107, 107, 107)        # --global-text-color-light #6b6b6b
TINT = (247, 235, 236)        # --maroon-callout-bg #f7ebec
RULE = (230, 224, 222)

DEFAULT_FONT_DIR = "C:/Windows/Fonts" if sys.platform == "win32" else "/usr/share/fonts/truetype/dejavu"
FONT_DIR = os.environ.get("FONT_DIR", DEFAULT_FONT_DIR)
# (regular, bold) file names, tried in order
FONT_FAMILIES = [
    ("segoeui.ttf", "segoeuib.ttf"),
    ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf"),
    ("LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf"),
    ("arial.ttf", "arialbd.ttf"),
]


def font(size, bold=False):
    for regular, heavy in FONT_FAMILIES:
        p = os.path.join(FONT_DIR, heavy if bold else regular)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    # Fail loudly: Pillow's bitmap fallback font would silently produce an
    # unreadable card.
    raise FileNotFoundError(f"no supported TrueType font in FONT_DIR={FONT_DIR!r}")


def circular_avatar(path, diameter):
    """Center-crop the photo to a square, then mask it to a circle."""
    im = Image.open(path).convert("RGB")
    side = min(im.size)
    left = (im.width - side) // 2
    top = (im.height - side) // 4   # bias toward the top so the face stays centered
    im = im.crop((left, top, left + side, top + side)).resize((diameter, diameter), Image.Resampling.LANCZOS)
    # Draw the mask at 4x and downsample for a smooth edge.
    big = Image.new("L", (diameter * 4, diameter * 4), 0)
    ImageDraw.Draw(big).ellipse([0, 0, diameter * 4 - 1, diameter * 4 - 1], fill=255)
    mask = big.resize((diameter, diameter), Image.Resampling.LANCZOS)
    return im, mask


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # maroon band on the left edge, echoing the sidebar card's accent
    d.rectangle([0, 0, 14, H], fill=MAROON)

    # avatar with a maroon ring
    dia, ring = 300, 6
    ax, ay = 80, (H - dia) // 2
    d.ellipse([ax - ring, ay - ring, ax + dia + ring, ay + dia + ring], fill=MAROON)
    face, mask = circular_avatar(AVATAR, dia)
    img.paste(face, (ax, ay), mask)

    # text block
    x = ax + dia + 70
    f_name = font(64, bold=True)
    f_role = font(30)
    f_pill = font(24, bold=True)
    f_domain = font(26, bold=True)

    y = 120
    d.text((x, y), NAME, font=f_name, fill=MAROON)
    y += 92
    for line in ROLE_LINES:
        d.text((x, y), line, font=f_role, fill=TEXT)
        y += 44

    y += 22
    d.line([x, y, W - 70, y], fill=RULE, width=2)
    y += 30

    px = x
    for t in TOPICS:
        fw = d.textlength(t, font=f_pill) + 40
        if px + fw > W - 70:
            px = x
            y += 62
        d.rounded_rectangle([px, y, px + fw, y + 48], radius=24, fill=TINT)
        d.text((px + 20, y + 9), t, font=f_pill, fill=MAROON)
        px += fw + 14

    # domain chip, bottom-right of the text block
    dw = d.textlength(DOMAIN, font=f_domain) + 48
    d.rounded_rectangle([x, H - 110, x + dw, H - 62], radius=24, fill=MAROON)
    d.text((x + 24, H - 104), DOMAIN, font=f_domain, fill=(255, 255, 255))

    out = os.path.join(REPO_ROOT, "images", "og-image.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", os.path.normpath(out), img.size)


if __name__ == "__main__":
    main()
