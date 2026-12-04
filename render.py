#!/usr/bin/env python3
"""Render the illustrated front page for 3 December 2026 world news.

Writes ONE image: $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
1024x1024 PNG, under 1 MiB, fully deterministic: no network, no clock,
no randomness — the same code always draws the same bytes.

Run locally with MAKEFUN_OUTPUT_DIR set to this directory to drop
entry.png here for committing; the shipped main.py only copies it.
"""
import os

from PIL import Image, ImageDraw, ImageFont

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
W, H = 1024, 1024

PAPER = (247, 242, 231)
INK = (26, 26, 26)
MUTED = (90, 84, 72)
RULE = (26, 26, 26)
ACCENT = (178, 34, 34)
DARKBAND = (26, 26, 26)
OCEAN = (207, 224, 232)
LAND = (230, 217, 184)
LANDLINE = (166, 141, 91)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF = "DejaVuSerif.ttf"
SERIFB = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANSB = "DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")


def text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=font(*f) if isinstance(f, tuple) else f, fill=fill, anchor=anchor)


def textw(s, f):
    return d.textlength(s, font=f)


def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if textw(t, f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def hline(y, x0=12, x1=1012, fill=RULE, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def numdot(cx, cy, n, r=10):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ACCENT, outline=(255, 255, 255), width=2)
    f = font(SANSB, 12 if n < 10 else 10)
    d.text((cx, cy - 1), str(n), font=f, fill=(255, 255, 255), anchor="mm")


# ---------------------------------------------------------------- masthead
hline(10, width=3)
text(512, 16, "THE WORLD", font(SERIFB, 62), anchor="ma")
d.text((14, 26), "THURSDAY", font=font(SANSB, 15), fill=INK)
d.text((14, 46), "3 DECEMBER 2026", font=font(SANSB, 15), fill=ACCENT)
d.text((1010, 26), "ONE DAY · ONE PAGE", font=font(SANSB, 15), fill=INK, anchor="ra")
d.text((1010, 46), "31 STORIES · 13 REGIONS", font=font(SANSB, 15), fill=ACCENT, anchor="ra")
hline(96, width=2)
d.text((512, 100), "Every story dated 3 December 2026  ·  13 drawn scenes  ·  Numbered map  ·  UTC timeline",
       font=font(SANS, 12), fill=MUTED, anchor="ma")

# ------------------------------------------------------------- date check
d.rectangle([0, 122, 1024, 146], fill=DARKBAND)
d.text((512, 127), "DATE CHECK  —  every story below is dated Thursday 3 December 2026  ·  Sources: AP · Reuters · BBC · Copernicus · UN · UPI",
       font=font(SANSB, 12), fill=(247, 242, 231), anchor="ma")

# ------------------------------------------------------------------- map
MAPX, MAPY, MAPW, MAPH = 20, 152, 984, 112
d.rectangle([MAPX, MAPY, MAPX + MAPW, MAPY + MAPH], fill=OCEAN, outline=LANDLINE)
for gx in range(1, 12):
    x = MAPX + gx * MAPW / 12
    d.line([(x, MAPY), (x, MAPY + MAPH)], fill=(255, 255, 255, 70), width=1)
for gy in range(1, 4):
    y = MAPY + gy * MAPH / 4
    d.line([(MAPX, y), (MAPX + MAPW, y)], fill=(255, 255, 255, 70), width=1)


def poly(pts):
    d.polygon([(MAPX + x, MAPY + y) for x, y in pts], fill=LAND, outline=LANDLINE)


poly([(28, 18), (90, 8), (150, 14), (210, 10), (265, 22), (290, 40), (255, 62),
      (215, 78), (170, 88), (120, 84), (70, 70), (30, 44)])          # N America
poly([(255, 2), (300, 4), (305, 16), (265, 14)])                       # Greenland
poly([(255, 72), (300, 66), (330, 84), (315, 110), (285, 112), (262, 96)])  # S America
poly([(455, 12), (505, 6), (545, 14), (540, 34), (505, 44), (465, 38), (448, 26)])  # Europe
poly([(455, 48), (520, 44), (565, 52), (575, 84), (545, 108), (500, 104),
      (465, 82), (448, 62)])                                           # Africa
poly([(545, 8), (640, 4), (760, 8), (880, 16), (920, 30), (890, 52), (820, 58),
      (760, 48), (700, 60), (640, 52), (580, 44), (548, 30)])          # Asia
d.ellipse([MAPX + 795, MAPY + 68, MAPX + 812, MAPY + 78], fill=LAND, outline=LANDLINE)
d.ellipse([MAPX + 825, MAPY + 76, MAPX + 840, MAPY + 84], fill=LAND, outline=LANDLINE)
poly([(815, 88), (880, 84), (915, 96), (890, 110), (835, 108)])       # Australia


def ll(lon, lat):
    return MAPX + (lon + 180) / 360 * MAPW, MAPY + (90 - lat) / 180 * MAPH


DOTS = {1: (30.5, 50.5), 2: (0, 80), 3: (77, 28.6), 4: (116, 40),
        5: (-17, 20.9), 6: (38.7, 9), 7: (46.7, 24.6), 8: (34.5, 31.5),
        9: (85.3, 27.7), 10: (153, -27.5), 11: (-122, 37.4), 12: (-140, 0)}
for n, (lon, lat) in DOTS.items():
    x, y = ll(lon, lat)
    if n == 6:
        x, y = x + 6, y + 8
    if n == 7:
        x, y = x + 8, y - 4
    if n == 8:
        x, y = x - 8, y - 6
    numdot(int(x), int(y), n)
# 13: Europa Clipper — above the Earth, top-right corner of the map
d.ellipse([MAPX + MAPW - 26, MAPY + 6, MAPX + MAPW - 6, MAPY + 26], outline=ACCENT, width=2)
numdot(MAPX + MAPW - 16, MAPY + 16, 13, r=9)
d.text((MAPX + 8, MAPY + 4), "THE DAY ON THE MAP — find each numbered scene below",
       font=font(SANSB, 11), fill=(60, 60, 60))
d.text((MAPX + MAPW - 34, MAPY + MAPH - 16), "13 · CLIPPER, ABOVE EARTH",
       font=font(SANSB, 9), fill=(60, 60, 60), anchor="ra")


# ------------------------------------------------------------ hero: Kyiv
HX, HY, HW, HH = 12, 276, 470, 136
# dusk sky
for i in range(HH):
    t = i / HH
    r = int(214 - 110 * t)
    g = int(120 - 20 * t)
    b = int(62 + 60 * t)
    d.line([(HX, HY + i), (HX + HW, HY + i)], fill=(r, g, b))
# low sun
d.ellipse([HX + 330, HY + 18, HX + 372, HY + 60], fill=(255, 214, 130))
# dark towers with lit windows
for bx, bw, bh in [(20, 42, 88), (72, 34, 104), (116, 48, 76), (300, 40, 96), (352, 46, 70), (408, 36, 84)]:
    d.rectangle([HX + bx, HY + HH - bh, HX + bx + bw, HY + HH], fill=(32, 28, 40))
    for wy in range(HY + HH - bh + 8, HY + HH - 6, 14):
        for wx in range(HX + bx + 6, HX + bx + bw - 6, 12):
            if (wx * 7 + wy * 3) % 5 < 2:
                d.rectangle([wx, wy, wx + 4, wy + 6], fill=(255, 205, 110))
# smoke plume from the mall
for i, (sx, sy, sr) in enumerate([(210, 96, 16), (222, 74, 20), (238, 52, 24), (256, 32, 26)]):
    d.ellipse([HX + sx - sr, HY + sy - sr, HX + sx + sr, HY + sy + sr],
              fill=(70, 66, 70, 200 - i * 30))
# burning mall block
d.rectangle([HX + 180, HY + 108, HX + 260, HY + HH], fill=(58, 44, 40))
d.polygon([(HX + 180, HY + 108), (HX + 220, HY + 92), (HX + 260, HY + 108)], fill=(120, 40, 28))
d.ellipse([HX + 205, HY + 96, HX + 235, HY + 118], fill=(255, 150, 40))
# searchlight beams
d.polygon([(HX + 60, HY + HH), (HX + 150, HY + 6), (HX + 162, HY + 6)], fill=(255, 240, 180, 60))
d.polygon([(HX + 430, HY + HH), (HX + 350, HY + 10), (HX + 362, HY + 10)], fill=(255, 240, 180, 60))
d.rectangle([HX, HY, HX + HW, HY + HH], outline=INK, width=2)
d.text((HX + 8, HY + 4), "1 · KYIV, UKRAINE — DRAWN SCENE", font=font(SANSB, 10),
       fill=(255, 240, 200))

LX = 500
d.text((LX, 276), "LEAD — UKRAINE", font=font(SANSB, 12), fill=ACCENT)
d.text((LX, 296), "Russian drone hits Kyiv", font=font(SERIFB, 26), fill=INK)
d.text((LX, 326), "shopping mall; five killed", font=font(SERIFB, 26), fill=INK)
lead = ("A jet drone struck the roof of the Oasis mall in Obolon, above the Heroiv "
        "Dnipra metro station, minutes after the morning air-raid alert lifted. "
        "Five people were killed and 31 hurt; the station closed and a second "
        "strike hit a building near another mall. — Reuters · Kyiv Post · 3 Dec")
y = 360
for ln in wrap(lead, font(SANS, 12), 500):
    d.text((LX, y), ln, font=font(SANS, 12), fill=INK)
    y += 16
hline(418)

# ------------------------------------------------------- mini scene art
def scene_box(x, y, w, h, sky, ground=None):
    d.rectangle([x, y, x + w, y + h], fill=sky, outline=INK, width=1)
    if ground:
        d.rectangle([x, y + h - 16, x + w, y + h], fill=ground)


def tag(x, y, w, h, txt, size=12):
    d.rectangle([x + 1, y + h - 16, x + w - 1, y + h - 1], fill=(20, 20, 20, 210))
    d.text((x + 8, y + h - 14), txt, font=font(SANSB, size), fill=(255, 255, 255))


def s_thermo(x, y, w, h):
    scene_box(x, y, w, h, (250, 226, 180), (214, 120, 60))
    d.ellipse([x + 14, y + 8, x + 46, y + 40], fill=(255, 190, 60))            # sun
    d.rectangle([x + w - 52, y + 8, x + w - 38, y + h - 22], fill=(255, 255, 255), outline=INK)
    d.ellipse([x + w - 58, y + h - 32, x + w - 32, y + h - 8], fill=ACCENT, outline=INK)
    d.rectangle([x + w - 49, y + 18, x + w - 41, y + h - 22], fill=ACCENT)
    tag(x, y, w, h, "+2.05°C", 13)


def s_parliament(x, y, w, h):
    scene_box(x, y, w, h, (196, 222, 238), (120, 160, 110))
    d.rectangle([x + 30, y + 26, x + w - 30, y + h - 16], fill=(240, 235, 220), outline=INK)
    d.pieslice([x + w // 2 - 22, y + 2, x + w // 2 + 22, y + 34], 180, 360, fill=(200, 90, 60), outline=INK)
    d.rectangle([x + w // 2 - 2, y - 2, x + w // 2 + 2, y + 6], fill=INK)
    for cx in range(x + 40, x + w - 36, 18):
        d.line([(cx, y + 34), (cx, y + h - 16)], fill=INK, width=2)
    tag(x, y, w, h, "850 SEATS", 13)


def s_train(x, y, w, h):
    scene_box(x, y, w, h, (226, 214, 190), (90, 110, 90))
    d.rectangle([x + 12, y + 22, x + w - 12, y + 48], fill=(178, 34, 34), outline=INK)
    for wx in range(x + 22, x + w - 18, 22):
        d.rectangle([wx, y + 28, wx + 12, y + 40], fill=(255, 240, 200))
    d.ellipse([x + 22, y + 50, x + 36, y + 64], fill=INK)
    d.ellipse([x + w - 36, y + 50, x + w - 22, y + 64], fill=INK)
    d.line([(x, y + 64), (x + w, y + 64)], fill=INK, width=2)
    tag(x, y, w, h, "STATE VISIT ENDS", 12)


def s_boat(x, y, w, h):
    scene_box(x, y, w, h, (170, 205, 228), (40, 110, 160))
    for wy in range(y + h - 30, y + h + 2, 8):
        d.arc([x + 6, wy - 8, x + w - 6, wy + 10], 0, 180, fill=(255, 255, 255), width=2)
    d.polygon([(x + 30, y + 34), (x + 78, y + 34), (x + 70, y + 46), (x + 38, y + 46)],
              fill=(150, 90, 50), outline=INK)
    d.polygon([(x + 30, y + 34), (x + 46, y + 14), (x + 50, y + 34)], fill=(220, 220, 210), outline=INK)
    d.ellipse([x + w - 52, y + 12, x + w - 22, y + 42], outline=(255, 90, 60), width=5)
    tag(x, y, w, h, "224 DEAD", 13)


def s_ethiopia(x, y, w, h):
    scene_box(x, y, w, h, (240, 236, 220), (90, 110, 90))
    for i, c in enumerate([(0, 140, 60), (250, 210, 40), (200, 40, 40)]):
        d.rectangle([x + 24, y + 10 + i * 14, x + w - 24, y + 22 + i * 14], fill=c)
    d.polygon([(x + w // 2, y + 52), (x + w // 2 + 12, y + h - 18), (x + w // 2 - 12, y + h - 18)],
              fill=(60, 60, 60))
    d.ellipse([x + w // 2 - 5, y + 46, x + w // 2 + 5, y + 56], fill=(250, 210, 40), outline=INK)
    tag(x, y, w, h, "PRESIDENTIAL", 12)


def s_tower(x, y, w, h):
    scene_box(x, y, w, h, (30, 28, 48), (60, 55, 50))
    d.polygon([(x + w // 2 - 16, y + h - 16), (x + w // 2 - 8, y + 6),
               (x + w // 2 + 8, y + 6), (x + w // 2 + 16, y + h - 16)], fill=(180, 180, 200), outline=INK)
    for wy in range(y + 16, y + h - 20, 10):
        d.rectangle([x + w // 2 - 4, wy, x + w // 2 + 4, wy + 5], fill=(255, 220, 110))
    for dx, dy in [(30, 20), (44, 30), (58, 18)]:
        d.line([(x + w // 2 + dx, y + dy), (x + w // 2 + dx + 16, y + dy + 14)],
               fill=(255, 150, 40), width=2)
    tag(x, y, w, h, "DEBRIS HITS TOWER", 11)


def s_tents(x, y, w, h):
    scene_box(x, y, w, h, (150, 160, 180), (120, 140, 160))
    for tx in (14, 58, 102):
        d.polygon([(x + tx, y + h - 16), (x + tx + 20, y + 22), (x + tx + 40, y + h - 16)],
                  fill=(235, 228, 205), outline=INK)
    for rx in range(x + 8, x + w - 8, 18):
        d.line([(rx, y + 6), (rx - 6, y + 22)], fill=(200, 215, 235), width=2)
    tag(x, y, w, h, "67 CAMPS FLOODED", 11)


def s_mountains(x, y, w, h):
    scene_box(x, y, w, h, (190, 215, 235), (110, 140, 120))
    d.polygon([(x, y + h - 16), (x + 42, y + 8), (x + 84, y + h - 16)], fill=(90, 110, 130), outline=INK)
    d.polygon([(x + 30, y + 22), (x + 42, y + 8), (x + 54, y + 22)], fill=(255, 255, 255))
    d.polygon([(x + 60, y + h - 16), (x + 110, y + 2), (x + 160, y + h - 16)], fill=(70, 90, 110), outline=INK)
    d.polygon([(x + 100, y + 16), (x + 110, y + 2), (x + 120, y + 16)], fill=(255, 255, 255))
    d.line([(x + 8, y + h - 18), (x + w - 8, y + h - 18)], fill=(70, 120, 180), width=3)
    tag(x, y, w, h, "3,915 DEAD", 13)


def s_quake(x, y, w, h):
    scene_box(x, y, w, h, (235, 225, 200), (150, 120, 90))
    d.polygon([(x + 8, y + h - 16), (x + 50, y + h - 40), (x + 92, y + h - 16),
               (x + 140, y + h - 44), (x + 190, y + h - 16), (x + w - 8, y + h - 30),
               (x + w - 8, y + h - 16)], fill=(150, 120, 90))
    d.line([(x + 50, y + h - 40), (x + 52, y + h - 16)], fill=(60, 40, 20), width=2)
    d.line([(x + 10, y + 18), (x + 30, y + 18), (x + 38, y + 8), (x + 48, y + 30),
            (x + 58, y + 10), (x + 70, y + 26), (x + 90, y + 18), (x + 110, y + 18)],
           fill=ACCENT, width=2)
    tag(x, y, w, h, "M5.3 QUAKE", 13)


def s_chip(x, y, w, h):
    scene_box(x, y, w, h, (220, 235, 220), (60, 90, 60))
    d.rectangle([x + 46, y + 10, x + w - 46, y + h - 20], fill=(20, 90, 50), outline=INK, width=2)
    d.rectangle([x + 66, y + 22, x + w - 66, y + h - 32], fill=(40, 140, 80), outline=(180, 230, 190))
    d.text((x + w // 2, y + 26), "NVDA", font=font(SANSB, 11), fill=(255, 255, 255), anchor="ma")
    for px in range(x + 52, x + w - 46, 12):
        d.line([(px, y + 10), (px, y + 2)], fill=INK, width=2)
        d.line([(px, y + h - 20), (px, y + h - 12)], fill=INK, width=2)
    tag(x, y, w, h, "CHIPS LEAK", 13)


def s_nino(x, y, w, h):
    scene_box(x, y, w, h, (255, 200, 130), (200, 80, 50))
    d.ellipse([x + w // 2 - 22, y + 6, x + w // 2 + 22, y + 50], fill=(255, 120, 40))
    for wy in range(y + 52, y + h - 4, 9):
        d.arc([x + 4, wy - 6, x + w - 4, wy + 8], 0, 180, fill=(255, 230, 180), width=2)
    tag(x, y, w, h, "EL NIÑO PEAKS", 12)


def s_clipper(x, y, w, h):
    scene_box(x, y, w, h, (12, 14, 34), (30, 60, 90))
    for sx, sy in [(16, 10), (52, 16), (96, 8), (130, 22), (170, 10), (36, 40), (150, 44)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    d.arc([x - 30, y + h - 34, x + 70, y + h + 22], 300, 60, fill=(110, 160, 200), width=4)
    d.rectangle([x + 88, y + 26, x + 118, y + 40], fill=(200, 200, 210), outline=INK)
    d.rectangle([x + 60, y + 30, x + 88, y + 36], fill=(40, 90, 160), outline=INK)
    d.rectangle([x + 118, y + 30, x + 146, y + 36], fill=(40, 90, 160), outline=INK)
    d.line([(x + 118, y + 33), (x + 132, y + 26)], fill=(255, 200, 80), width=2)
    tag(x, y, w, h, "EARTH FLYBY", 12)


# ------------------------------------------------------- scenes grid 2-13
# (n, draw_fn, kicker, headline, source)
SCENES = [
    (2, s_thermo, "CLIMATE · GLOBAL",
     "November: first month ever past 2°C",
     "Copernicus: +2.05°C; hottest day Nov 28, +2.3°C."),
    (3, s_parliament, "INDIA · NEW DELHI",
     "Parliament votes Lok Sabha up to 850 seats",
     "Rajya Sabha clears bill 177–65; 33% for women."),
    (4, s_train, "CHINA · BEIJING",
     "Kim wraps up first state visit to China",
     "Beijing confirms the visit ended Dec 3."),
    (5, s_boat, "MAURITANIA · NOUADHIBOU",
     "224 dead as Senegal migrant boat capsizes",
     "395 aboard, 171 survived; bound for the Canaries."),
    (6, s_ethiopia, "ETHIOPIA · ADDIS ABABA",
     "Ethiopia votes to turn presidential",
     "Parliament backs Abiy Ahmed as president."),
    (7, s_tower, "SAUDI ARABIA · RIYADH",
     "Houthi debris hits tower; four hurt",
     "Debris struck a Riyadh tower; four injured."),
    (8, s_tents, "GAZA",
     "Storm floods 67 tent camps",
     "Heavy rain swamped shelters across Gaza."),
    (9, s_mountains, "NEPAL · KATHMANDU",
     "Nepal declares 3,915 August flood dead",
     "August flood toll confirmed at 3,915."),
    (10, s_quake, "AUSTRALIA · QUEENSLAND",
     "M5.3 quake shakes Queensland",
     "The tremor rattled the state; damage limited."),
    (11, s_chip, "TECH · SILICON VALLEY",
     "Nvidia chief admits chips leaked to China",
     "The CEO conceded chips reached China anyway."),
    (12, s_nino, "CLIMATE · PACIFIC",
     "Strongest El Niño on record set to peak",
     "The UN warns the record El Niño will peak soon."),
    (13, s_clipper, "SPACE · ABOVE EARTH",
     "Europa Clipper swings past Earth",
     "The Jupiter probe used Earth's gravity for speed."),
]

GX, GY = 12, 428
CELLW, CELLH, GAP = 244, 118, 8
ART_H = 68
for i, (n, fn, kicker, head, src) in enumerate(SCENES):
    col, row = i % 4, i // 4
    cx = GX + col * (CELLW + GAP)
    cy = GY + row * (CELLH + GAP)
    fn(cx, cy, CELLW, ART_H)
    numdot(cx + CELLW - 14, cy + ART_H + 11, n, r=8)
    d.text((cx, cy + ART_H + 6), kicker, font=font(SANSB, 10), fill=ACCENT)
    yy = cy + ART_H + 21
    for ln in wrap(head, font(SANSB, 11), CELLW):
        d.text((cx, yy), ln, font=font(SANSB, 11), fill=INK)
        yy += 13
    for ln in wrap(src, font(SANS, 9), CELLW):
        d.text((cx, yy), ln, font=font(SANS, 9), fill=MUTED)
        yy += 11

hline(806)

# ------------------------------------------------------------- UTC timeline
d.text((12, 812), "THE DAY IN UTC", font=font(SANSB, 12), fill=ACCENT)
d.line([(12, 842), (1012, 842)], fill=RULE, width=2)
TL = [
    ("05:36", "Beijing: Kim visit ends"),
    ("05:53", "Kyiv air-raid alert"),
    ("06:29", "Drone hits Oasis mall"),
    ("09:16", "Rajya Sabha: 177–65"),
    ("12:00", "Kyiv toll: 5 dead, 31 hurt"),
    ("13:30", "US claims: 181,000"),
]
tx0, tx1 = 40, 990
for j, (t, label) in enumerate(TL):
    x = tx0 + j * (tx1 - tx0) // 5
    d.ellipse([x - 5, 837, x + 5, 847], fill=ACCENT, outline=(255, 255, 255), width=2)
    d.text((x, 852), t, font=font(SANSB, 11), fill=INK, anchor="ma")
    anchor = "la" if j == 0 else ("ra" if j == 5 else "ma")
    lx = x if j else 12
    if j == 5:
        lx = 1012
    for k, ln in enumerate(wrap(label, font(SANS, 10), 138)):
        d.text((lx, 868 + k * 12), ln, font=font(SANS, 10), fill=MUTED, anchor=anchor)

hline(886)

# -------------------------------------------------------------- also today
d.text((12, 894), "ALSO TODAY — 18 MORE STORIES, ALL DATED 3 DECEMBER 2026",
       font=font(SANSB, 12), fill=INK)
ALSO = [
    ("US jobless claims fall to 181,000 — lowest since 1969", "UPI"),
    ("González returns to Venezuela from exile", "AP"),
    ("EU agrees to curb Russian visas", "Reuters"),
    ("Russia summons UK, French envoys over fake transcript", "BBC"),
    ("Le Pen vows to revoke recognition of Palestine", "AP"),
    ("Six Bennett MPs back Eisenkot to oust Netanyahu", "Reuters"),
    ("Denmark signs French nuclear deterrence pact", "AP"),
    ("Bolivia jails ex-commander Zúñiga for 15 years", "AP"),
    ("UAE quits the Sudan mediation Quad", "Reuters"),
    ("Brazil passes a sweeping security law", "AP"),
    ("Rebels drive 1,725 from DR Congo into Burundi", "UN"),
    ("Vatican report on abusive monks is published", "AP"),
    ("Seoul upholds 5-year term for ex-first lady Kim Keon Hee", "AP"),
    ("Hasina delays her return home", "Reuters"),
    ("Haiti, El Salvador seize Carrefour stores", "AP"),
    ("Norway Labour ousts the Nobel Peace chair", "Reuters"),
    ("UN warns of famine in Somalia, South Sudan, Sudan", "UN"),
    ("Second Kyiv strike hits near another mall; metro shut", "Kyiv Post"),
]
COLW = 330
for i, (story, src) in enumerate(ALSO):
    col, row = i % 3, i // 3
    x = 12 + col * (COLW + 6)
    y = 912 + row * 12
    d.text((x, y), "▪", font=font(SANSB, 10), fill=ACCENT)
    d.text((x + 12, y), story, font=font(SANS, 10), fill=INK)
    sw = textw(story, font(SANS, 10))
    d.text((x + 12 + sw + 4, y), src, font=font(SANS, 9), fill=MUTED)

# ------------------------------------------------------------------- footer
hline(990)
d.text((12, 996), "Markets: Brent $92.94 (−2.5%)  ·  Nasdaq +0.3%  ·  Dow −0.2%  ·  Yen past 161/$",
       font=font(SANS, 10), fill=MUTED)
d.text((1012, 996), "THE WORLD · 3 DEC 2026", font=font(SANSB, 10), fill=MUTED, anchor="ra")

os.makedirs(OUT_DIR, exist_ok=True)
out = os.path.join(OUT_DIR, "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
