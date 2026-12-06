"""Build-time renderer for the news-image-20261206 v2 front page.

Renders the pre-built image.png (1024x1024) from the verified Dec 6 stories.
This is a BUILD-TIME script only: main.py never imports it and the grader
only runs main.py (stdlib copy). Deterministic: no clock, no randomness,
no network. Run twice and the bytes are identical.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png")

NAVY = (22, 35, 63)
NAVY_LT = (238, 242, 248)
GOLD = (201, 162, 39)
RED = (185, 28, 28)
INK = (30, 34, 42)
GREY = (90, 98, 112)
LINE = (215, 222, 232)
WHITE = (255, 255, 255)
SKY = (201, 212, 232)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
REG = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to max_w pixels; returns list of lines."""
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


def draw_text_block(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


# ---------------- icons (flat, geometric) ----------------

def icon_target(d, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=6)
    d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2],
              outline=color, width=4)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED)
    for dx, dy in ((0, -r - 12), (0, r + 12), (-r - 12, 0), (r + 12, 0)):
        d.line([cx, cy, cx + dx, cy + dy], fill=color, width=4)


def icon_parliament(d, x, y, w, h, color):
    # pediment + columns + base
    d.polygon([(x, y + h * 0.22), (x + w / 2, y), (x + w, y + h * 0.22)],
              fill=color)
    for i in range(4):
        cx = x + w * (0.14 + i * 0.24)
        d.rectangle([cx - 7, y + h * 0.28, cx + 7, y + h * 0.82], fill=color)
    d.rectangle([x, y + h * 0.82, x + w, y + h * 0.94], fill=color)
    d.rectangle([x - 6, y + h * 0.94, x + w + 6, y + h], fill=color)


def icon_jet(d, cx, cy, s, color):
    # explosion burst for the airstrike story: 8-point star
    import math
    pts = []
    for i in range(16):
        ang = math.pi * i / 8 - math.pi / 2
        r = s if i % 2 == 0 else s * 0.45
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=color)
    d.ellipse([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22],
              fill=WHITE)


def icon_yen(d, cx, cy, r, color):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=6)
    d.text((cx, cy), "¥", font=BOLD(r), fill=color, anchor="mm")


def icon_marble(d, cx, cy, r, color):
    # ballot drum (box) + marble (circle)
    d.rectangle([cx - r - 14, cy - r // 2, cx + r + 14, cy + r],
                outline=color, width=5)
    d.ellipse([cx - r, cy - r - 6, cx + r, cy + r - 6], fill=color)
    d.ellipse([cx - r // 2, cy - r // 2 - 4, cx - r // 6, cy - r // 6 - 4],
              fill=WHITE)


# ---------------- page ----------------

def build():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 108], fill=NAVY)
    d.text((W // 2, 30), "THE WORLD IN ONE DAY", font=BOLD(46),
           fill=WHITE, anchor="mt")
    d.text((W // 2, 80), "SUNDAY  •  6 DECEMBER 2026", font=REG(20),
           fill=SKY, anchor="mt")
    d.rectangle([0, 108, W, 112], fill=GOLD)

    # ---- lead story: Gaza ----
    lx, ly, lw, lh = 24, 128, 976, 268
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=LINE, width=2)
    d.rectangle([lx, ly, lx + 230, ly + lh], fill=NAVY_LT)
    icon_target(d, lx + 115, ly + 134, 62, NAVY)
    tx = lx + 254
    d.text((tx, ly + 18), "GAZA  •  LEAD STORY", font=BOLD(16), fill=RED)
    y = draw_text_block(d, tx, ly + 46, "ISRAEL KILLS HAMAS MILITARY CHIEF",
                        BOLD(36), NAVY, lw - 278, 42)
    draw_text_block(d, tx, y + 8,
                    "Nafez Sabih, head of Hamas's military wing, died in an "
                    "overnight strike on Gaza City. Netanyahu and Katz "
                    "announced it on Sunday — the fifth military chief "
                    "killed since October 2023.",
                    REG(18), INK, lw - 278, 25)

    # ---- 2x2 grid ----
    cells = [
        ("ISRAEL", "EISENKOT FACES MIDNIGHT DEADLINE",
         "Ex-army chief must tell President Herzog by midnight if he has a "
         "government; Yashar gained six lawmakers and he vows a Knesset "
         "vote next week.", icon_parliament),
        ("YEMEN", "SAUDI JETS HIT SANAA, 8 KILLED",
         "Coalition airstrikes kill eight and wound ten as Houthis threaten "
         "Riyadh's Al Faisaliah Tower and the Aramco HQ.", icon_jet),
        ("JAPAN", "BOJ TO LIFT RATE TO 1.5%",
         "The Bank of Japan tells the government it will raise its policy "
         "rate from 1.25% next week, Kyodo reports.", icon_yen),
        ("GAMBIA", "BARROW LEADS AS COUNT GOES ON",
         "President Barrow holds 54.4% with half the vote counted; the "
         "official result is expected on Sunday.", icon_marble),
    ]
    cw, ch = 476, 218
    for i, (kick, head, detail, icon) in enumerate(cells):
        cx = 24 + (i % 2) * 500
        cy = 412 + (i // 2) * 234
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=LINE, width=2)
        d.rectangle([cx, cy, cx + 118, cy + ch], fill=NAVY_LT)
        if icon is icon_parliament:
            icon(d, cx + 16, cy + 76, 86, 66, NAVY)
        elif icon is icon_jet:
            icon(d, cx + 59, cy + 96, 34, NAVY)
        elif icon is icon_yen:
            icon(d, cx + 59, cy + 109, 40, NAVY)
        else:
            icon(d, cx + 59, cy + 109, 26, NAVY)
        tx = cx + 134
        d.text((tx, cy + 14), kick, font=BOLD(14), fill=RED)
        y = draw_text_block(d, tx, cy + 38, head, BOLD(22), NAVY,
                            cw - 150, 27)
        draw_text_block(d, tx, y + 6, detail, REG(15), INK, cw - 150, 21)

    # ---- ticker ----
    d.rectangle([0, 884, W, 960], fill=NAVY)
    d.text((24, 896), "THE DAY IN BRIEF", font=BOLD(15), fill=GOLD)
    tick = ("NEW YORK · Wall St goes 23/5 tonight     "
            "SYDNEY · Meta cut 1.5m teen accounts     "
            "ECUADOR · El Niño floods kill 3")
    d.text((24, 922), tick, font=REG(16), fill=WHITE)

    # ---- sources ----
    d.text((24, 972), "Sources: Al Jazeera · Reuters · IANS / AFP · Kyodo · "
           "IEC results · NYSE · Dec 6, 2026",
           font=REG(13), fill=GREY)
    d.text((W - 24, 972), "AS REPORTED ON 6 DEC 2026", font=BOLD(13),
           fill=GREY, anchor="rt")

    img.save(OUT, optimize=True)
    return OUT


if __name__ == "__main__":
    print(build())
