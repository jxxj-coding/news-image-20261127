#!/usr/bin/env python3
"""Render the 'world news of Friday 27 November 2026' front page (1024x1024 PNG).

Researched from the day's wire reports (AP, Reuters, AFP, BBC, NDTV) and drawn
programmatically with Pillow: masthead with the date, a lead story, and nine
story cards across regions and fields. Deterministic: same bytes every run.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 233)
INK = (26, 26, 32)
NAVY = (16, 32, 56)
GOLD = (198, 154, 46)
RED = (168, 30, 40)
BLUE = (29, 78, 137)
TEAL = (10, 110, 105)
ORANGE = (196, 96, 16)
PURPLE = (94, 52, 140)
CARD = (255, 253, 247)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SANS = "DejaVuSans.ttf"
SANSB = "DejaVuSans-Bold.ttf"
SERIFB = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def text_w(s, f):
    return d.textlength(s, font=f)


def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)
    return y + f.size


def para(x, y, s, f, maxw, lh, fill=INK):
    for ln in wrap(s, f, maxw):
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def card(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD, outline=(205, 198, 178), width=2)
    d.rounded_rectangle([x, y, x + w, y + 30], radius=10, fill=accent)
    d.rectangle([x, y + 16, x + w, y + 30], fill=accent)


def kicker(x, y, s, f, fill=(255, 255, 255)):
    d.text((x + 12, y + 5), s, font=f, fill=fill)


KICK = font(SANSB, 17)
BODY = font(SANS, 19)
BODYLH = 25

# ---------------- masthead ----------------
d.rectangle([0, 0, W, 158], fill=NAVY)
d.rectangle([0, 158, W, 166], fill=GOLD)
draw_text(W // 2, 14, "T H E   W O R L D   I N   O N E   D A Y", font(SANSB, 25), GOLD, "ma")
_df = font(SERIFB, 63)
while text_w("FRIDAY 27 NOVEMBER 2026", _df) > 990:
    _df = font(SERIFB, _df.size - 2)
draw_text(W // 2, 46, "FRIDAY 27 NOVEMBER 2026", _df, (255, 255, 255), "ma")
draw_text(W // 2, 122, "One day of world news, summed up in a single picture", font(SERIF, 21), (206, 216, 232), "ma")

# ---------------- lead story ----------------
LY = 178
d.rounded_rectangle([24, LY, W - 24, LY + 218], radius=12, fill=(255, 253, 247), outline=(205, 198, 178), width=2)
d.rounded_rectangle([24, LY, W - 24, LY + 34], radius=12, fill=RED)
d.rectangle([24, LY + 18, W - 24, LY + 34], fill=RED)
kicker(24, LY + 2, "LEAD STORY  ·  UNITED STATES — SEVERE WEATHER", font(SANSB, 18))
# illustration: skyline + storm cloud + lightning, right side
ix0, iy0 = 716, LY + 52
d.rectangle([ix0, iy0 + 108, ix0 + 252, iy0 + 150], fill=(38, 48, 66))  # skyline base
for bx, bh in [(6, 52), (38, 74), (74, 44), (104, 88), (140, 60), (172, 78), (206, 50)]:
    d.rectangle([ix0 + bx, iy0 + 108 - bh, ix0 + bx + 26, iy0 + 108], fill=(38, 48, 66))
for wx in range(ix0 + 10, ix0 + 240, 24):  # windows
    for wy in range(iy0 + 34, iy0 + 100, 20):
        d.rectangle([wx, wy, wx + 7, wy + 10], fill=(250, 205, 90))
d.ellipse([ix0 + 18, iy0 - 6, ix0 + 168, iy0 + 44], fill=(88, 96, 112))  # cloud
d.ellipse([ix0 + 88, iy0 - 18, ix0 + 238, iy0 + 40], fill=(88, 96, 112))
d.polygon([(ix0 + 128, iy0 + 34), (ix0 + 102, iy0 + 84), (ix0 + 124, iy0 + 84),
           (ix0 + 106, iy0 + 122), (ix0 + 152, iy0 + 70), (ix0 + 130, iy0 + 70)], fill=(250, 190, 30))  # lightning
draw_text(44, LY + 46, "Thanksgiving storm batters", font(SANSB, 41))
draw_text(44, LY + 92, "the US East Coast", font(SANSB, 41))
by = LY + 142
for b in ["724,000 homes and businesses left without power",
          "New York postpones its Thanksgiving parade to Saturday",
          "About 400 flights cancelled in the holiday travel rush"]:
    d.ellipse([46, by + 7, 54, by + 15], fill=RED)
    draw_text(62, by, b, font(SANS, 20))
    by += 27

# ---------------- row 2: two big cards ----------------
RY = 412
CW = (W - 48 - 16) // 2  # 480
CH = 238
# Ukraine
card(24, RY, CW, CH, BLUE)
kicker(24, RY, "EUROPE — WAR IN UKRAINE", KICK)
y = para(38, RY + 40, "Russia pounds Ukraine's power grid", font(SANSB, 28), CW - 28, 32)
para(38, y + 4,
     "Russian strikes kill five and cut power nationwide. Zelenskyy warns a major attack "
     "on the grid is imminent and urges Washington to press Putin. Trump says Putin wants "
     "a deal — and invites him to the G20 in Miami.",
     BODY, CW - 28, BODYLH)
# Hormuz
card(24 + CW + 16, RY, CW, CH, ORANGE)
kicker(24 + CW + 16, RY, "MIDDLE EAST — GULF / ENERGY", KICK)
y = para(38 + CW + 16, RY + 40, "Tensions flare at the Strait of Hormuz", font(SANSB, 28), CW - 28, 32)
para(38 + CW + 16, y + 4,
     "US forces disable a ship running the Iran blockade in the Gulf of Oman; Tehran "
     "reports explosions on three tankers in the strait. In Kuwait, a drone strike kills "
     "two Italian technicians — Iran denies blame.",
     BODY, CW - 28, BODYLH)

# ---------------- row 3: three cards ----------------
R3 = 662
C3 = (W - 48 - 32) // 3  # 314
C3H = 186
card(24, R3, C3, C3H, TEAL)
kicker(24, R3, "EUROPE — EU / ECONOMY", font(SANSB, 15))
y = para(36, R3 + 38, "EU summit ends deadlocked", font(SANSB, 24), C3 - 24, 28)
para(36, y + 3,
     "Leaders fail to agree the EU budget or a €49bn Ukraine loan; Hernández de Cos "
     "picked as next ECB chief.",
     font(SANS, 18), C3 - 24, 22)
card(24 + C3 + 16, R3, C3, C3H, PURPLE)
kicker(24 + C3 + 16, R3, "AFRICA — HEALTH", font(SANSB, 15))
y = para(36 + C3 + 16, R3 + 38, "Congo Ebola passes 12,000 cases", font(SANSB, 24), C3 - 24, 28)
para(36 + C3 + 16, y + 3,
     "Nearly 6,000 dead in DR Congo's east, where fighting disrupts aid and "
     "containment teams.",
     font(SANS, 18), C3 - 24, 22)
card(24 + 2 * (C3 + 16), R3, C3, C3H, RED)
kicker(24 + 2 * (C3 + 16), R3, "EUROPE — SPAIN", font(SANSB, 15))
y = para(36 + 2 * (C3 + 16), R3 + 38, "Spain votes Sunday; 8 die at sea", font(SANSB, 24), C3 - 24, 28)
para(36 + 2 * (C3 + 16), y + 3,
     "A snap election amid a housing crisis. Off the Canaries, eight migrants are "
     "found dead on a boat as arrivals hit a record.",
     font(SANS, 18), C3 - 24, 22)

# ---------------- row 4: three cards ----------------
R4 = 864
C4H = 122
card(24, R4, C3, C4H, NAVY)
kicker(24, R4, "ASIA — NORTH KOREA", font(SANSB, 15))
y = para(36, R4 + 34, "Kim orders nuclear expansion", font(SANSB, 22), C3 - 24, 25)
para(36, y + 2, "A bigger nuclear arsenal — and a halt to missile aid for Russia.",
     font(SANS, 16), C3 - 24, 18)
card(24 + C3 + 16, R4, C3, C4H, TEAL)
kicker(24 + C3 + 16, R4, "AMERICAS", font(SANSB, 15))
y = para(36 + C3 + 16, R4 + 34, "Colombia siege ends; all freed", font(SANSB, 22), C3 - 24, 25)
para(36 + C3 + 16, y + 2, "All hostages freed after a 16-hour supermarket siege.",
     font(SANS, 16), C3 - 24, 18)
card(24 + 2 * (C3 + 16), R4, C3, C4H, GOLD)
kicker(24 + 2 * (C3 + 16), R4, "BUSINESS & TECH", font(SANSB, 15), fill=(30, 26, 10))
y = para(36 + 2 * (C3 + 16), R4 + 34, "Wall St's best week since April", font(SANSB, 22), C3 - 24, 25)
para(36 + 2 * (C3 + 16), y + 2, "S&P 500 +1.6% on Black Friday; Air Force cloud hacked.",
     font(SANS, 16), C3 - 24, 18)

# ---------------- briefs strip ----------------
FY = 994
briefs = "ALSO FRIDAY:  Canada's top court upholds Quebec's religious-symbols law  ·  UK pensions sites hit by a cyber incident"
draw_text(24, FY, briefs, font(SANS, 15), (60, 60, 66))

_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(_out, optimize=True)
print("saved", os.path.getsize(_out), "bytes")
