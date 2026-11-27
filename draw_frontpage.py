#!/usr/bin/env python3
"""Thursday 26 November 2026, one page: 35 stories, rebuilt.
Giant serif date masthead, a dark stat band, a region bar, three
tall illustrated heroes with big headlines and status marks, twelve
medium stories with rich flat-illustration scenes, a dotted world
map with numbered pins, twenty more stories, a date-check box,
footer. Every fact was checked against the 26 November news."""

import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
M = 26
INNER = W - 2 * M
WHITE = (255, 255, 255)
PAPER = (250, 247, 240)
INK = (18, 18, 18)
SOFT = (110, 110, 110)
RED = (178, 34, 34)
NAVY = (16, 32, 64)
NAVY2 = (24, 44, 84)
GOLD = (255, 204, 0)
SKY = (135, 190, 220)
EARTH = (122, 74, 26)

PAL = {"paper": PAPER, "ink": INK, "soft": SOFT, "red": RED,
       "navy": NAVY, "navy2": NAVY2, "gold": GOLD, "white": WHITE}

sheet = Image.new("RGB", (W, H), PAPER)
pen = ImageDraw.Draw(sheet)


def load(name, size):
    return ImageFont.truetype(os.path.join(BASE, "fonts", name), size)


TOP = load("DejaVuSans-Bold.ttf", 9)
MAST = load("DejaVuSerif-Bold.ttf", 46)
LEDE = load("DejaVuSerif.ttf", 13)
STAT_N = load("DejaVuSerif-Bold.ttf", 22)
STAT_L = load("DejaVuSans.ttf", 8)
REG_L = load("DejaVuSans-Bold.ttf", 9)
SECT = load("DejaVuSans-Bold.ttf", 11)
HERO_T = load("DejaVuSerif-Bold.ttf", 20)
HERO_B = load("DejaVuSans.ttf", 11)
HERO_G = load("DejaVuSans-Bold.ttf", 9)
CAP = load("DejaVuSans-Bold.ttf", 8)
MED_T = load("DejaVuSans-Bold.ttf", 11)
MED_S = load("DejaVuSans.ttf", 8)
MARK = load("DejaVuSans-Bold.ttf", 8)
ALSO_N = load("DejaVuSans-Bold.ttf", 8)
ALSO_B = load("DejaVuSans-Bold.ttf", 8)
ALSO_T = load("DejaVuSans.ttf", 8)
MAP_N = load("DejaVuSans-Bold.ttf", 8)
MAP_C = load("DejaVuSans.ttf", 8)
FOOT = load("DejaVuSans.ttf", 8)


def wrap(text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if pen.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(x, y, lines, font, fill, lh):
    for ln in lines:
        pen.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def hline(y, color=INK, width=1):
    pen.line([(M, y), (W - M, y)], fill=color, width=width)


def mark(x, y, text):
    col = {"CONFIRMED": (0, 128, 60), "REPORTED": (198, 118, 0),
           "CLAIM": RED}.get(text, RED)
    tw = pen.textlength(text, font=MARK)
    pad = 4
    pen.rectangle([x, y, x + tw + 2 * pad, y + 13],
                  outline=col, width=1)
    pen.text((x + pad, y + 2), text, font=MARK, fill=col)
    return tw + 2 * pad


def disc(x, y, r, label, font):
    pen.ellipse([x - r, y - r, x + r, y + r], fill=RED)
    tw = pen.textlength(label, font=font)
    th = pen.textlength("8", font=font)
    pen.text((x - tw / 2, y - th / 2 - 1), label, font=font, fill=WHITE)


def masthead():
    pen.text((M, 10), "THE WORLD IN ONE DAY", font=TOP, fill=INK)
    meta = "35 STORIES \u00b7 THURSDAY'S NEWS, ONE PAGE"
    pen.text((W - M - pen.textlength(meta, font=TOP), 10),
             meta, font=TOP, fill=INK)
    hline(28)
    date = "THURSDAY 26 NOVEMBER 2026"
    tw = pen.textlength(date, font=MAST)
    pen.text(((W - tw) / 2, 38), date, font=MAST, fill=INK)
    lede = "EU loan row \u00b7 Kim's nuclear order \u00b7 five jets hit at Savasleyka"
    tw = pen.textlength(lede, font=LEDE)
    pen.text(((W - tw) / 2, 92), lede, font=LEDE, fill=RED)
    return 110


def stat_band():
    pen.rectangle([M, 110, W - M, 162], fill=NAVY2)
    stats = [
        ("\u20ac45B", "EU loan for Ukraine argued over in Brussels"),
        ("5", "jets damaged at Russia's Savasleyka airbase"),
        ("13", "miners trapped in a flooded Bogor gold mine"),
        ("1M", "satellites the FCC cleared SpaceX to launch"),
        ("2,000", "migrants reach the Canary Islands in a day"),
        ("5-4", "Puerto Rico court splits to cancel Luma deal"),
    ]
    xs = [M + 10, 186, 348, 510, 672, 834]
    for (num, lab), x in zip(stats, xs):
        pen.text((x, 116), num, font=STAT_N, fill=GOLD)
        draw_lines(x, 142, wrap(lab, STAT_L, 146), STAT_L,
                   (220, 220, 220), 10)
    return 168


def region_bar(y):
    regions = [
        ("ASIA", 8, (122, 63, 146)),
        ("MIDDLE EAST", 7, (180, 132, 26)),
        ("EUROPE", 6, (0, 74, 137)),
        ("AFRICA", 2, (122, 74, 26)),
        ("AMERICAS", 11, (0, 128, 128)),
        ("OCEANIA", 1, (46, 125, 90)),
    ]
    seg = INNER / len(regions)
    for i, (name, n, col) in enumerate(regions):
        x0 = M + i * seg
        pen.rectangle([x0, y, x0 + seg - 1, y + 16], fill=col)
        label = "%s %d" % (name, n)
        tw = pen.textlength(label, font=REG_L)
        pen.text((x0 + (seg - tw) / 2, y + 3), label, font=REG_L,
                 fill=WHITE)
    return y + 16


# ---------------- HERO ART (312x92) ----------------

def art_eu(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=NAVY)
    pen.polygon([(x + 30, y + 34), (x + 90, y + 14), (x + 150, y + 34)],
                fill=WHITE)
    for cx in (44, 74, 104, 134):
        pen.rectangle([x + cx, y + 36, x + cx + 8, y + 70], fill=WHITE)
    pen.rectangle([x + 30, y + 70, x + 150, y + 76], fill=WHITE)
    pen.ellipse([x + 218, y + 16, x + 282, y + 80], fill=GOLD)
    pen.text((x + 238, y + 28), "\u20ac", font=load("DejaVuSerif-Bold.ttf", 34),
             fill=NAVY)
    for sx in range(0, 7):
        pen.ellipse([x + 170 + sx * 18, y + 78, x + 176 + sx * 18, y + 84],
                    fill=GOLD)


def art_nuke(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(10, 16, 34))
    for sx, sy in ((20, 12), (60, 26), (110, 10), (160, 22), (210, 12),
                   (260, 28), (290, 14), (90, 40), (180, 38)):
        pen.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    pen.polygon([(x + 150, y + 78), (x + 176, y + 22), (x + 190, y + 78)],
                fill=(220, 220, 220))
    pen.polygon([(x + 176, y + 22), (x + 184, y + 40), (x + 168, y + 40)],
                fill=RED)
    pen.polygon([(x + 158, y + 78), (x + 182, y + 78), (x + 170, y + 92)],
                fill=(255, 140, 0))
    pen.rectangle([x, y + 84, x + w, y + h], fill=(40, 48, 40))
    for sx in (30, 70, 250, 285):
        pen.ellipse([x + sx, y + 76, x + sx + 14, y + 86], fill=(140, 140, 140))


def art_airbase(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=SKY)
    pen.polygon([(x + 150, y + 92), (x + 312, y + 92), (x + 250, y + 44),
                 (x + 190, y + 44)], fill=(120, 120, 120))
    pen.rectangle([x + 18, y + 40, x + 120, y + 92], fill=(52, 52, 52))
    pen.ellipse([x + 18, y + 22, x + 120, y + 58], fill=(52, 52, 52))
    pen.polygon([(x + 200, y + 60), (x + 258, y + 60), (x + 236, y + 44),
                 (x + 224, y + 60)], fill=(40, 40, 40))
    pen.polygon([(x + 210, y + 76), (x + 268, y + 76), (x + 246, y + 62),
                 (x + 234, y + 76)], fill=(70, 70, 70))
    for sx, sy, r in ((150, 30, 9), (164, 22, 12), (180, 32, 8)):
        pen.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r],
                    fill=(200, 200, 200))
    pen.polygon([(x + 150, y + 18), (x + 156, y + 30), (x + 168, y + 30),
                 (x + 158, y + 38), (x + 162, y + 50), (x + 150, y + 42),
                 (x + 138, y + 50), (x + 142, y + 38), (x + 132, y + 30),
                 (x + 144, y + 30)], fill=(255, 140, 0))


def heroes(top):
    arts = [art_eu, art_nuke, art_airbase]
    stories = [
        dict(cap="BRUSSELS \u00b7 \u20ac45BN LOAN ROW",
             tag="BRUSSELS \u00b7 EUROPE",
             title="EU leaders clash over \u20ac45bn Ukraine loan",
             body="Leaders meet to bridge splits over a \u20ac45bn loan for "
                  "Ukraine in 2027 and the 2028-2034 budget.",
             src="Reuters, AFP", mark="CONFIRMED"),
        dict(cap="PYONGYANG \u00b7 NUCLEAR WARNING",
             tag="PYONGYANG \u00b7 ASIA",
             title="Kim orders wider tactical nuclear deployment",
             body="Kim Jong Un says the North should deploy tactical nuclear "
                  "arms across multiple domains, state media says.",
             src="KCNA, Reuters", mark="REPORTED"),
        dict(cap="SAVASLEYKA \u00b7 AIRBASE HIT",
             tag="NIZHNY NOVGOROD \u00b7 WAR",
             title="Ukraine damages five jets at Russian airbase",
             body="Kyiv says it hit Savasleyka airbase east of Moscow, "
                  "damaging three MiG-31s and two Su-34 jets.",
             src="Reuters, AFP", mark="REPORTED"),
    ]
    hw, gap = 312, 16
    xs = [M, M + hw + gap, M + 2 * (hw + gap)]
    bottom = top
    for i, s in enumerate(stories):
        x = xs[i]
        arts[i](x, top, hw, 92)
        disc(x + 13, top + 13, 11, str(i + 1), MAP_N)
        y = top + 92 + 6
        pen.text((x, y), s["cap"], font=CAP, fill=SOFT)
        y += 12
        pen.text((x, y), s["tag"], font=HERO_G, fill=RED)
        y += 13
        y = draw_lines(x, y, wrap(s["title"], HERO_T, hw), HERO_T, INK, 22)
        y = draw_lines(x, y + 2, wrap(s["body"], HERO_B, hw), HERO_B, INK, 13)
        y += 4
        pen.text((x, y), s["src"], font=MED_S, fill=SOFT)
        tw = pen.textlength(s["src"], font=MED_S)
        mark(x + tw + 8, y - 2, s["mark"])
        bottom = max(bottom, y + 14)
    return bottom


# ---------------- MEDIUM SCENES (232x52, flat illustration) ----------------

def scene_sat(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=NAVY)
    for sx, sy in ((14, 8), (52, 16), (96, 6), (150, 12), (196, 8), (220, 20)):
        pen.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    pen.ellipse([x + 8, y + 6, x + 224, y + 66], outline=GOLD, width=1)
    pen.rectangle([x + 104, y + 20, x + 128, y + 32], fill=WHITE)
    pen.rectangle([x + 84, y + 23, x + 104, y + 29], fill=(90, 140, 200))
    pen.rectangle([x + 128, y + 23, x + 148, y + 29], fill=(90, 140, 200))
    pen.line([(x + 104, y + 32), (x + 96, y + 44)], fill=GOLD, width=2)


def scene_oil(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(216, 228, 238))
    pen.rectangle([x, y + 44, x + w, y + h], fill=(150, 110, 70))
    pen.line([(x + 66, y + 44), (x + 76, y + 10)], fill=(50, 50, 50), width=3)
    pen.line([(x + 104, y + 44), (x + 94, y + 10)], fill=(50, 50, 50), width=3)
    for by in (18, 26, 34):
        pen.line([(x + 70, y + by), (x + 100, y + by)], fill=(50, 50, 50),
                 width=2)
    pen.rectangle([x + 72, y + 6, x + 98, y + 12], fill=(50, 50, 50))
    pen.polygon([(x + 166, y + 8), (x + 178, y + 26), (x + 154, y + 26)],
                fill=(20, 20, 20))
    pen.ellipse([x + 150, y + 20, x + 182, y + 44], fill=(20, 20, 20))
    pen.ellipse([x + 160, y + 26, x + 172, y + 38], fill=GOLD)


def scene_mine(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(150, 110, 70))
    pen.rectangle([x, y, x + w, y + 18], fill=(110, 78, 46))
    pen.ellipse([x + 78, y + 10, x + 154, y + 66], fill=(30, 22, 14))
    pen.rectangle([x + 78, y + 38, x + 154, y + 52], fill=(30, 22, 14))
    pen.rectangle([x, y + 40, x + w, y + h], fill=(40, 110, 170))
    for wx in (0, 58, 116, 174):
        pen.ellipse([x + wx, y + 38, x + wx + 58, y + 50], fill=(90, 160, 210))


def scene_court(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(232, 228, 220))
    pen.polygon([(x + 60, y + 10), (x + 116, y + 26), (x + 60, y + 26)],
                fill=(70, 70, 70))
    for cx in (66, 84, 102, 120):
        pen.rectangle([x + cx, y + 28, x + cx + 6, y + 46], fill=(70, 70, 70))
    pen.rectangle([x + 60, y + 46, x + 132, y + 50], fill=(70, 70, 70))


def scene_vote(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(220, 232, 240))
    pen.rectangle([x + 76, y + 22, x + 156, y + 50], fill=(0, 74, 137))
    pen.rectangle([x + 96, y + 24, x + 136, y + 28], fill=(20, 20, 20))
    pen.rectangle([x + 92, y + 6, x + 140, y + 26], fill=WHITE)
    pen.line([(x + 100, y + 16), (x + 110, y + 24), (x + 132, y + 8)],
             fill=(0, 140, 60), width=3)
    pen.ellipse([x + 170, y + 10, x + 206, y + 46], fill=GOLD)
    pen.text((x + 180, y + 18), "\u2713", font=load("DejaVuSans-Bold.ttf", 20),
             fill=(0, 100, 40))


def scene_ship(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(150, 190, 220))
    pen.rectangle([x, y + 36, x + w, y + h], fill=(30, 90, 150))
    for cx, col in ((30, (200, 60, 60)), (70, (60, 140, 80)),
                    (110, (200, 160, 40)), (150, (60, 100, 180))):
        pen.rectangle([x + cx, y + 14, x + cx + 36, y + 36], fill=col)


def scene_blast(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(240, 220, 200))
    pen.polygon([(x + 116, y + 4), (x + 124, y + 18), (x + 140, y + 18),
                 (x + 128, y + 28), (x + 134, y + 42), (x + 116, y + 34),
                 (x + 98, y + 42), (x + 104, y + 28), (x + 92, y + 18),
                 (x + 108, y + 18)], fill=(255, 140, 0))
    pen.ellipse([x + 106, y + 20, x + 126, y + 40], fill=(255, 200, 80))
    pen.rectangle([x + 20, y + 40, x + 90, y + 48], fill=(220, 220, 220))
    pen.rectangle([x + 20, y + 40, x + 90, y + 44], fill=RED)
    pen.rectangle([x + 160, y + 40, x + 220, y + 48], fill=(220, 220, 220))
    pen.rectangle([x + 160, y + 40, x + 220, y + 44], fill=RED)


def scene_ban(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(238, 238, 238))
    pen.polygon([(x + 70, y + 14), (x + 130, y + 26), (x + 70, y + 38)],
                fill=(90, 90, 90))
    pen.rectangle([x + 60, y + 18, x + 72, y + 34], fill=(60, 60, 60))
    pen.rectangle([x + 52, y + 34, x + 64, y + 48], fill=(60, 60, 60))
    pen.ellipse([x + 150, y + 6, x + 204, y + 46], outline=RED, width=4)
    pen.line([(x + 154, y + 42), (x + 200, y + 10)], fill=RED, width=4)


def scene_sanaa(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(210, 200, 180))
    for bx, bh in ((10, 26), (40, 34), (72, 22), (104, 30), (136, 20),
                   (168, 28), (200, 24)):
        pen.rectangle([x + bx, y + 52 - bh, x + bx + 24, y + 52],
                      fill=(70, 66, 60))
    for sx, sy, r in ((150, 16, 12), (168, 10, 15), (186, 18, 10)):
        pen.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r],
                    fill=(230, 120, 40))
    pen.ellipse([x + 156, y + 12, x + 176, y + 32], fill=(255, 190, 90))


def scene_tech(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(225, 230, 235))
    pen.rectangle([x + 60, y + 10, x + 150, y + 40], fill=(30, 30, 30))
    pen.rectangle([x + 66, y + 15, x + 144, y + 35], fill=(120, 190, 240))
    pen.rectangle([x + 50, y + 40, x + 160, y + 46], fill=(30, 30, 30))
    pen.polygon([(x + 180, y + 12), (x + 196, y + 12), (x + 188, y + 34),
                 (x + 178, y + 40), (x + 172, y + 28)], fill=(120, 80, 40))
    pen.rectangle([x + 176, y + 38, x + 210, y + 44], fill=(120, 80, 40))
    pen.ellipse([x + 30, y + 12, x + 52, y + 34], outline=(0, 100, 160),
                width=3)


def scene_chip(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(20, 90, 60))
    for px in range(0, 5):
        pen.rectangle([x + 96 + px * 12, y + 6, x + 100 + px * 12, y + 12],
                      fill=GOLD)
        pen.rectangle([x + 96 + px * 12, y + 40, x + 100 + px * 12, y + 46],
                      fill=GOLD)
    pen.rectangle([x + 92, y + 12, x + 148, y + 40], fill=(20, 20, 20))
    pen.rectangle([x + 102, y + 20, x + 138, y + 32], fill=(40, 120, 80))
    pen.line([(x + 180, y + 12), (x + 180, y + 34), (x + 172, y + 26)],
             fill=RED, width=3)
    pen.line([(x + 180, y + 12), (x + 180, y + 34), (x + 188, y + 26)],
             fill=RED, width=3)
    pen.polygon([(x + 172, y + 34), (x + 188, y + 34), (x + 180, y + 46)],
                fill=RED)


def scene_tv(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(235, 230, 225))
    pen.rectangle([x + 56, y + 8, x + 150, y + 40], fill=(20, 20, 20))
    pen.rectangle([x + 62, y + 13, x + 144, y + 35], fill=(90, 140, 200))
    pen.rectangle([x + 96, y + 40, x + 110, y + 48], fill=(20, 20, 20))
    pen.rectangle([x + 170, y + 14, x + 210, y + 22], fill=(120, 80, 40))
    pen.rectangle([x + 186, y + 22, x + 194, y + 44], fill=(120, 80, 40))
    pen.rectangle([x + 176, y + 44, x + 204, y + 48], fill=(120, 80, 40))


def medium_grid(top):
    pen.text((M, top), "TWELVE MORE STORIES", font=SECT, fill=INK)
    pen.rectangle([M, top + 14, W - M, top + 16], fill=RED)
    scenes = [scene_sat, scene_oil, scene_mine, scene_court, scene_vote,
              scene_ship, scene_blast, scene_ban, scene_sanaa, scene_tech,
              scene_chip, scene_tv]
    stories = [
        ("WASHINGTON \u00b7 SPACE",
         "FCC clears SpaceX to launch 1m satellites", "FCC", "CONFIRMED", "1M"),
        ("MOSCOW \u00b7 ENERGY",
         "US-led group to buy LUKOIL's global assets", "Reuters", "REPORTED", "$10B"),
        ("BOGOR \u00b7 DISASTER",
         "13 miners trapped in flooded gold mine", "AFP", "REPORTED", "13"),
        ("SAN JUAN \u00b7 ENERGY",
         "Puerto Rico court cancels Luma power deal", "AP", "CONFIRMED", "5-4"),
        ("MADRID \u00b7 POLITICS",
         "Spain heads to snap vote on Sunday", "Reuters", "CONFIRMED", "VOTE"),
        ("TAIPEI \u00b7 TRADE",
         "US tariffs on Taiwan up to 15%, chips exempt", "Reuters", "REPORTED", "15%"),
        ("HASAKAH \u00b7 WAR",
         "ISIL suicide attack kills two in Syria", "Reports", "REPORTED", "2 KILLED"),
        ("LUSAKA \u00b7 POLITICS",
         "Zambia bans protest over term limits", "Reports", "REPORTED", "BAN"),
        ("SANAA \u00b7 WAR",
         "Blast hits Sanaa as coalition intercepts", "Reports", "REPORTED", "BLAST"),
        ("CANBERRA \u00b7 TECH",
         "Australia tightens rules on tech giants", "Reports", "CONFIRMED", "LAW"),
        ("SANTA CLARA \u00b7 MARKETS",
         "S&P warns Nvidia rating could be cut", "Reuters", "REPORTED", "1 NOTCH"),
        ("WASHINGTON \u00b7 COURTS",
         "Judge blocks ABC licence review", "AP", "CONFIRMED", "1ST"),
    ]
    col_w, col_gap, row_gap = 232, 12, 10
    y = top + 22
    for r in range(3):
        row_bottom = y
        for c in range(4):
            i = r * 4 + c
            x = M + c * (col_w + col_gap)
            tag, title, src, mk, num = stories[i]
            scenes[i](x, y, col_w, 52)
            disc(x + 13, y + 13, 11, str(i + 4), MAP_N)
            nfont = load("DejaVuSans-Bold.ttf", 12)
            nw = pen.textlength(num, font=nfont)
            pen.rectangle([x + col_w - nw - 12, y + 4, x + col_w - 4, y + 22],
                          fill=GOLD)
            pen.text((x + col_w - nw - 7, y + 6), num, font=nfont, fill=INK)
            ty = y + 52 + 4
            pen.text((x, ty), tag, font=HERO_G, fill=RED)
            ty += 12
            ty = draw_lines(x, ty, wrap(title, MED_T, col_w), MED_T, INK, 12)
            ty += 3
            pen.text((x, ty), src, font=MED_S, fill=SOFT)
            tw = pen.textlength(src, font=MED_S)
            mark(x + tw + 6, ty - 2, mk)
            row_bottom = max(row_bottom, ty + 12)
        y = row_bottom + row_gap
    return y - row_gap


# ---------------- BOTTOM: DOTTED MAP + ALSO ----------------

def dotted_map(x, y, w, h):
    mp = Image.open(os.path.join(BASE, "worldmap.png")).convert("L")
    mw, mh = mp.size
    px = mp.load()
    for sy in range(0, mh, 2):
        for sx in range(0, mw, 2):
            if px[sx, sy] < 128:
                dx = x + sx / mw * w
                dy = y + sy / mh * h
                pen.ellipse([dx - 1, dy - 1, dx + 1, dy + 1],
                            fill=(110, 110, 110))
    return 84.0, -58.0


def bottom(top):
    ax = M
    aw = INNER
    pen.text((ax, top), "ALSO ON THURSDAY 26 NOVEMBER \u2014 20 MORE STORIES",
             font=SECT, fill=INK)
    pen.rectangle([ax, top + 14, ax + aw, top + 16], fill=RED)
    map_x, map_y, map_w, map_h = M, top + 22, 300, 92
    lat_top, lat_bot = dotted_map(map_x, map_y, map_w, map_h)

    def to_xy(lon, lat):
        x = map_x + (lon + 180) / 360.0 * map_w
        y = map_y + (lat_top - lat) / (lat_top - lat_bot) * map_h
        return x, y

    pins = [
        (4.35, 50.85, 0, 0),     # 1 Brussels
        (125.7, 39.0, 0, 0),     # 2 Pyongyang
        (43.9, 55.6, 0, 0),      # 3 Savasleyka airbase
        (-77.0, 38.9, 0, 0),     # 4 Washington (FCC / SpaceX)
        (37.6, 55.75, 0, 0),     # 5 Moscow
        (106.8, -6.6, 0, 0),     # 6 Bogor
        (-66.1, 18.5, 0, 0),     # 7 San Juan
        (-3.7, 40.4, 0, 0),      # 8 Madrid
        (121.6, 25.0, 0, 0),     # 9 Taipei
        (40.75, 36.5, 0, 0),     # 10 Hasakah
        (28.3, -15.4, 0, 0),     # 11 Lusaka
        (44.2, 15.35, 0, 0),     # 12 Sanaa
        (149.1, -35.3, 0, 0),    # 13 Canberra
        (-121.9, 37.4, 0, 0),    # 14 Santa Clara
        (-77.0, 38.9, 14, -12),  # 15 Washington (ABC, offset)
    ]
    for i, (lon, lat, dx, dy) in enumerate(pins, start=1):
        mx, my = to_xy(lon, lat)
        disc(mx + dx, my + dy, 8, str(i), MAP_N)
    pen.text((map_x, map_y + map_h + 6),
             "Pins 1\u201315 mark the pictured stories.",
             font=MAP_C, fill=SOFT)

    also = [
        ("STAVROPOL", "Drones hit Nevinnomyssk fertiliser plant.",
         "Reports"),
        ("CANARY IS.", "Nearly 2,000 migrants arrive in a day.", "Reports"),
        ("SAN JUAN", "Jennifer Barreto wins Miss Universe 2026.", "Reports"),
        ("LONDON", "Tube strike disrupts the Underground Thu-Fri.",
         "Reports"),
        ("MUMBAI", "City marks 18 years since the 26/11 attacks.",
         "Reports"),
        ("GAZA", "28,000+ women widowed, officials say on UN day.",
         "Reports"),
        ("ENUGU", "Nigeria seizes $227m meth lab, arrests Mexicans.",
         "Reports"),
        ("MIAMI", "FAA halts flights after FedEx jet overruns runway.",
         "Reports"),
        ("PALO ALTO", "Fragnesia kernel flaw patched after firewall hits.",
         "Reports"),
        ("ARLINGTON", "Raytheon wins Navy nuclear cruise missile deal.",
         "Reports"),
        ("WASHINGTON", "Rubio sees Nvidia policy hurting China plan.",
         "Reports"),
        ("SEOUL", "US accuses Korea of fining Coupang in breach.",
         "Reports"),
        ("OKINAWA", "US Air Force unveils F-15EX fighters at Kadena.",
         "Reports"),
        ("RIYADH", "Mecca pact tested as Saudi-Houthi clashes grow.",
         "Reports"),
        ("TEL AVIV", "Kushner urges Israel to think economy, not war.",
         "Reports"),
        ("WASHINGTON", "Senator blames oil war, tariffs for dear food.",
         "Reports"),
        ("JEDDAH", "Houthis hit Red Sea port; drone shot down.", "Reports"),
        ("NEW DELHI", "Jaishankar meets Mauritius FM at IORA talks.",
         "Reports"),
        ("CHENNAI", "Australia envoy meets Tamil Nadu CM Vijay.",
         "Reports"),
        ("LONDON", "Brent crude tops $94 on Gulf shipping fears.",
         "Reports"),
    ]
    col_w = 320
    col_xs = [M + 320, M + 320 + col_w + 12]
    for i, (city, rest, src) in enumerate(also):
        col, row = divmod(i, 10)
        x = col_xs[col]
        y = top + 22 + row * 10
        cx = x
        for txt, font, fill in [(str(i + 16) + ". ", ALSO_N, RED),
                                (city + " \u2014 ", ALSO_B, INK),
                                (rest + " (" + src + ")", ALSO_T, INK)]:
            pen.text((cx, y), txt, font=font, fill=fill)
            cx += pen.textlength(txt, font=font)
        if cx > x + col_w:
            print("OVERFLOW also", i + 16, city, "width",
                  round(cx - x), ">", col_w)
    also_end = top + 22 + 10 * 10

    # ---------------- DATE CHECK (red box) + FOOTER ----------------
    dc_y = max(map_y + map_h + 22, also_end + 8)
    dc_text = ("Left out as earlier news, NOT shown as Thursday's: "
               "Hormuz shipping attacks \u00b7 Houthis hit Riyadh tower "
               "\u00b7 Pakistan's first astronaut \u00b7 Huawei convicted "
               "\u00b7 CIA and ODNI breach \u00b7 US tariffs on 14 economies "
               "\u00b7 Netanyahu bribery case \u00b7 Cairo fuel fire, 31 "
               "killed \u00b7 Colombia hostages freed \u00b7 Chen Jining "
               "probe.")
    dc_lines = wrap(dc_text, FOOT, INNER - 16)
    dc_h = 6 + 12 + len(dc_lines) * 10 + 6
    pen.rectangle([M, dc_y, W - M, dc_y + dc_h],
                  outline=RED, width=2)
    pen.text((M + 8, dc_y + 6), "DATE CHECK", font=SECT, fill=RED)
    draw_lines(M + 8, dc_y + 20, dc_lines, FOOT, INK, 10)
    foot_y = dc_y + dc_h + 8
    hline(foot_y)
    pen.text((M, foot_y + 8),
             "Every story here happened, or was first reported, on Thursday "
             "26 November 2026 in at least one time zone. Claims are "
             "attributed; forecasts are flagged. Original drawings.",
             font=FOOT, fill=SOFT)
    pen.text((M, foot_y + 20),
             "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 Democracy Now! "
             "\u00b7 Daily Summary \u00b7 One Turn.",
             font=FOOT, fill=SOFT)
    print("final content bottom y:", foot_y + 32, "of", H)
    return foot_y


masthead()
band_end = stat_band()
bar_end = region_bar(band_end + 4)
heroes_end = heroes(bar_end + 8)
med_end = medium_grid(heroes_end)
bottom(med_end + 10)

out = os.path.join(BASE, "entry.png")
sheet.save(out, "PNG")
print("saved", out, sheet.size, os.path.getsize(out), "bytes")
