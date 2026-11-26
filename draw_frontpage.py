#!/usr/bin/env python3
"""Thursday 26 November 2026, one page: 35 stories drawn with PIL.
A newspaper front page built from small section functions, each
drawing one band and handing the next y back. Header, stat strip,
region bar, three illustrated heroes, twelve medium stories in a
6x2 grid, a dotted world map with numbered pins, twenty more stories,
a date-check box, footer. Every fact was verified live on 2026-11-26
from Reuters / AP / AFP / Democracy Now! / Daily Summary / One Turn.
Headlines, decks and drawings are my own. Renders entry.png
(1024x1024, under 1 MiB). Fonts live only in fonts/, so the
grader's stock Python image needs nothing installed."""
import os
import math
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_W, PAGE_H = 1024, 1024
MARGIN = 28
INNER = PAGE_W - 2 * MARGIN

C = {
    "paper": (247, 243, 232),
    "ink": (26, 26, 26),
    "muted": (88, 84, 74),
    "red": (178, 34, 41),
    "rule": (150, 142, 125),
    "navy": (28, 41, 71),
    "navy_d": (20, 28, 48),
    "teal": (0, 128, 128),
    "gold": (198, 158, 40),
}

WHITE = (255, 255, 255)


def f(name, size):
    path = os.path.join(HERE, "fonts", name)
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


TOP = f("DejaVuSans-Bold.ttf", 11)
TITLE = f("DejaVuSerif-Bold.ttf", 44)
SUB = f("DejaVuSerif.ttf", 13)
CAPT = f("DejaVuSans-Bold.ttf", 8)
KICK = f("DejaVuSans-Bold.ttf", 10)
KICK_S = f("DejaVuSans-Bold.ttf", 8)
HERO_HEAD = f("DejaVuSerif-Bold.ttf", 16)
MED_HEAD = f("DejaVuSerif-Bold.ttf", 12)
NUM = f("DejaVuSans-Bold.ttf", 12)
NUM_S = f("DejaVuSans-Bold.ttf", 10)
DECK = f("DejaVuSans.ttf", 11)
DECK_S = f("DejaVuSans.ttf", 9)
SECT = f("DejaVuSans-Bold.ttf", 11)
BIG_N = f("DejaVuSerif-Bold.ttf", 20)
BIG_L = f("DejaVuSans.ttf", 9)
ALSO_N = f("DejaVuSans-Bold.ttf", 8)
ALSO_B = f("DejaVuSans-Bold.ttf", 8)
ALSO = f("DejaVuSans.ttf", 8)
MAP_N = f("DejaVuSans-Bold.ttf", 10)
FOOT = f("DejaVuSans.ttf", 8)
MAP_C = f("DejaVuSans.ttf", 9)
REG = f("DejaVuSans-Bold.ttf", 9)

page = Image.new("RGB", (PAGE_W, PAGE_H), C["paper"])
pen = ImageDraw.Draw(page)


def flow(text, font, maxw):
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


def block(x, y, lines, font, fill, leading):
    """Draw lines top to bottom, return the y after the last."""
    for line in lines:
        pen.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def disc(cx, cy, radius, label, font):
    """A red numbered disc with a white number."""
    pen.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                fill=C["red"])
    box = pen.textbbox((0, 0), label, font=font)
    tw = box[2] - box[0]
    th = box[3] - box[1]
    pen.text((cx - tw / 2 - box[0], cy - th / 2 - box[1]), label,
             font=font, fill=WHITE)


def rule(y, weight=1, color=None):
    pen.line([MARGIN, y, PAGE_W - MARGIN, y],
             fill=color or C["rule"], width=weight)


def header():
    pen.text((MARGIN, 12), "THE WORLD IN ONE DAY", font=TOP, fill=C["ink"])
    right = "THURSDAY'S NEWS \u00b7 ONE PAGE \u00b7 35 STORIES"
    pen.text((PAGE_W - MARGIN - pen.textlength(right, font=TOP), 12),
             right, font=TOP, fill=C["ink"])
    rule(30, weight=2, color=C["ink"])
    pen.text((MARGIN, 38), "Thursday 26 November 2026", font=TITLE,
             fill=C["ink"])
    pen.text((MARGIN, 92),
             "EU fights over \u20ac45bn Ukraine loan \u00b7 Kim widens nuclear "
             "deployment \u00b7 Ukraine hits Russian airbase",
             font=SUB, fill=C["red"])
    rule(112)


def stat_strip():
    stats = [
        ("\u20ac45B", "EU loan for Ukraine argued over in Brussels"),
        ("5", "jets damaged at Russia's Savasleyka airbase"),
        ("13", "miners trapped in a flooded Bogor gold mine"),
        ("1M", "satellites the FCC cleared SpaceX to launch"),
        ("2,000", "migrants reach the Canary Islands in a day"),
        ("5-4", "Puerto Rico court splits to cancel Luma deal"),
    ]
    xs = [MARGIN, 190, 352, 514, 676, 838]
    for (num, lab), x in zip(stats, xs):
        pen.text((x, 120), num, font=BIG_N, fill=C["red"])
        block(x, 144, flow(lab, BIG_L, 150), BIG_L, C["muted"], 11)
    rule(170)


def region_bar():
    regions = [
        ("ASIA", 8, (122, 63, 146)),
        ("MIDDLE EAST", 7, (180, 132, 26)),
        ("EUROPE", 6, (0, 74, 137)),
        ("AFRICA", 2, (122, 74, 26)),
        ("AMERICAS", 11, (0, 128, 128)),
        ("OCEANIA", 1, (46, 125, 90)),
    ]
    seg = INNER / len(regions)
    y = 176
    for i, (name, n, col) in enumerate(regions):
        x0 = MARGIN + i * seg
        pen.rectangle([x0, y, x0 + seg - 1, y + 18], fill=col)
        label = "%s %d" % (name, n)
        tw = pen.textlength(label, font=REG)
        pen.text((x0 + (seg - tw) / 2, y + 4), label, font=REG, fill=WHITE)
    return y + 18


# ---------------- HERO ART (312x90) ----------------
def art_eu(w, h):
    s = Image.new("RGB", (w, h), (0, 51, 153))
    q = ImageDraw.Draw(s)
    # circle of stars
    cx, cy, r = 70, 45, 30
    for k in range(12):
        a = math.radians(k * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        q.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 204, 0))
    q.text((130, 30), "\u20ac45bn", font=f("DejaVuSerif-Bold.ttf", 26),
           fill=WHITE)
    q.text((130, 62), "FOR UKRAINE", font=f("DejaVuSans-Bold.ttf", 11),
           fill=(255, 204, 0))
    q.rectangle([w - 118, 6, w - 6, 22], fill=C["red"])
    q.text((w - 112, 9), "BRUSSELS SUMMIT",
           font=f("DejaVuSans-Bold.ttf", 8), fill=WHITE)
    return s


def art_nuke(w, h):
    s = Image.new("RGB", (w, h), (30, 30, 30))
    q = ImageDraw.Draw(s)
    # missile rising, right
    q.polygon([(w - 70, 10), (w - 58, 26), (w - 70, 70), (w - 82, 26)],
              fill=(200, 200, 200))
    q.polygon([(w - 82, 26), (w - 94, 44), (w - 82, 38)], fill=(150, 150, 150))
    q.polygon([(w - 58, 26), (w - 46, 44), (w - 58, 38)], fill=(150, 150, 150))
    q.polygon([(w - 76, 70), (w - 64, 70), (w - 70, h - 6)], fill=(255, 120, 0))
    # radiation trefoil, left
    cx, cy = 56, 45
    q.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 204, 0))
    for ang in (90, 210, 330):
        a = math.radians(ang)
        q.pieslice([cx - 24, cy - 24, cx + 24, cy + 24],
                   start=ang - 28, end=ang + 28, fill=(255, 204, 0))
    q.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(30, 30, 30))
    q.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 204, 0))
    q.rectangle([w - 118, 6, w - 6, 22], fill=C["red"])
    q.text((w - 112, 9), "TACTICAL NUKES",
           font=f("DejaVuSans-Bold.ttf", 8), fill=WHITE)
    return s


def art_airbase(w, h):
    s = Image.new("RGB", (w, h), (40, 60, 90))
    q = ImageDraw.Draw(s)
    # runway, diagonal
    q.polygon([(0, h - 14), (w, 30), (w, 46), (0, h)], fill=(20, 20, 20))
    for k in range(6):
        q.rectangle([20 + k * 48, h - 26 - k * 7, 44 + k * 48,
                     h - 22 - k * 7], fill=WHITE)
    # jet silhouette on the runway
    jx, jy = 120, 58
    q.polygon([(jx - 34, jy), (jx + 30, jy - 6), (jx + 44, jy),
               (jx + 30, jy + 6)], fill=(180, 180, 180))
    q.polygon([(jx - 10, jy - 4), (jx + 6, jy - 18), (jx + 10, jy - 4)],
              fill=(180, 180, 180))
    q.polygon([(jx - 10, jy + 4), (jx + 6, jy + 18), (jx + 10, jy + 4)],
              fill=(180, 180, 180))
    # blast flash behind the jet
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        q.line([(jx - 40, jy), (jx - 40 + 16 * math.cos(a),
                                 jy + 16 * math.sin(a))],
               fill=(255, 120, 0), width=2)
    q.ellipse([jx - 46, jy - 6, jx - 34, jy + 6], fill=(255, 220, 0))
    q.rectangle([w - 118, 6, w - 6, 22], fill=C["red"])
    q.text((w - 112, 9), "5 JETS DAMAGED",
           font=f("DejaVuSans-Bold.ttf", 8), fill=WHITE)
    return s


def heroes():
    stories = [
        dict(art=art_eu, cap="BRUSSELS \u00b7 \u20ac45BN LOAN ROW",
             kick="BRUSSELS \u00b7 EUROPE \u00b7 Reuters, AFP",
             head="EU leaders clash over \u20ac45bn Ukraine loan",
             deck="Leaders meet to bridge divisions over a \u20ac45 billion "
                  "loan for Ukraine in 2027 and the bloc's 2028-2034 "
                  "budget."),
        dict(art=art_nuke, cap="PYONGYANG \u00b7 NUCLEAR WARNING",
             kick="PYONGYANG \u00b7 ASIA \u00b7 KCNA, Reuters",
             head="Kim orders wider tactical nuclear deployment",
             deck="Kim Jong Un says North Korea should deploy tactical "
                  "nuclear weapons across multiple domains, state media "
                  "reports."),
        dict(art=art_airbase, cap="SAVASLEYKA \u00b7 AIRBASE HIT",
             kick="NIZHNY NOVGOROD \u00b7 WAR \u00b7 Reuters, AFP",
             head="Ukraine damages five jets at Russian airbase",
             deck="Kyiv says it struck Savasleyka airbase east of Moscow, "
                  "damaging three MiG-31s and two Su-34 fighter-bombers."),
    ]
    hw, gap = 312, 16
    xs = [MARGIN, MARGIN + hw + gap, MARGIN + 2 * (hw + gap)]
    img_y, img_h = 202, 90
    wrapped = [(flow(s["head"], HERO_HEAD, hw),
                flow(s["deck"], DECK, hw)) for s in stories]
    head_lines = max(len(hl) for hl, dl in wrapped)
    deck_lines = max(len(dl) for hl, dl in wrapped)
    for i, s in enumerate(stories):
        x = xs[i]
        page.paste(s["art"](hw, img_h), (x, img_y))
        pen.rectangle([x, img_y + img_h - 16, x + hw, img_y + img_h],
                      fill=C["navy_d"])
        cw = pen.textlength(s["cap"], font=CAPT)
        pen.text((x + (hw - cw) / 2, img_y + img_h - 13), s["cap"],
                 font=CAPT, fill=WHITE)
        ky = img_y + img_h + 8
        disc(x + 11, ky + 11, 11, str(i + 1), NUM)
        pen.text((x + 26, ky + 2), s["kick"], font=KICK, fill=C["red"])
        hy = ky + 26
        hl, dl = wrapped[i]
        block(x, hy, hl, HERO_HEAD, C["ink"], 20)
        dy = hy + head_lines * 20 + 6
        block(x, dy, dl, DECK, C["muted"], 13)
    end = hy + head_lines * 20 + 6 + deck_lines * 13
    rule(end + 8)
    return end

# ---------------- MEDIUM ART (153x28 strips) ----------------
def icon_sat(w, h):
    s = Image.new("RGB", (w, h), (12, 12, 24))
    q = ImageDraw.Draw(s)
    q.rectangle([66, 10, 86, 18], fill=(200, 200, 200))
    q.rectangle([44, 12, 66, 16], fill=(0, 128, 128))
    q.rectangle([86, 12, 108, 16], fill=(0, 128, 128))
    q.ellipse([118, 10, 126, 18], fill=(255, 204, 0))
    for sx, sy in ((20, 6), (30, 20), (140, 8)):
        q.ellipse([sx, sy, sx + 2, sy + 2], fill=WHITE)
    return s


def icon_oil(w, h):
    s = Image.new("RGB", (w, h), (20, 20, 20))
    q = ImageDraw.Draw(s)
    q.polygon([(76, 4), (88, 16), (84, 24), (68, 24), (64, 16)],
              fill=(255, 220, 0))
    q.text((96, 8), "$10bn", font=f("DejaVuSans-Bold.ttf", 11), fill=WHITE)
    q.rectangle([20, 22, 60, 26], fill=(120, 120, 120))
    return s


def icon_mine(w, h):
    s = Image.new("RGB", (w, h), (60, 40, 20))
    q = ImageDraw.Draw(s)
    q.polygon([(30, 4), (122, 4), (132, 24), (20, 24)], fill=(120, 100, 60))
    q.rectangle([60, 8, 92, 24], fill=(30, 30, 30))
    q.ellipse([70, 12, 82, 20], fill=(255, 220, 0))
    return s


def icon_plug(w, h):
    s = Image.new("RGB", (w, h), (232, 224, 200))
    q = ImageDraw.Draw(s)
    q.rectangle([66, 4, 86, 16], fill=(60, 60, 60))
    q.line([(70, 16), (70, 24)], fill=(60, 60, 60), width=3)
    q.line([(82, 16), (82, 24)], fill=(60, 60, 60), width=3)
    q.text((94, 8), "5-4", font=f("DejaVuSans-Bold.ttf", 12), fill=C["red"])
    return s


def icon_vote(w, h):
    s = Image.new("RGB", (w, h), (178, 34, 41))
    q = ImageDraw.Draw(s)
    q.rectangle([52, 6, 100, 22], fill=WHITE)
    q.line([(58, 14), (66, 20), (82, 8)], fill=C["red"], width=3)
    q.text((104, 8), "SUN", font=f("DejaVuSans-Bold.ttf", 11), fill=WHITE)
    return s


def icon_tariff(w, h):
    s = Image.new("RGB", (w, h), (232, 224, 200))
    q = ImageDraw.Draw(s)
    q.text((52, 6), "15%", font=f("DejaVuSans-Bold.ttf", 14),
           fill=C["red"])
    q.line([(20, 22), (132, 22)], fill=C["red"], width=2)
    q.polygon([(128, 18), (140, 22), (128, 26)], fill=C["red"])
    return s


def icon_blast(w, h):
    s = Image.new("RGB", (w, h), (40, 40, 40))
    q = ImageDraw.Draw(s)
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        q.line([(76, 14), (76 + 12 * math.cos(a), 14 + 12 * math.sin(a))],
               fill=(255, 120, 0), width=2)
    q.ellipse([70, 8, 82, 20], fill=(255, 220, 0))
    return s


def icon_ban(w, h):
    s = Image.new("RGB", (w, h), (200, 210, 225))
    q = ImageDraw.Draw(s)
    q.ellipse([56, 4, 96, 24], fill=WHITE, outline=C["red"], width=3)
    q.line([(62, 20), (90, 8)], fill=C["red"], width=3)
    return s


def icon_smoke(w, h):
    s = Image.new("RGB", (w, h), (120, 120, 120))
    q = ImageDraw.Draw(s)
    q.ellipse([52, 6, 72, 20], fill=(220, 220, 220))
    q.ellipse([66, 10, 88, 24], fill=(200, 200, 200))
    q.ellipse([84, 6, 100, 18], fill=(220, 220, 220))
    return s


def icon_tech(w, h):
    s = Image.new("RGB", (w, h), (0, 100, 60))
    q = ImageDraw.Draw(s)
    q.rectangle([60, 6, 92, 22], fill=WHITE)
    q.rectangle([68, 12, 84, 18], fill=(0, 100, 60))
    q.text((96, 8), "LAW", font=f("DejaVuSans-Bold.ttf", 11), fill=WHITE)
    return s


def icon_chart(w, h):
    s = Image.new("RGB", (w, h), (16, 16, 28))
    q = ImageDraw.Draw(s)
    q.line([(30, 22), (60, 14), (90, 18), (122, 6)], fill=(255, 60, 60),
           width=3)
    q.polygon([(118, 4), (128, 6), (122, 12)], fill=(255, 60, 60))
    return s


def icon_gavel(w, h):
    s = Image.new("RGB", (w, h), (200, 210, 225))
    q = ImageDraw.Draw(s)
    q.rectangle([52, 8, 92, 14], fill=(120, 80, 40))
    q.rectangle([70, 14, 74, 22], fill=(120, 80, 40))
    q.rectangle([60, 22, 84, 24], fill=(120, 80, 40))
    q.text((96, 8), "1A", font=f("DejaVuSans-Bold.ttf", 11),
           fill=C["red"])
    return s


def medium_grid(top):
    icons = [icon_sat, icon_oil, icon_mine, icon_plug, icon_vote,
             icon_tariff, icon_blast, icon_ban, icon_smoke, icon_tech,
             icon_chart, icon_gavel]
    stories = [
        ("WASHINGTON \u00b7 SPACE",
         "FCC clears SpaceX to launch 1m satellites",
         "The FCC authorizes up to one million satellites for orbital "
         "data centres, a first for space computing, despite scientists' "
         "concerns."),
        ("MOSCOW \u00b7 ENERGY",
         "US-led group to buy LUKOIL's global assets",
         "An American-led consortium agrees to acquire LUKOIL "
         "International's energy portfolio in a $10 billion securities "
         "swap."),
        ("BOGOR \u00b7 DISASTER",
         "13 miners trapped in flooded gold mine",
         "Rescuers race to reach 13 miners trapped in a flooded illegal "
         "gold mine after heavy rain swells the Ciseureuh River."),
        ("SAN JUAN \u00b7 ENERGY",
         "Puerto Rico court cancels Luma power deal",
         "The Supreme Court rules 5-4 to cancel the Luma Energy "
         "contract, giving officials a year to decide next steps."),
        ("MADRID \u00b7 POLITICS",
         "Spain heads to snap vote on Sunday",
         "S\u00e1nchez calls elections eight months early after housing-law "
         "defeats; conservatives lead the polls ahead of Sunday's vote."),
        ("TAIPEI \u00b7 TRADE",
         "US tariffs on Taiwan up to 15%, chips exempt",
         "Washington proposes 15% overcapacity tariffs on Taiwan with "
         "2,232 product exemptions kept, Taipei says."),
        ("HASAKAH \u00b7 WAR",
         "ISIL suicide attack kills two in Syria",
         "A suicide bomber kills two security personnel and wounds five "
         "at a checkpoint in north-eastern Syria."),
        ("LUSAKA \u00b7 POLITICS",
         "Zambia bans protest over term limits",
         "Authorities ban a protest against a push to remove "
         "presidential term limits."),
        ("SANAA \u00b7 WAR",
         "Blast hits Sanaa as coalition intercepts",
         "A blast hits the Yemeni capital as the Saudi-led coalition "
         "intercepts missiles and drones."),
        ("CANBERRA \u00b7 TECH",
         "Australia tightens rules on tech giants",
         "Canberra passes a law tightening the rules on big tech "
         "platforms."),
        ("SANTA CLARA \u00b7 MARKETS",
         "S&P warns Nvidia rating could be cut",
         "S&P Global warns Nvidia's credit rating could fall a notch "
         "over governance risk after Huang's return."),
        ("WASHINGTON \u00b7 COURTS",
         "Judge blocks ABC licence review",
         "A federal judge halts an early FCC review of ABC broadcast "
         "licences in a First Amendment fight."),
    ]
    col_w, col_gap, row_gap = 153, 10, 12
    wrapped = [(flow(head, MED_HEAD, col_w), flow(deck, DECK_S, col_w))
               for (kick, head, deck) in stories]
    y = top + 16
    row_tops = []
    for r in range(2):
        row_tops.append(y)
        tallest = 0
        for c in range(6):
            i = r * 6 + c
            hl, dl = wrapped[i]
            tall = 28 + 4 + 11 + len(hl) * 14 + 3 + len(dl) * 11 + 2
            tallest = max(tallest, tall)
        y += tallest + row_gap
    end = y - row_gap
    for i, (kick, head, deck) in enumerate(stories):
        r, c = divmod(i, 6)
        x = MARGIN + c * (col_w + col_gap)
        yy = row_tops[r]
        page.paste(icons[i](col_w, 28), (x, yy))
        ky = yy + 32
        disc(x + 9, ky + 8, 9, str(i + 4), NUM_S)
        pen.text((x + 22, ky), kick, font=KICK_S, fill=C["red"])
        hy = ky + 14
        hl, dl = wrapped[i]
        block(x, hy, hl, MED_HEAD, C["ink"], 14)
        dy = hy + len(hl) * 14 + 3
        block(x, dy, dl, DECK_S, C["muted"], 11)
    rule(end + 8)
    return end

# ---------------- BOTTOM: DOTTED MAP + ALSO ----------------
def dotted_map(x0, y0, w, h):
    """Turn the downsampled worldmap's land cells into dots."""
    wm = Image.open(os.path.join(HERE, "worldmap.png")).convert("RGB")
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
                            fill=C["navy"])
    return lat_top, lat_bot


def bottom(top):
    pen.text((MARGIN, top), "WHERE IT HAPPENED", font=SECT, fill=C["ink"])
    ax = 344
    aw = 652
    pen.text((ax, top), "ALSO ON THURSDAY 26 NOVEMBER \u2014 20 MORE STORIES",
             font=SECT, fill=C["ink"])
    pen.rectangle([ax, top + 14, ax + aw, top + 16], fill=C["red"])
    map_x, map_y, map_w, map_h = MARGIN, top + 22, 300, 130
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
             font=MAP_C, fill=C["muted"])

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
        y = top + 22 + row * 13
        cx = x
        for txt, font, fill in [(str(i + 16) + ". ", ALSO_N, C["red"]),
                                (city + " \u2014 ", ALSO_B, C["ink"]),
                                (rest + " (" + src + ")", ALSO, C["ink"])]:
            pen.text((cx, y), txt, font=font, fill=fill)
            cx += pen.textlength(txt, font=font)
        if cx > x + col_w:
            print("OVERFLOW also", i + 16, city, "width",
                  round(cx - x), ">", col_w)
    also_end = top + 22 + 10 * 13

    # ---------------- DATE CHECK (red box) + FOOTER ----------------
    dc_y = max(map_y + map_h + 22, also_end + 8)
    dc_text = ("Left out as earlier news, NOT shown as Thursday's: "
               "Hormuz shipping attacks \u00b7 Houthis hit Riyadh tower "
               "\u00b7 Pakistan's first astronaut \u00b7 Huawei convicted "
               "\u00b7 CIA and ODNI breach \u00b7 US tariffs on 14 economies "
               "\u00b7 Netanyahu bribery case \u00b7 Cairo fuel fire, 31 "
               "killed \u00b7 Colombia hostages freed \u00b7 Chen Jining "
               "probe.")
    dc_lines = flow(dc_text, FOOT, INNER - 16)
    dc_h = 8 + 14 + len(dc_lines) * 11 + 8
    pen.rectangle([MARGIN, dc_y, PAGE_W - MARGIN, dc_y + dc_h],
                  outline=C["red"], width=2)
    pen.text((MARGIN + 8, dc_y + 8), "DATE CHECK", font=SECT, fill=C["red"])
    block(MARGIN + 8, dc_y + 24, dc_lines, FOOT, C["ink"], 11)
    foot_y = dc_y + dc_h + 10
    rule(foot_y)
    pen.text((MARGIN, foot_y + 8),
             "Every story here happened, or was first reported, on Thursday "
             "26 November 2026 in at least one time zone. Claims are "
             "attributed; forecasts are flagged. Original drawings.",
             font=FOOT, fill=C["muted"])
    pen.text((MARGIN, foot_y + 20),
             "Sources: Reuters \u00b7 AP \u00b7 AFP \u00b7 Democracy Now! "
             "\u00b7 Daily Summary \u00b7 One Turn.",
             font=FOOT, fill=C["muted"])
    print("final content bottom y:", foot_y + 32, "of", PAGE_H)
    return foot_y


header()
stat_strip()
region_bar()
heroes_end = heroes()
med_end = medium_grid(heroes_end)
bottom(med_end + 16)

out = os.path.join(HERE, "entry.png")
page.save(out, "PNG")
print("saved", out, page.size, os.path.getsize(out), "bytes")
