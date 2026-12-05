#!/usr/bin/env python3
"""Render the entry image for make.fun news-image-20261204.

One 1024x1024 front-page image summing up Friday 4 December 2026's
world news. Deterministic: same input, same bytes (PIL PNG encoding is
deterministic for identical pixels; no timestamps are embedded).

Run:  python3 render.py [--out entry.png]
Requires Pillow on the build machine only. The submitted program is
main.py, which only copies the rendered entry.png (stdlib only).
"""

import argparse
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 40

PAPER = (250, 246, 238)
NAVY = (16, 36, 62)
GOLD = (232, 181, 74)
GOLD_DARK = (201, 162, 39)
INK = (22, 21, 19)
DECK = (74, 70, 64)
RULE = (216, 210, 196)
FOOT = (110, 106, 98)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, fnt, max_width, max_lines=2):
    """Greedy-wrap `text` to `max_width` using `fnt`; at most `max_lines`."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill, canvas_w=W):
    draw.text((canvas_w / 2, y), text, font=fnt, fill=fill, anchor="ma")


# ---------------- pictograms (white on a coloured tile) ----------------

def icon_burst(d, cx, cy, s):
    """Explosion starburst."""
    pts = []
    for i in range(24):
        r = s if i % 2 == 0 else s * 0.45
        a = math.pi * i / 12 - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(255, 210, 63))
    d.ellipse([cx - s * 0.28, cy - s * 0.28, cx + s * 0.28, cy + s * 0.28],
              fill=(255, 255, 255))


def icon_mine(d, cx, cy, s):
    """Sea mine: spiked circle."""
    for i in range(8):
        a = math.pi * i / 4
        x1, y1 = cx + s * 0.55 * math.cos(a), cy + s * 0.55 * math.sin(a)
        x2, y2 = cx + s * 0.95 * math.cos(a), cy + s * 0.95 * math.sin(a)
        d.line([x1, y1, x2, y2], fill=(255, 255, 255), width=5)
    d.ellipse([cx - s * 0.55, cy - s * 0.55, cx + s * 0.55, cy + s * 0.55],
              fill=(255, 255, 255))
    d.ellipse([cx - s * 0.2, cy - s * 0.32, cx + s * 0.05, cy - s * 0.07],
              fill=(30, 60, 70))


def icon_chip(d, cx, cy, s):
    """Microchip."""
    w = s * 1.15
    d.rounded_rectangle([cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2],
                        radius=6, outline=(255, 255, 255), width=5)
    d.rectangle([cx - s * 0.32, cy - s * 0.32, cx + s * 0.32, cy + s * 0.32],
                fill=(255, 255, 255))
    for i in (-1, 0, 1):
        off = i * s * 0.42
        d.line([cx + off, cy - w / 2 - 10, cx + off, cy - w / 2], fill=(255, 255, 255), width=4)
        d.line([cx + off, cy + w / 2, cx + off, cy + w / 2 + 10], fill=(255, 255, 255), width=4)
        d.line([cx - w / 2 - 10, cy + off, cx - w / 2, cy + off], fill=(255, 255, 255), width=4)
        d.line([cx + w / 2, cy + off, cx + w / 2 + 10, cy + off], fill=(255, 255, 255), width=4)


def icon_atom(d, cx, cy, s):
    """Atom: nucleus + two orbits."""
    d.ellipse([cx - s * 0.95, cy - s * 0.34, cx + s * 0.95, cy + s * 0.34],
              outline=(255, 255, 255), width=4)
    d.ellipse([cx - s * 0.34, cy - s * 0.95, cx + s * 0.34, cy + s * 0.95],
              outline=(255, 255, 255), width=4)
    d.ellipse([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22],
              fill=(255, 255, 255))


def icon_ballot(d, cx, cy, s):
    """Ballot box with a check."""
    d.rectangle([cx - s * 0.62, cy - s * 0.1, cx + s * 0.62, cy + s * 0.62],
                outline=(255, 255, 255), width=5)
    d.line([cx - s * 0.62, cy - s * 0.1, cx + s * 0.62, cy - s * 0.1],
           fill=(255, 255, 255), width=5)
    d.line([cx - s * 0.45, cy - s * 0.02, cx - s * 0.12, cy + s * 0.3,
            cx + s * 0.55, cy - s * 0.45], fill=(255, 210, 63), width=7, joint="curve")


def icon_scales(d, cx, cy, s):
    """Scales of justice."""
    d.line([cx, cy - s * 0.8, cx, cy + s * 0.7], fill=(255, 255, 255), width=5)
    d.line([cx - s * 0.8, cy - s * 0.55, cx + s * 0.8, cy - s * 0.55],
           fill=(255, 255, 255), width=5)
    d.line([cx - s * 0.45, cy + s * 0.7, cx + s * 0.45, cy + s * 0.7],
           fill=(255, 255, 255), width=5)
    for sx in (-1, 1):
        px = cx + sx * s * 0.8
        d.line([px, cy - s * 0.55, px - s * 0.3, cy - s * 0.05], fill=(255, 255, 255), width=3)
        d.line([px, cy - s * 0.55, px + s * 0.3, cy - s * 0.05], fill=(255, 255, 255), width=3)
        d.polygon([(px - s * 0.34, cy - s * 0.05), (px + s * 0.34, cy - s * 0.05),
                   (px, cy + s * 0.28)], fill=(255, 210, 63))


ICONS = {
    "burst": icon_burst,
    "mine": icon_mine,
    "chip": icon_chip,
    "atom": icon_atom,
    "ballot": icon_ballot,
    "scales": icon_scales,
}

# ---------------- stories: (icon, colour, kicker, headline, deck) ----------------
# Every fact below was verified against Reuters / AP / WSJ / USA Today
# reporting of 4 December 2026 (see stories.md).
# Note: the Huang headline in stories.md ends ", transcript shows" — that
# version is 953 px at 28 pt bold, past the 840 px column, so the headline
# here drops those two words; the deck below keeps the transcript detail.

LEAD = ("burst", (179, 38, 30), "SAROV · RUSSIA",
        ["Blast at Russia's nuclear arms lab kills 5"],
        "Gunpowder charge detonates at Sarov; Moscow says no radiation leaked.")

STORIES = [
    ("mine", (14, 124, 123), "STRAIT OF HORMUZ · ENERGY",
     "F-16 down over Hormuz; drone boat saves pilot",
     "Pilot saved by drone boat; Iran says three tankers hit mines the same day."),
    ("scales", (146, 64, 14), "WASHINGTON · ECONOMY",
     "US sheds 6,000 jobs; unemployment dips to 4%",
     "November payrolls miss forecasts badly; wage growth stays weak."),
    ("chip", (30, 122, 52), "WASHINGTON · TECH",
     "Huang dodged House questions 260 times",
     "\"I do not recall\" 138 times, \"I don't know\" 122; Nvidia delays its quarterly filing."),
    ("atom", (29, 78, 216), "PHOENIX · TECH",
     "TSMC to invest another $100 billion in the US",
     "Chipmaker's pledge now $365 billion; Trump breaks ground in Arizona."),
    ("ballot", (109, 40, 217), "CARACAS · POLITICS",
     "Venezuela's exiled election winner comes home",
     "González back in Caracas after two years; greeted by Machado."),
]

ALSO_TODAY = (
    "40 nations vow tougher shadow-fleet crackdown  •  "
    "At least 62 killed in Papua riots, police say  •  "
    "Trump signs 63 pardons and commutations"
)

FOOTER_SOURCES = ("Sources: Reuters · Associated Press · The Wall Street Journal · "
                  "USA Today — 4 December 2026")
FOOTER_NOTE = "Every story above happened, or was first reported, on 4 December 2026."


def tile(draw, x, y, size, colour, icon):
    draw.rectangle([x, y, x + size, y + size], fill=colour)
    ICONS[icon](draw, x + size / 2, y + size / 2, size * 0.32)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 150], fill=NAVY)
    draw_center(d, 24, "THE WORLD IN ONE DAY", font(SERIF_BOLD, 52), (255, 255, 255))
    d.line([W / 2 - 130, 98, W / 2 + 130, 98], fill=GOLD_DARK, width=3)
    draw_center(d, 108, "FRIDAY · 4 DECEMBER 2026", font(SANS_BOLD, 33), GOLD)

    # ---- lead story ----
    colour, kicker, headline_lines, deck = LEAD[1], LEAD[2], LEAD[3], LEAD[4]
    tile(d, MARGIN, 168, 104, LEAD[1], LEAD[0])
    d.text((168, 170), kicker, font=font(SANS_BOLD, 20), fill=colour)
    yy = 196
    for ln in headline_lines:
        d.text((168, yy), ln, font=font(SANS_BOLD, 33), fill=INK)
        yy += 38
    d.text((168, 274), deck, font=font(SANS, 20), fill=DECK)

    # ---- divider ----
    d.line([MARGIN, 312, W - MARGIN, 312], fill=RULE, width=2)

    # ---- five stories ----
    y = 326
    row_h = 96
    for icon, colour, kicker, headline, deck in STORIES:
        tile(d, MARGIN, y + 4, 80, colour, icon)
        d.text((144, y + 2), kicker, font=font(SANS_BOLD, 18), fill=colour)
        d.text((144, y + 24), headline, font=font(SANS_BOLD, 28), fill=INK)
        d.text((144, y + 56), deck, font=font(SANS, 20), fill=DECK)
        y += row_h

    # ---- divider ----
    d.line([MARGIN, 818, W - MARGIN, 818], fill=RULE, width=2)

    # ---- also today ----
    d.text((MARGIN, 832), "ALSO TODAY", font=font(SANS_BOLD, 19), fill=NAVY)
    lines = fit_lines(d, ALSO_TODAY, font(SANS, 19), W - 2 * MARGIN, max_lines=2)
    yy = 858
    for ln in lines:
        d.text((MARGIN, yy), ln, font=font(SANS, 19), fill=INK)
        yy += 25

    # ---- footer ----
    d.line([MARGIN, 922, W - MARGIN, 922], fill=RULE, width=2)
    draw_center(d, 936, FOOTER_SOURCES, font(SANS, 16), FOOT)
    draw_center(d, 960, FOOTER_NOTE, font(SANS, 15), FOOT)

    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="entry.png")
    args = ap.parse_args()
    img = render()
    img.save(args.out, format="PNG", optimize=True)
    print(f"wrote {args.out}: {img.size[0]}x{img.size[1]}, "
          f"{Path(args.out).stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
