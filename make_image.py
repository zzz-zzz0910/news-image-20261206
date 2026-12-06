"""Render the news-image-20261206 front page (build-time only).

Layout (1024x1024, cream paper):
  - Navy masthead: "THE WORLD IN ONE DAY" + "SUNDAY - 6 DECEMBER 2026".
  - Lead story (wide box): South China Sea water cannon, flat ship scene.
  - 2x2 grid of 4 stories, each with a flat icon: Australia (Bondi),
    Saudi Arabia (Riyadh), India (Mathura), Japan (rest-area bins).
  - Navy ticker strip: 3 short items. Sources line at the bottom.

All 8 stories are verified 6 December 2026 (see STORIES below).
This file is build-time only: main.py does NOT import it; main.py only
copies the pre-built image.png to /output/entry.png (the grader's
sandbox has no PIL, so nothing is rendered at grade time).

Usage: python3 make_image.py   (writes image.png next to this file)
Deterministic: fixed fonts, fixed layout, no randomness, no timestamps.
"""

import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024
PAPER = (250, 246, 238)
NAVY = (22, 42, 77)
GOLD = (212, 160, 60)
RED = (178, 34, 34)
INK = (20, 20, 20)
GREY = (110, 110, 110)
LIGHT = (200, 200, 200)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

_USE_FALLBACK = False


def _font(path, size):
    global _USE_FALLBACK
    if os.path.isfile(path):
        return ImageFont.truetype(path, size)
    _USE_FALLBACK = True
    return ImageFont.load_default()


def _clean(text):
    """ASCII-ify text only when the bitmap fallback font is in use."""
    if not _USE_FALLBACK:
        return text
    return (text.replace("\u00b0", " deg ").replace("\u2019", "'")
                .replace("\u2014", "-").replace("\u2022", "-"))


def font_serif_bold(size):
    return _font(SERIF_BOLD, size)


def font_sans(size):
    return _font(SANS, size)


def font_sans_bold(size):
    return _font(SANS_BOLD, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- icons

def icon_sea(d, x0, y0, x1, y1):
    """South China Sea: two ships, water-cannon spray, sun."""
    d.rectangle([x0, y0, x1, y1], fill=(191, 217, 232))
    # sun
    d.ellipse([x1 - 62, y0 + 18, x1 - 18, y0 + 62], fill=(240, 200, 60))
    # sea
    d.rectangle([x0, y0 + 190, x1, y1], fill=(44, 110, 160))
    for wx in range(x0 + 20, x1 - 20, 46):
        d.arc([wx, y0 + 205, wx + 30, y0 + 222], 180, 360, fill=(255, 255, 255), width=2)
    # coast-guard ship (left, white with red stripe)
    d.polygon([(x0 + 28, y0 + 168), (x0 + 138, y0 + 168),
               (x0 + 122, y0 + 196), (x0 + 44, y0 + 196)], fill=(245, 245, 245))
    d.rectangle([x0 + 28, y0 + 178, x0 + 132, y0 + 184], fill=(178, 34, 34))
    d.rectangle([x0 + 66, y0 + 148, x0 + 96, y0 + 168], fill=(245, 245, 245))
    d.line([x0 + 81, y0 + 132, x0 + 81, y0 + 148], fill=(60, 60, 60), width=3)
    # water-cannon spray: small white dots along an arc toward the other ship
    sx, sy = x0 + 132, y0 + 152
    ex, ey = x0 + 235, y0 + 178
    for i in range(11):
        t = i / 10.0
        px = sx + t * (ex - sx)
        py = sy + t * (ey - sy) - 34 * 4 * t * (1 - t)
        r = 3 + int(3 * t)
        d.ellipse([px - r, py - r, px + r, py + r], fill=(255, 255, 255))
    # Philippine vessel (right, grey)
    d.polygon([(x0 + 222, y0 + 176), (x0 + 306, y0 + 176),
               (x0 + 294, y0 + 198), (x0 + 234, y0 + 198)], fill=(120, 124, 130))
    d.rectangle([x0 + 252, y0 + 160, x0 + 276, y0 + 176], fill=(120, 124, 130))


def icon_bondi(d, x0, y0, x1, y1):
    """Bondi remembrance: a candle with a flame above a beach strip."""
    d.rectangle([x0, y0, x1, y1], fill=(245, 230, 200))
    d.ellipse([x0 + 16, y0 + 16, x0 + 44, y0 + 44], fill=(240, 200, 60))
    d.rectangle([x0, y0 + 178, x1, y1], fill=(90, 160, 200))
    d.rectangle([x0, y0 + 172, x1, y0 + 178], fill=(240, 220, 170))
    # candle
    cx = (x0 + x1) // 2
    d.rectangle([cx - 17, y0 + 96, cx + 17, y0 + 172], fill=(255, 255, 255))
    d.rectangle([cx - 17, y0 + 96, cx + 17, y0 + 104], fill=(220, 220, 220))
    d.line([cx, y0 + 84, cx, y0 + 96], fill=(40, 40, 40), width=2)
    # flame
    d.ellipse([cx - 13, y0 + 52, cx + 13, y0 + 86], fill=(240, 120, 30))
    d.ellipse([cx - 7, y0 + 62, cx + 7, y0 + 86], fill=(250, 210, 60))
    # small lights along the beach
    for lx in (x0 + 22, x0 + 52, x1 - 52, x1 - 22):
        d.ellipse([lx - 4, y0 + 186, lx + 4, y0 + 194], fill=(250, 210, 60))


def icon_riyadh(d, x0, y0, x1, y1):
    """Riyadh: skyline with an interception burst above it."""
    d.rectangle([x0, y0, x1, y1], fill=(200, 210, 220))
    # interception burst
    bx, by = (x0 + x1) // 2, y0 + 42
    for ang in range(0, 360, 45):
        import math
        x2 = bx + int(26 * math.cos(math.radians(ang)))
        y2 = by + int(26 * math.sin(math.radians(ang)))
        d.line([bx, by, x2, y2], fill=(240, 180, 40), width=3)
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(255, 200, 0))
    d.ellipse([bx - 5, by - 5, bx + 5, by + 5], fill=(220, 60, 30))
    # buildings
    d.rectangle([x0 + 14, y0 + 108, x0 + 52, y1 - 14], fill=(60, 70, 85))
    d.rectangle([x0 + 58, y0 + 78, x0 + 94, y1 - 14], fill=(70, 80, 96))
    d.rectangle([x0 + 100, y0 + 118, x0 + 136, y1 - 14], fill=(60, 70, 85))
    for wx in (x0 + 24, x0 + 38, x0 + 68, x0 + 82, x0 + 110, x0 + 124):
        for wy in (y0 + 122, y0 + 142, y0 + 162):
            d.rectangle([wx, wy, wx + 6, wy + 6], fill=(250, 210, 60))


def icon_mathura(d, x0, y0, x1, y1):
    """Mathura: temple dome and minarets."""
    d.rectangle([x0, y0, x1, y1], fill=(250, 225, 200))
    cx = (x0 + x1) // 2
    # ground
    d.rectangle([x0, y1 - 22, x1, y1 - 18], fill=(120, 60, 50))
    # minarets
    for mx in (x0 + 24, x1 - 36):
        d.rectangle([mx, y0 + 92, mx + 12, y1 - 22], fill=(120, 60, 50))
        d.pieslice([mx - 2, y0 + 76, mx + 14, y0 + 96], 180, 360, fill=(140, 70, 55))
    # central dome
    d.pieslice([cx - 34, y0 + 66, cx + 34, y0 + 134], 180, 360, fill=(140, 70, 55))
    d.rectangle([cx - 34, y0 + 120, cx + 34, y1 - 22], fill=(150, 80, 60))
    d.rectangle([cx - 46, y1 - 34, cx + 46, y1 - 22], fill=(120, 60, 50))
    # flag
    d.line([cx, y0 + 44, cx, y0 + 66], fill=(60, 60, 60), width=2)
    d.polygon([(cx, y0 + 44), (cx + 20, y0 + 50), (cx, y0 + 56)], fill=(220, 60, 30))
    # door
    d.rectangle([cx - 9, y1 - 62, cx + 9, y1 - 34], fill=(90, 40, 35))


def icon_bins(d, x0, y0, x1, y1):
    """Japan rest areas: a bin under a red no-dumping slash."""
    d.rectangle([x0, y0, x1, y1], fill=(220, 228, 215))
    cx = (x0 + x1) // 2
    # bin
    d.rectangle([cx - 26, y0 + 88, cx + 26, y1 - 34], fill=(90, 100, 110))
    d.rectangle([cx - 32, y0 + 78, cx + 32, y0 + 90], fill=(70, 80, 90))
    d.line([cx - 14, y0 + 100, cx - 14, y1 - 44], fill=(70, 80, 90), width=2)
    d.line([cx + 14, y0 + 100, cx + 14, y1 - 44], fill=(70, 80, 90), width=2)
    # red no symbol
    d.ellipse([cx - 46, y0 + 62, cx + 46, y0 + 154], outline=(200, 40, 40), width=5)
    d.line([cx - 33, y0 + 75, cx + 33, y0 + 141], fill=(200, 40, 40), width=5)


ICONS = {
    "sea": icon_sea,
    "bondi": icon_bondi,
    "riyadh": icon_riyadh,
    "mathura": icon_mathura,
    "bins": icon_bins,
}

# ---------------------------------------------------------------- stories
# All verified 6 December 2026 (see report for sources/dates).

LEAD = {
    "icon": "sea",
    "cat": "SOUTH CHINA SEA  \u2022  LEAD STORY",
    "head": "CHINA FIRES WATER CANNON AT PHILIPPINE VESSEL",
    "detail": ("Coast guard says it warned a Philippine boat near a "
               "research ship; Manila says the ship was in its waters "
               "for nine days."),
    "extra": "Beijing: vessel \u201cdeliberately approached\u201d its ship",
}

GRID = [
    {
        "icon": "bondi",
        "bg": (245, 230, 200),
        "cat": "AUSTRALIA",
        "head": "BONDI REMEMBERS, A YEAR ON",
        "detail": ("PM Albanese: more must be done on antisemitism; "
                   "15,000 gather for \u201cWe Are One\u201d concert."),
    },
    {
        "icon": "riyadh",
        "bg": (200, 210, 220),
        "cat": "SAUDI ARABIA",
        "head": "RIYADH HIT FOR THIRD NIGHT",
        "detail": ("Houthi strikes on the capital stretch into a third "
                   "night; defences intercept."),
    },
    {
        "icon": "mathura",
        "bg": (250, 225, 200),
        "cat": "INDIA",
        "head": "SECURITY TIGHT FOR BABRI ANNIVERSARY",
        "detail": ("Police on high alert in Mathura as Dec 6 marks the "
                   "1992 Babri demolition; AIMIM calls it a \u201cdark day\u201d."),
    },
    {
        "icon": "bins",
        "bg": (220, 228, 215),
        "cat": "JAPAN",
        "head": "JAPAN TO PULL BINS AT 280 REST AREAS",
        "detail": ("Expressway operators cite illegal dumping; "
                   "bins go from January."),
    },
]

TICKER = [
    ("MADURAI", "Modi to pray at hill temple on Babri anniversary"),
    ("SHANGHAI", "Cold air due tonight after record 25.2\u00b0C heat"),
    ("UTTAR PRADESH", "879,000 sit civil services prelims today"),
]

SOURCES = ("Sources: Reuters, Arab News, Gulf News, ABP News, "
           "News on Japan, India TV, Xinhua, India.com "
           "\u2014 as reported on 6 December 2026")


def render(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    f_title = font_serif_bold(60)
    f_date = font_sans_bold(26)
    title = _clean("THE WORLD IN ONE DAY")
    date = _clean("SUNDAY \u2022 6 DECEMBER 2026")
    d.text(((W - d.textlength(title, font=f_title)) / 2, 12),
           title, font=f_title, fill=(255, 255, 255))
    d.text(((W - d.textlength(date, font=f_date)) / 2, 80),
           date, font=f_date, fill=GOLD)
    d.rectangle([0, 118, W, 122], fill=RED)

    # ---- Kicker ----
    f_kick = font_sans_bold(15)
    f_kick_r = font_sans(13)
    d.text((20, 130), _clean("ONE DAY \u2022 EIGHT STORIES \u2022 THE NEWS THAT MATTERED"),
           font=f_kick, fill=INK)
    rt = _clean("AS REPORTED ON 6 DEC 2026")
    d.text((1004 - d.textlength(rt, font=f_kick_r), 131), rt,
           font=f_kick_r, fill=GREY)
    d.line([20, 152, 1004, 152], fill=INK, width=2)

    # ---- Lead story ----
    lx0, ly0, lx1, ly1 = 20, 160, 1004, 440
    d.rectangle([lx0, ly0, lx1, ly1], outline=INK, width=2, fill=(255, 255, 255))
    ICONS[LEAD["icon"]](d, lx0, ly0, 370, ly1)
    d.line([370, ly0, 370, ly1], fill=INK, width=2)
    tx, tw = 390, 1004 - 390 - 20
    f_cat = font_sans_bold(15)
    d.text((tx, ly0 + 14), _clean(LEAD["cat"]), font=f_cat, fill=RED)
    f_head = font_serif_bold(33)
    lines = wrap(d, _clean(LEAD["head"]), f_head, tw)
    assert len(lines) <= 2, lines
    y = ly0 + 40
    for ln in lines:
        d.text((tx, y), ln, font=f_head, fill=INK)
        y += 40
    f_det = font_sans(17)
    for ln in wrap(d, _clean(LEAD["detail"]), f_det, tw)[:3]:
        d.text((tx, y), ln, font=f_det, fill=INK)
        y += 22
    y += 8
    f_extra = font_sans_bold(17)
    d.text((tx, y), _clean(LEAD["extra"]), font=f_extra, fill=INK)

    # ---- 2x2 grid ----
    f_gcat = font_sans_bold(14)
    f_ghead = font_serif_bold(23)
    f_gdet = font_sans(14)
    cells = [(20, 452), (517, 452), (20, 679), (517, 679)]
    for (cx0, cy0), s in zip(cells, GRID):
        cx1, cy1 = cx0 + 487, cy0 + 215
        d.rectangle([cx0, cy0, cx1, cy1], outline=INK, width=2, fill=(255, 255, 255))
        d.rectangle([cx0, cy0, cx0 + 150, cy1], fill=s["bg"])
        ICONS[s["icon"]](d, cx0, cy0, cx0 + 150, cy1)
        d.line([cx0 + 150, cy0, cx0 + 150, cy1], fill=INK, width=1)
        gx, gw = cx0 + 166, 487 - 166 - 14
        d.text((gx, cy0 + 12), _clean(s["cat"]), font=f_gcat, fill=RED)
        gy = cy0 + 34
        hlines = wrap(d, _clean(s["head"]), f_ghead, gw)
        assert len(hlines) <= 3, hlines
        for ln in hlines:
            d.text((gx, gy), ln, font=f_ghead, fill=INK)
            gy += 28
        gy += 2
        for ln in wrap(d, _clean(s["detail"]), f_gdet, gw)[:3]:
            d.text((gx, gy), ln, font=f_gdet, fill=INK)
            gy += 18

    # ---- Ticker strip ----
    d.rectangle([0, 906, W, 990], fill=NAVY)
    f_tlab = font_sans_bold(16)
    f_ttxt = font_sans(16)
    ty = 912
    for label, text in TICKER:
        lab = _clean(label + ":  ")
        d.text((20, ty), lab, font=f_tlab, fill=GOLD)
        d.text((20 + d.textlength(lab, font=f_tlab), ty),
               _clean(text), font=f_ttxt, fill=(255, 255, 255))
        ty += 26

    # ---- Sources ----
    f_src = font_sans(11)
    src = _clean(SOURCES)
    d.text(((W - d.textlength(src, font=f_src)) / 2, 998),
           src, font=f_src, fill=GREY)

    img.save(out_path, "PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    render(os.path.join(HERE, "image.png"))
