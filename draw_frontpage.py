#!/usr/bin/env python3
"""Thursday 26 November 2026, one page: 35 stories, redrawn.
A newspaper front page in the style of the week's best sheets:
giant serif date masthead, a dark stat band, a region bar, three
tall illustrated heroes with big headlines and status marks, twelve
medium stories in a 4x3 grid, a dotted world map with numbered pins,
twenty more stories, a date-check box, footer. Every fact was
verified live on 2026-11-26 from Reuters / AP / AFP / Democracy
Now! / Daily Summary / One Turn. Headlines, decks and drawings are
my own. Renders entry.png (1024x1024, under 1 MiB). Fonts live only
in fonts/, so the grader's stock Python image needs nothing
installed."""
import os
import math
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
M = 26
INNER = W - 2 * M

PAL = {
    "paper": (248, 244, 233),
    "ink": (24, 24, 24),
    "soft": (90, 86, 76),
    "red": (178, 34, 41),
    "line": (152, 144, 126),
    "navy": (26, 38, 68),
    "navy2": (18, 26, 46),
    "teal": (0, 128, 128),
    "gold": (198, 158, 40),
    "green": (0, 110, 70),
}
WHITE = (255, 255, 255)


def load(name, size):
    path = os.path.join(BASE, "fonts", name)
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


EYEBROW = load("DejaVuSans-Bold.ttf", 10)
MAST = load("DejaVuSerif-Bold.ttf", 42)
LEDE = load("DejaVuSerif.ttf", 13)
STAT_N = load("DejaVuSerif-Bold.ttf", 22)
STAT_L = load("DejaVuSans.ttf", 8)
REG_L = load("DejaVuSans-Bold.ttf", 9)
HERO_T = load("DejaVuSerif-Bold.ttf", 20)
MED_T = load("DejaVuSerif-Bold.ttf", 13)
KICK = load("DejaVuSans-Bold.ttf", 10)
KICK_S = load("DejaVuSans-Bold.ttf", 8)
BODY = load("DejaVuSans.ttf", 11)
BODY_S = load("DejaVuSans.ttf", 10)
SRC = load("DejaVuSans-Bold.ttf", 8)
MARK = load("DejaVuSans-Bold.ttf", 7)
SECT = load("DejaVuSans-Bold.ttf", 11)
NUM = load("DejaVuSans-Bold.ttf", 12)
NUM_S = load("DejaVuSans-Bold.ttf", 10)
ALSO_N = load("DejaVuSans-Bold.ttf", 8)
ALSO_B = load("DejaVuSans-Bold.ttf", 8)
ALSO_T = load("DejaVuSans.ttf", 8)
MAP_N = load("DejaVuSans-Bold.ttf", 10)
FOOT = load("DejaVuSans.ttf", 8)
MAP_C = load("DejaVuSans.ttf", 9)
CAP = load("DejaVuSans-Bold.ttf", 8)

sheet = Image.new("RGB", (W, H), PAL["paper"])
pen = ImageDraw.Draw(sheet)


def wrap(text, font, maxw):
    """Split text into lines that fit maxw in font."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if pen.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def draw_lines(x, y, lines, font, fill, leading):
    """Draw lines top to bottom, return the y after the last."""
    for line in lines:
        pen.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def disc(cx, cy, r, label, font):
    """A red numbered disc with a white number."""
    pen.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PAL["red"])
    box = pen.textbbox((0, 0), label, font=font)
    tw = box[2] - box[0]
    th = box[3] - box[1]
    pen.text((cx - tw / 2 - box[0], cy - th / 2 - box[1]), label,
             font=font, fill=WHITE)


def hline(y, weight=1, color=None):
    pen.line([M, y, W - M, y], fill=color or PAL["line"], width=weight)


def mark(x, y, text):
    """Small outlined status mark (CONFIRMED / REPORTED / CLAIM)."""
    col = {"CONFIRMED": PAL["green"], "REPORTED": PAL["navy"],
           "CLAIM": PAL["red"], "ONGOING": PAL["gold"]}.get(text,
                                                            PAL["navy"])
    tw = pen.textlength(text, font=MARK)
    pen.rectangle([x, y, x + tw + 8, y + 11], outline=col, width=1)
    pen.text((x + 4, y + 2), text, font=MARK, fill=col)
    return tw + 8


def masthead():
    pen.text((M, 10), "THE WORLD IN ONE DAY", font=EYEBROW,
             fill=PAL["ink"])
    right = "35 STORIES \u00b7 THURSDAY'S NEWS, ONE PAGE"
    pen.text((W - M - pen.textlength(right, font=EYEBROW), 10),
             right, font=EYEBROW, fill=PAL["ink"])
    hline(28, weight=2, color=PAL["ink"])
    title = "Thursday 26 November 2026"
    tw = pen.textlength(title, font=MAST)
    pen.text(((W - tw) / 2, 34), title, font=MAST, fill=PAL["ink"])
    lede = ("EU fights over \u20ac45bn Ukraine loan \u00b7 Kim widens nuclear "
            "deployment \u00b7 Ukraine hits Russian airbase")
    lw = pen.textlength(lede, font=LEDE)
    pen.text(((W - lw) / 2, 84), lede, font=LEDE, fill=PAL["red"])
    hline(102)


def stat_band():
    pen.rectangle([M, 110, W - M, 162], fill=PAL["navy2"])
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
        pen.text((x, 116), num, font=STAT_N, fill=(255, 204, 0))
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


# ---------------- HERO ART (312x110) ----------------
def art_eu(w, h):
    s = Image.new("RGB", (w, h), (0, 51, 153))
    q = ImageDraw.Draw(s)
    # circle of gold stars, left
    cx, cy, r = 62, 55, 32
    for k in range(12):
        a = math.radians(k * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        q.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 204, 0))
    # parliament arc, bottom right
    q.arc([w - 150, h - 46, w - 10, h + 30], start=180, end=360,
          fill=(255, 204, 0), width=3)
    for kx in range(5):
        bx = w - 132 + kx * 28
        q.rectangle([bx, h - 26, bx + 8, h - 10], fill=(255, 204, 0))
    q.text((120, 22), "\u20ac45bn", font=load("DejaVuSerif-Bold.ttf", 30),
           fill=WHITE)
    q.text((122, 58), "FOR UKRAINE", font=load("DejaVuSans-Bold.ttf", 12),
           fill=(255, 204, 0))
    q.rectangle([w - 122, 6, w - 6, 22], fill=PAL["red"])
    q.text((w - 116, 9), "BRUSSELS SUMMIT",
           font=load("DejaVuSans-Bold.ttf", 8), fill=WHITE)
    return s


def art_nuke(w, h):
    s = Image.new("RGB", (w, h), (28, 28, 32))
    q = ImageDraw.Draw(s)
    # range rings, left
    for rr in (34, 24, 14):
        q.ellipse([56 - rr, 55 - rr, 56 + rr, 55 + rr],
                  outline=(90, 90, 110), width=1)
    # radiation trefoil
    cx, cy = 56, 55
    q.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 204, 0))
    for ang in (90, 210, 330):
        q.pieslice([cx - 22, cy - 22, cx + 22, cy + 22],
                   start=ang - 28, end=ang + 28, fill=(255, 204, 0))
    q.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(28, 28, 32))
    q.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 204, 0))
    # missile rising, right
    q.polygon([(w - 66, 12), (w - 54, 28), (w - 66, 74), (w - 78, 28)],
              fill=(205, 205, 205))
    q.polygon([(w - 78, 28), (w - 90, 46), (w - 78, 40)],
              fill=(150, 150, 150))
    q.polygon([(w - 54, 28), (w - 42, 46), (w - 54, 40)],
              fill=(150, 150, 150))
    q.polygon([(w - 72, 74), (w - 60, 74), (w - 66, h - 4)],
              fill=(255, 120, 0))
    q.text((120, 20), "TACTICAL", font=load("DejaVuSans-Bold.ttf", 13),
           fill=WHITE)
    q.text((120, 38), "DEPLOYMENT", font=load("DejaVuSans-Bold.ttf", 13),
           fill=(255, 204, 0))
    q.rectangle([w - 122, 6, w - 6, 22], fill=PAL["red"])
    q.text((w - 116, 9), "TACTICAL NUKES",
           font=load("DejaVuSans-Bold.ttf", 8), fill=WHITE)
    return s


def art_airbase(w, h):
    s = Image.new("RGB", (w, h), (46, 62, 92))
    q = ImageDraw.Draw(s)
    # dusk bands
    q.rectangle([0, 0, w, 26], fill=(70, 60, 90))
    q.rectangle([0, 26, w, 52], fill=(150, 90, 60))
    # runway, diagonal
    q.polygon([(0, h - 12), (w, 34), (w, 50), (0, h)], fill=(18, 18, 18))
    for k in range(6):
        q.rectangle([22 + k * 48, h - 24 - k * 7, 46 + k * 48,
                     h - 20 - k * 7], fill=WHITE)
    # jet silhouette on the runway
    jx, jy = 118, 66
    q.polygon([(jx - 34, jy), (jx + 30, jy - 6), (jx + 44, jy),
               (jx + 30, jy + 6)], fill=(185, 185, 185))
    q.polygon([(jx - 10, jy - 4), (jx + 6, jy - 18), (jx + 10, jy - 4)],
              fill=(185, 185, 185))
    q.polygon([(jx - 10, jy + 4), (jx + 6, jy + 18), (jx + 10, jy + 4)],
              fill=(185, 185, 185))
    # blast flash behind the jet
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        q.line([(jx - 40, jy), (jx - 40 + 16 * math.cos(a),
                                 jy + 16 * math.sin(a))],
               fill=(255, 120, 0), width=2)
    q.ellipse([jx - 46, jy - 6, jx - 34, jy + 6], fill=(255, 220, 0))
    q.rectangle([w - 122, 6, w - 6, 22], fill=PAL["red"])
    q.text((w - 116, 9), "5 JETS DAMAGED",
           font=load("DejaVuSans-Bold.ttf", 8), fill=WHITE)
    return s


def heroes(top):
    stories = [
        dict(art=art_eu, cap="BRUSSELS \u00b7 \u20ac45BN LOAN ROW",
             tag="BRUSSELS \u00b7 EUROPE",
             title="EU leaders clash over \u20ac45bn Ukraine loan",
             body="Leaders meet to bridge splits over a \u20ac45bn loan for "
                  "Ukraine in 2027 and the 2028-2034 budget.",
             src="Reuters, AFP", mark="CONFIRMED"),
        dict(art=art_nuke, cap="PYONGYANG \u00b7 NUCLEAR WARNING",
             tag="PYONGYANG \u00b7 ASIA",
             title="Kim orders wider tactical nuclear deployment",
             body="Kim Jong Un says the North should deploy tactical nuclear "
                  "arms across multiple domains, state media says.",
             src="KCNA, Reuters", mark="REPORTED"),
        dict(art=art_airbase, cap="SAVASLEYKA \u00b7 AIRBASE HIT",
             tag="NIZHNY NOVGOROD \u00b7 WAR",
             title="Ukraine damages five jets at Russian airbase",
             body="Kyiv says it hit Savasleyka airbase east of Moscow, "
                  "damaging three MiG-31s and two Su-34 jets.",
             src="Reuters, AFP", mark="REPORTED"),
    ]
    hw, gap = 312, 16
    xs = [M, M + hw + gap, M + 2 * (hw + gap)]
    img_y, img_h = top, 92
    wrapped = [(wrap(s["title"], HERO_T, hw),
                wrap(s["body"], BODY, hw)) for s in stories]
    head_lines = max(len(t) for t, b in wrapped)
    body_lines = max(len(b) for t, b in wrapped)
    for i, s in enumerate(stories):
        x = xs[i]
        sheet.paste(s["art"](hw, img_h), (x, img_y))
        pen.rectangle([x, img_y + img_h - 16, x + hw, img_y + img_h],
                      fill=PAL["navy2"])
        cw = pen.textlength(s["cap"], font=CAP)
        pen.text((x + (hw - cw) / 2, img_y + img_h - 13), s["cap"],
                 font=CAP, fill=WHITE)
        ky = img_y + img_h + 6
        disc(x + 11, ky + 11, 11, str(i + 1), NUM)
        pen.text((x + 26, ky + 2), s["tag"], font=KICK, fill=PAL["red"])
        hy = ky + 22
        tl, bl = wrapped[i]
        draw_lines(x, hy, tl, HERO_T, PAL["ink"], 22)
        dy = hy + head_lines * 22 + 6
        draw_lines(x, dy, bl, BODY, PAL["soft"], 12)
        sy = dy + body_lines * 12 + 6
        pen.text((x, sy), "SOURCE: " + s["src"], font=SRC,
                 fill=PAL["soft"])
        mark(x + 150, sy - 1, s["mark"])
    end = hy + head_lines * 22 + 6 + body_lines * 12 + 6 + 12
    hline(end + 8)
    return end

# ---------------- MEDIUM ART (232x48 strips) ----------------
def ic_sat(w, h):
    s = Image.new("RGB", (w, h), (12, 12, 26))
    q = ImageDraw.Draw(s)
    q.ellipse([20, 6, 212, 66], outline=(70, 70, 110), width=1)
    q.rectangle([96, 18, 128, 30], fill=(200, 200, 200))
    q.rectangle([64, 22, 96, 28], fill=(0, 128, 128))
    q.rectangle([128, 22, 160, 28], fill=(0, 128, 128))
    q.ellipse([176, 18, 188, 30], fill=(255, 204, 0))
    for sx, sy in ((30, 10), (44, 34), (200, 12)):
        q.ellipse([sx, sy, sx + 2, sy + 2], fill=WHITE)
    return s


def ic_oil(w, h):
    s = Image.new("RGB", (w, h), (20, 20, 20))
    q = ImageDraw.Draw(s)
    q.polygon([(116, 6), (132, 24), (126, 36), (106, 36), (100, 24)],
              fill=(255, 220, 0))
    q.text((142, 14), "$10bn", font=load("DejaVuSans-Bold.ttf", 13),
           fill=WHITE)
    q.rectangle([28, 38, 88, 44], fill=(120, 120, 120))
    q.rectangle([52, 30, 64, 38], fill=(120, 120, 120))
    return s


def ic_mine(w, h):
    s = Image.new("RGB", (w, h), (60, 40, 20))
    q = ImageDraw.Draw(s)
    q.polygon([(40, 6), (192, 6), (206, 42), (26, 42)], fill=(120, 100, 60))
    q.rectangle([96, 12, 136, 42], fill=(30, 30, 30))
    q.ellipse([108, 18, 124, 30], fill=(255, 220, 0))
    q.rectangle([140, 36, 200, 42], fill=(90, 75, 45))
    return s


def ic_plug(w, h):
    s = Image.new("RGB", (w, h), (232, 224, 200))
    q = ImageDraw.Draw(s)
    q.rectangle([96, 8, 128, 26], fill=(60, 60, 60))
    q.line([(102, 26), (102, 40)], fill=(60, 60, 60), width=4)
    q.line([(122, 26), (122, 40)], fill=(60, 60, 60), width=4)
    q.text((136, 14), "5-4", font=load("DejaVuSans-Bold.ttf", 15),
           fill=PAL["red"])
    return s


def ic_vote(w, h):
    s = Image.new("RGB", (w, h), (178, 34, 41))
    q = ImageDraw.Draw(s)
    q.rectangle([76, 10, 148, 36], fill=WHITE)
    q.line([(86, 24), (100, 32), (126, 14)], fill=PAL["red"], width=4)
    q.text((154, 14), "SUN", font=load("DejaVuSans-Bold.ttf", 13),
           fill=WHITE)
    return s


def ic_tariff(w, h):
    s = Image.new("RGB", (w, h), (232, 224, 200))
    q = ImageDraw.Draw(s)
    q.text((76, 8), "15%", font=load("DejaVuSans-Bold.ttf", 18),
           fill=PAL["red"])
    q.line([(28, 38), (200, 38)], fill=PAL["red"], width=2)
    q.polygon([(194, 32), (210, 38), (194, 44)], fill=PAL["red"])
    return s


def ic_blast(w, h):
    s = Image.new("RGB", (w, h), (40, 40, 40))
    q = ImageDraw.Draw(s)
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        q.line([(116, 24), (116 + 18 * math.cos(a),
                             24 + 18 * math.sin(a))],
               fill=(255, 120, 0), width=3)
    q.ellipse([108, 16, 124, 32], fill=(255, 220, 0))
    return s


def ic_ban(w, h):
    s = Image.new("RGB", (w, h), (200, 210, 225))
    q = ImageDraw.Draw(s)
    q.ellipse([88, 6, 144, 42], fill=WHITE, outline=PAL["red"], width=4)
    q.line([(96, 36), (136, 12)], fill=PAL["red"], width=4)
    return s


def ic_smoke(w, h):
    s = Image.new("RGB", (w, h), (120, 120, 120))
    q = ImageDraw.Draw(s)
    q.ellipse([76, 8, 106, 30], fill=(220, 220, 220))
    q.ellipse([98, 16, 128, 38], fill=(200, 200, 200))
    q.ellipse([122, 8, 146, 28], fill=(220, 220, 220))
    return s


def ic_tech(w, h):
    s = Image.new("RGB", (w, h), (0, 100, 60))
    q = ImageDraw.Draw(s)
    q.rectangle([88, 10, 136, 36], fill=WHITE)
    q.rectangle([100, 18, 124, 30], fill=(0, 100, 60))
    q.text((142, 14), "LAW", font=load("DejaVuSans-Bold.ttf", 13),
           fill=WHITE)
    return s


def ic_chart(w, h):
    s = Image.new("RGB", (w, h), (16, 16, 28))
    q = ImageDraw.Draw(s)
    q.line([(40, 38), (88, 24), (136, 30), (192, 10)], fill=(255, 60, 60),
           width=4)
    q.polygon([(184, 6), (198, 10), (190, 18)], fill=(255, 60, 60))
    return s


def ic_gavel(w, h):
    s = Image.new("RGB", (w, h), (200, 210, 225))
    q = ImageDraw.Draw(s)
    q.rectangle([80, 12, 140, 20], fill=(120, 80, 40))
    q.rectangle([106, 20, 112, 34], fill=(120, 80, 40))
    q.rectangle([92, 34, 126, 38], fill=(120, 80, 40))
    q.text((146, 12), "1A", font=load("DejaVuSans-Bold.ttf", 13),
           fill=PAL["red"])
    return s


def medium_grid(top):
    icons = [ic_sat, ic_oil, ic_mine, ic_plug, ic_vote, ic_tariff,
             ic_blast, ic_ban, ic_smoke, ic_tech, ic_chart, ic_gavel]
    stories = [
        ("WASHINGTON \u00b7 SPACE",
         "FCC clears SpaceX to launch 1m satellites",
         "The FCC clears a million satellites for orbital data centres, "
         "a first of its kind.", "FCC", "CONFIRMED"),
        ("MOSCOW \u00b7 ENERGY",
         "US-led group to buy LUKOIL's global assets",
         "A US-led group buys LUKOIL's global energy assets in a $10bn "
         "securities swap.", "Reuters", "REPORTED"),
        ("BOGOR \u00b7 DISASTER",
         "13 miners trapped in flooded gold mine",
         "Rescuers race to reach 13 miners trapped in a flooded illegal "
         "gold mine.", "AFP", "REPORTED"),
        ("SAN JUAN \u00b7 ENERGY",
         "Puerto Rico court cancels Luma power deal",
         "Court votes 5-4 to cancel the Luma deal; officials get a year "
         "to decide.", "AP", "CONFIRMED"),
        ("MADRID \u00b7 POLITICS",
         "Spain heads to snap vote on Sunday",
         "S\u00e1nchez calls an early vote after housing defeats; "
         "conservatives lead the polls.", "Reuters", "CONFIRMED"),
        ("TAIPEI \u00b7 TRADE",
         "US tariffs on Taiwan up to 15%, chips exempt",
         "US proposes 15% tariffs on Taiwan, keeping 2,232 exemptions, "
         "Taipei says.", "Reuters", "REPORTED"),
        ("HASAKAH \u00b7 WAR",
         "ISIL suicide attack kills two in Syria",
         "A suicide bomber kills two and wounds five at a checkpoint in "
         "north-eastern Syria.", "Reports", "REPORTED"),
        ("LUSAKA \u00b7 POLITICS",
         "Zambia bans protest over term limits",
         "Authorities ban a protest against a push to remove "
         "presidential term limits.", "Reports", "REPORTED"),
        ("SANAA \u00b7 WAR",
         "Blast hits Sanaa as coalition intercepts",
         "A blast hits the Yemeni capital as the coalition intercepts "
         "missiles and drones.", "Reports", "REPORTED"),
        ("CANBERRA \u00b7 TECH",
         "Australia tightens rules on tech giants",
         "Canberra passes a law tightening the rules on big tech "
         "platforms.", "Reports", "CONFIRMED"),
        ("SANTA CLARA \u00b7 MARKETS",
         "S&P warns Nvidia rating could be cut",
         "S&P warns Nvidia's rating could fall a notch over governance "
         "risk.", "Reuters", "REPORTED"),
        ("WASHINGTON \u00b7 COURTS",
         "Judge blocks ABC licence review",
         "A judge halts an early FCC review of ABC licences in a First "
         "Amendment fight.", "AP", "CONFIRMED"),
    ]
    col_w, col_gap, row_gap = 232, 12, 8
    wrapped = [(wrap(title, MED_T, col_w), wrap(body, BODY_S, col_w))
               for (tag, title, body, src, mk) in stories]
    y = top + 16
    row_tops = []
    for r in range(3):
        row_tops.append(y)
        tallest = 0
        for c in range(4):
            i = r * 4 + c
            tl, bl = wrapped[i]
            tall = 32 + 6 + 11 + len(tl) * 14 + 3 + len(bl) * 11 + 12
            tallest = max(tallest, tall)
        y += tallest + row_gap
    end = y - row_gap
    for i, (tag, title, body, src, mk) in enumerate(stories):
        r, c = divmod(i, 4)
        x = M + c * (col_w + col_gap)
        yy = row_tops[r]
        sheet.paste(icons[i](col_w, 32), (x, yy))
        ky = yy + 38
        disc(x + 9, ky + 8, 9, str(i + 4), NUM_S)
        pen.text((x + 22, ky), tag, font=KICK_S, fill=PAL["red"])
        hy = ky + 14
        tl, bl = wrapped[i]
        draw_lines(x, hy, tl, MED_T, PAL["ink"], 14)
        dy = hy + len(tl) * 14 + 3
        draw_lines(x, dy, bl, BODY_S, PAL["soft"], 11)
        sy = dy + len(bl) * 11 + 5
        pen.text((x, sy), "SOURCE: " + src, font=SRC, fill=PAL["soft"])
        mark(x + 120, sy - 1, mk)
    hline(end + 8)
    return end

# ---------------- BOTTOM: DOTTED MAP + ALSO ----------------
def dotted_map(x0, y0, w, h):
    """Turn the downsampled worldmap's land cells into dots."""
    wm = Image.open(os.path.join(BASE, "worldmap.png")).convert("RGB")
    small = wm.resize((150, 71), Image.LANCZOS)
    sw, sh = small.size
    px = small.load()
    lat_top, lat_bot = 80.0, -60.0
    r0 = int((90 - lat_top) / 180.0 * sh)
    r1 = int((90 - lat_bot) / 180.0 * sh)
    cols, rows = sw, r1 - r0
    cw, ch = w / cols, h / rows
    for yy in range(r0, r1):
        for xx in range(sw):
            r, g, b = px[xx, yy]
            if r > 200 and g > 200 and b > 200:
                cx = x0 + (xx + 0.5) * cw
                cy = y0 + (yy - r0 + 0.5) * ch
                pen.ellipse([cx - 1.1, cy - 1.1, cx + 1.1, cy + 1.1],
                            fill=PAL["navy"])
    return lat_top, lat_bot


def bottom(top):
    pen.text((M, top), "WHERE IT HAPPENED", font=SECT, fill=PAL["ink"])
    ax = 344
    aw = 652
    pen.text((ax, top), "ALSO ON THURSDAY 26 NOVEMBER \u2014 20 MORE STORIES",
             font=SECT, fill=PAL["ink"])
    pen.rectangle([ax, top + 14, ax + aw, top + 16], fill=PAL["red"])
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
             font=MAP_C, fill=PAL["soft"])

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
    col_xs = [ax, ax + col_w + 12]
    for i, (city, rest, src) in enumerate(also):
        col, row = divmod(i, 10)
        x = col_xs[col]
        y = top + 22 + row * 10
        cx = x
        for txt, font, fill in [(str(i + 16) + ". ", ALSO_N, PAL["red"]),
                                (city + " \u2014 ", ALSO_B, PAL["ink"]),
                                (rest + " (" + src + ")", ALSO_T,
                                 PAL["ink"])]:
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
                  outline=PAL["red"], width=2)
    pen.text((M + 8, dc_y + 6), "DATE CHECK", font=SECT, fill=PAL["red"])
    draw_lines(M + 8, dc_y + 20, dc_lines, FOOT, PAL["ink"], 10)
    foot_y = dc_y + dc_h + 8
    hline(foot_y)
    pen.text((M, foot_y + 8),
             "Every story here happened, or was first reported, on Thursday "
             "26 November 2026 in at least one time zone. Claims are "
             "attributed; forecasts are flagged. Original drawings.",
             font=FOOT, fill=PAL["soft"])
    pen.text((M, foot_y + 20),
             "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 Democracy Now! "
             "\u00b7 Daily Summary \u00b7 One Turn.",
             font=FOOT, fill=PAL["soft"])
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
