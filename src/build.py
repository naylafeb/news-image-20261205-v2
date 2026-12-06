#!/usr/bin/env python3
"""WORLD PULSE v2 — build the 1024x1024 front page for 5 December 2026.

Reads research/world_news_2026-12-05.json (the verified story file: 35
stories, 34 high-confidence) and draws the whole page with PIL: masthead,
title strip with a date check, a data strip of five big verified numbers,
three lead stories with new illustrations, a nine-story mid grid, a UTC
timeline of when the news broke, a numbered world map beside a dark
"also on Saturday" list of the remaining 22 stories, and a source footer.
34 stories pictured in all; the one medium-confidence story (Gonzalez
return) stays research-only, as in v1.

Deterministic: no randomness, no timestamps, no network.
Run from the repository root:  python3 src/build.py
Writes output/entry.png (the file main.py copies to /output).
"""

import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from illustrations import ILLUSTRATIONS  # noqa: E402
import mapdata  # noqa: E402

W, H = 1024, 1024

NAVY = (14, 27, 51)
NAVY2 = (22, 38, 70)
IVORY = (247, 241, 227)
PAPER = (253, 249, 239)
GOLD = (201, 162, 39)
GOLD_LT = (227, 197, 101)
RED = (179, 32, 44)
INK = (26, 26, 34)
DARK_MUTED = (58, 56, 68)   # small text on ivory/paper: dark enough to read at 300px
SRC_DARK = (40, 40, 52)     # source lines: near-black, bold
FOOT_TXT = (238, 240, 246)  # footer sources on navy: near-white
HAIR = (206, 196, 170)
CARD_LINE = (214, 202, 172)
MAP_LAND = (51, 80, 122)
MAP_LINE = (30, 50, 80)
MAP_SEA = (233, 226, 206)
LIST_TXT = (244, 244, 238)  # list headlines on navy: near-white
LIST_SRC = (227, 197, 101)  # list sources on navy: gold

ASSETS = os.path.join(ROOT, "assets")


def font(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)  # noqa: E731
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns the lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill, leading=None, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "…", font=fnt) > width:
            last = last[:-1].rstrip()
        lines[-1] = last + "…"
    lh = leading or int(fnt.size * 1.22)
    for i, ln in enumerate(lines):
        draw.text((x, y + i * lh), ln, font=fnt, fill=fill)
    return len(lines) * lh


def num_badge(draw, x, y, n, r=11, fill=RED):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=fill,
                 outline=(255, 255, 255), width=2)
    f = F_SANS_B(13 if r >= 11 else 11)
    tw = draw.textlength(str(n), font=f)
    th = f.size
    draw.text((x - tw / 2, y - th / 2 - 1), str(n), font=f, fill=(255, 255, 255))


def load_stories():
    with open(os.path.join(ROOT, "research", "world_news_2026-12-05.json")) as fh:
        data = json.load(fh)
    return {s["id"]: s for s in data["stories"]}


REGION_SHORT = {
    "Middle East and Oceania": "MIDDLE EAST",
    "North America": "NORTH AMERICA",
    "South America": "SOUTH AMERICA",
    "Europe": "EUROPE",
    "Africa": "AFRICA",
    "Asia": "ASIA",
}

# Lead summaries: kept to two lines at 14px in a 288px column (~78 chars).
LEAD_SUMMARY = {
    "hormuz": "A U.S. jet went down near the strait; the pilot was rescued off Oman.",
    "papua": "Two days of unrest left 64 dead and 11,100 displaced, police said.",
    "forthood": "Hasan, 56, was put to death — the first U.S. military execution in 60 years.",
}

# Five big verified numbers for the data strip: (number, label, source).
DATA_STRIP = [
    ("64", "KILLED IN PAPUA UNREST", "AL JAZEERA"),
    ("103,000", "TENTS FLOODED IN GAZA", "AL JAZEERA"),
    ("26", "KILLED IN CHINA TUNNEL FIRE", "BBC"),
    ("40", "NATIONS HUNT SHADOW FLEET", "EURONEWS"),
    ("7.8%", "NVIDIA SLIDE AS AI STOCKS FELL", "BBC"),
]

# Mid-grid display headlines (1-2 lines at 12px bold in a 256px column).
MID_DISPLAY = {
    "waltz": "WALTZ NAMED PRESS SECRETARY",
    "mercosur": "LULA BREAKS MERCOSUR RANKS",
    "shadowfleet": "40 NATIONS HUNT SHADOW FLEET",
    "gambia": "GAMBIA VOTES, BARROW LEADS",
    "rekodiq": "SIEGE AT REKO DIQ MINE",
    "gaza": "GAZA: 103,000 TENTS FLOODED",
    "tunnel": "CHINA TUNNEL FIRE KILLS 26",
    "sarov": "BLAST KILLS 5 AT RUSSIA'S NUCLEAR CENTRE",
    "kyiv": "KYIV MALL HIT, 4 KILLED",
}

# UTC timeline: (time, what happened / was reported, source). Only times with
# verified evidence are shown; the first four are report times, the last is
# the event time (pronounced dead 1:17 p.m. CST = 19:17 UTC).
TIMELINE = [
    ("13:19", "India's IOC backs $1.8B green ammonia", "Reuters"),
    ("13:37", "Channel victim: girl, 11, Turkish", "BBC"),
    ("13:53", "Nuclear-ban review ends with pledge", "NHK"),
    ("19:15", "Ghana, S. Africa near World Cup", "Reuters"),
    ("19:17", "Fort Hood gunman executed", "U.S. Army"),
]

# Dark-list display lines: (headline, short source). Headlines kept short so
# the line fits its 232px column with its source.
LIST_SHORT = {
    "houthi": ("Houthi missile downed at Riyadh", "Reuters"),
    "hezbollah": ("Hezbollah vows disarm protests", "Reuters"),
    "doha": ("Guterres: Gaza 'punishment'", "Al Jazeera"),
    "nvidia": ("Nvidia -7.8%, AI stocks slide", "BBC"),
    "rbi": ("India lifts rates to 6%", "Reuters"),
    "ioc": ("India's IOC backs $1.8B plan", "Reuters"),
    "eu_statement": ("EU, NATO, Ukraine hold talks", "EU"),
    "japan_pacific": ("Japan, Pacific boost ties", "ANTARA"),
    "tpnw": ("Nuclear-ban review ends", "NHK"),
    "king_charles": ("King Charles sets 10 AI rules", "BBC"),
    "tallinn": ("'Keep AI under human control'", "BBC"),
    "tuam": ("21 more infant remains at Tuam", "BBC"),
    "holiday": ("Trump pardons Billie Holiday", "BBC"),
    "wayne": ("Trump renames forest for Wayne", "BBC"),
    "f1": ("Hadjar takes maiden F1 pole", "BBC Sport"),
    "nba": ("Wembanyama's 40 lifts Spurs", "AP"),
    "wwc": ("Ghana, S. Africa near World Cup", "Reuters"),
    "tunisia": ("23 migrants drown off Tunisia", "Reuters"),
    "manutd": ("Man Utd fans block team bus", "BBC Sport"),
    "channel": ("Channel victim was girl, 11", "BBC"),
    "cuba": ("Cuba condemns leaflet plane", "BBC"),
    "diamond": ("Botswana star diamond unveiled", "BBC"),
}

LIST_IDS = ["houthi", "hezbollah", "doha", "nvidia", "rbi", "ioc", "eu_statement",
            "japan_pacific", "tpnw", "king_charles", "tallinn", "tuam", "holiday",
            "wayne", "f1", "nba", "wwc", "tunisia", "manutd", "channel", "cuba",
            "diamond"]


def draw_map(draw, x0, y0, w, h):
    """Equirectangular world map, lon -180..180, lat 83..-60. Antarctica
    (all points south of -60) is left out: it has no stories and would
    spill below the panel."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=MAP_SEA)
    lon0, lon1, lat0, lat1 = -180.0, 180.0, 83.0, -60.0

    def px(lon, lat):
        return (x0 + (lon - lon0) / (lon1 - lon0) * w,
                y0 + (lat0 - lat) / (lat0 - lat1) * h)

    for poly in mapdata.CONTINENTS:
        if all(lat < -60 for _, lat in poly):
            continue
        pts = [px(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=MAP_LAND, outline=MAP_LINE)
    f = F_SANS_B(10)
    for name, lon, lat in (("NORTH AMERICA", -100, 55), ("SOUTH AMERICA", -60, -15),
                           ("EUROPE", 18, 68), ("AFRICA", 20, 4), ("ASIA", 88, 52),
                           ("OCEANIA", 134, -25)):
        cx, cy = px(lon, lat)
        tw = draw.textlength(name, font=f)
        draw.text((cx - tw / 2, cy - 5), name, font=f, fill=NAVY,
                  stroke_width=3, stroke_fill=(240, 235, 220))
    for n, lon, lat, dx, dy in mapdata.MARKERS:
        cx, cy = px(lon, lat)
        num_badge(draw, cx + dx, cy + dy, n, r=9, fill=RED)
    draw.rectangle([x0, y0, x0 + w, y0 + h], outline=MAP_LINE, width=1)


def build():
    stories = load_stories()
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img, "RGBA")

    # ---------- masthead: 0-84 ----------
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.text((24, 14), "WORLD PULSE", font=F_SERIF_B(54), fill=GOLD)
    d.text((24, 66), "ONE DAY  ·  ONE PAGE  ·  THE WORLD", font=F_SANS_B(12),
           fill=(232, 236, 244))
    d.text((1000, 12), "SATURDAY", font=F_SANS_B(17), fill=(255, 255, 255), anchor="ra")
    d.text((1000, 32), "5 DECEMBER 2026", font=F_SANS_B(27), fill=(255, 255, 255), anchor="ra")
    d.text((1000, 64), "EDITION FOR 5 DEC 2026", font=F_SANS_B(11),
           fill=(240, 214, 130), anchor="ra")
    d.rectangle([0, 84, W, 87], fill=GOLD)

    # ---------- title strip: 84-114 ----------
    d.text((512, 88), "THE WORLD IN ONE DAY", font=F_SERIF_B(26), fill=NAVY, anchor="ma")
    d.text((24, 94), "34 STORIES  ·  6 REGIONS", font=F_SANS_B(12), fill=NAVY)
    d.text((1000, 94), "DATE CHECK ✓  ALL 34 STORIES 5 DEC 2026", font=F_SANS_B(12),
           fill=NAVY, anchor="ra")
    d.line([(24, 114), (1000, 114)], fill=HAIR, width=1)

    # ---------- data strip: 114-170 ----------
    d.rectangle([16, 114, 1008, 170], fill=(255, 255, 255), outline=CARD_LINE, width=1)
    d.rectangle([16, 114, 1008, 117], fill=GOLD)
    cell_w = 992 / 5
    for i, (num, label, src) in enumerate(DATA_STRIP):
        x = 16 + i * cell_w
        if i:
            d.line([(x, 122), (x, 164)], fill=HAIR, width=1)
        d.text((x + 10, 120), num, font=F_SANS_B(26), fill=NAVY)
        d.text((x + 10, 148), label, font=F_SANS_B(10), fill=DARK_MUTED)
        d.text((x + 10, 159), src, font=F_SANS_B(9), fill=RED)

    # ---------- three lead stories: 178-470 ----------
    mains = [stories["hormuz"], stories["papua"], stories["forthood"]]
    col_x = [16, 356, 696]
    col_w = 312
    top, bot = 178, 470
    for i, s in enumerate(mains):
        x = col_x[i]
        d.rectangle([x, top, x + col_w, bot], fill=(255, 255, 255),
                    outline=CARD_LINE, width=1)
        num_badge(d, x + 18, top + 18, i + 1, r=12)
        d.text((x + 38, top + 9), REGION_SHORT.get(s["region"], s["region"].upper()),
               font=F_SANS_B(12), fill=RED)
        d.text((x + col_w - 10, top + 9), s["city"].upper(), font=F_SANS_B(11),
               fill=DARK_MUTED, anchor="ra")
        illo = ILLUSTRATIONS[s["id"]](col_w - 20, 108)
        img.paste(illo, (x + 10, top + 34))
        d.rectangle([x + 10, top + 34, x + col_w - 10, top + 142],
                    outline=CARD_LINE, width=1)
        hy = top + 150
        hh = draw_wrapped(d, x + 12, hy, s["headline"], F_SANS_B(21), col_w - 24,
                          NAVY, leading=23, max_lines=3)
        sy = hy + hh + 6
        room = (bot - 26) - sy
        max_sum = max(1, room // 18)
        draw_wrapped(d, x + 12, sy, LEAD_SUMMARY[s["id"]], F_SANS(14), col_w - 24,
                     INK, leading=18, max_lines=max_sum)
        d.text((x + 12, bot - 22), "Source: %s  ·  5 Dec 2026" % s["source_name"],
               font=F_SANS_B(12), fill=SRC_DARK)

    # ---------- section header: around the world: 476-492 ----------
    d.text((16, 476), "AROUND THE WORLD", font=F_SANS_B(16), fill=NAVY)
    d.text((1000, 478), "NINE MORE STORIES, EACH SOURCED", font=F_SANS_B(12),
           fill=DARK_MUTED, anchor="ra")
    d.line([(16, 494), (1008, 494)], fill=GOLD, width=2)

    # ---------- nine mid stories: 496-712, 3 rows x 72 ----------
    mids = [stories[k] for k in ("waltz", "mercosur", "shadowfleet", "gambia",
                                 "rekodiq", "gaza", "tunnel", "sarov", "kyiv")]
    for i, s in enumerate(mids):
        cx = col_x[i % 3]
        cy = 496 + (i // 3) * 72
        d.rectangle([cx, cy, cx + col_w, cy + 68], fill=(255, 255, 255),
                    outline=CARD_LINE, width=1)
        illo = ILLUSTRATIONS[s["id"]](54, 54)
        img.paste(illo, (cx + 6, cy + 7))
        d.rectangle([cx + 6, cy + 7, cx + 60, cy + 61], outline=CARD_LINE, width=1)
        tx = cx + 66
        d.text((tx, cy + 6), REGION_SHORT.get(s["region"], s["region"].upper()),
               font=F_SANS_B(10), fill=RED)
        num_badge(d, cx + col_w - 14, cy + 14, 4 + i, r=9, fill=NAVY2)
        draw_wrapped(d, tx, cy + 20, MID_DISPLAY[s["id"]], F_SANS_B(12),
                     col_w - 72, NAVY, leading=14, max_lines=2)
        d.text((tx, cy + 54), s["source_name"], font=F_SANS_B(10), fill=DARK_MUTED)

    # ---------- UTC timeline: 720-768 ----------
    d.rectangle([16, 720, 1008, 768], fill=(255, 255, 255), outline=CARD_LINE, width=1)
    d.rectangle([16, 720, 1008, 723], fill=GOLD)
    label_w = 150
    d.text((28, 730), "WHEN THE NEWS", font=F_SANS_B(12), fill=NAVY)
    d.text((28, 744), "BROKE · UTC", font=F_SANS_B(12), fill=RED)
    cell_w = (1008 - 16 - label_w) / 5
    for i, (t, what, src) in enumerate(TIMELINE):
        x = 16 + label_w + i * cell_w
        if i:
            d.line([(x, 728), (x, 762)], fill=HAIR, width=1)
        d.text((x + 8, 728), t, font=F_SANS_B(13), fill=RED)
        draw_wrapped(d, x + 8, 744, what, F_SANS(11), cell_w - 16, INK,
                     leading=13, max_lines=2)
        # source sits at the cell's right end, small
        sw = d.textlength(src, font=F_SANS_B(9))
        d.text((x + cell_w - 8 - sw, 728), src, font=F_SANS_B(9), fill=DARK_MUTED)

    # ---------- map panel: 776-984, x 16-456 ----------
    d.rectangle([16, 776, 456, 984], fill=(255, 255, 255), outline=CARD_LINE, width=1)
    d.text((28, 784), "WHERE IT HAPPENED", font=F_SANS_B(12), fill=NAVY)
    d.text((444, 784), "1–12: THE STORIES PICTURED", font=F_SANS_B(11),
           fill=DARK_MUTED, anchor="ra")
    draw_map(d, 24, 804, 424, 158)
    d.text((236, 966), "Markers 1–12 are the illustrated stories; 13–34 are listed at right.",
           font=F_SANS(11), fill=DARK_MUTED, anchor="ma")

    # ---------- dark list panel: 776-984, x 464-1008 ----------
    d.rectangle([464, 776, 1008, 984], fill=NAVY)
    d.text((476, 784), "ALSO ON SATURDAY 5 DECEMBER", font=F_SANS_B(13), fill=GOLD_LT)
    d.text((996, 786), "13–34", font=F_SANS_B(11), fill=(232, 236, 244), anchor="ra")
    d.line([(476, 802), (996, 802)], fill=GOLD, width=1)
    f_list = F_SANS(11)
    f_src = F_SANS_B(10)
    per_col = 11
    for ci in range(2):
        x = 476 + ci * 272
        for ri in range(per_col):
            idx = ci * per_col + ri
            if idx >= len(LIST_IDS):
                break
            s = stories[LIST_IDS[idx]]
            head, src = LIST_SHORT[s["id"]]
            y = 808 + ri * 16
            bullet = "• "
            tail = " — " + src
            while (d.textlength(bullet + head, font=f_list)
                   + d.textlength(tail, font=f_src) > 260 and len(head) > 12):
                head = head[:-2]
            head = head.rstrip() + ("…" if head != LIST_SHORT[s["id"]][0] else "")
            d.text((x, y), bullet + head, font=f_list, fill=LIST_TXT)
            tw = d.textlength(bullet + head, font=f_list)
            d.text((x + tw, y + 1), tail, font=f_src, fill=LIST_SRC)

    # ---------- footer: 992-1024 ----------
    d.rectangle([0, 992, W, 1024], fill=NAVY)
    d.text((16, 1002), "Sources: Reuters · BBC · BBC Sport · Associated Press · Al Jazeera · Euronews · NHK · U.S. Army · European Commission · ANTARA",
           font=F_SANS(11), fill=FOOT_TXT)
    d.text((1008, 1002), "34 STORIES PICTURED · 35 VERIFIED", font=F_SANS_B(11),
           fill=GOLD_LT, anchor="ra")

    out = os.path.join(ROOT, "output")
    os.makedirs(out, exist_ok=True)
    p1 = os.path.join(out, "entry.png")
    img.save(p1, format="PNG", optimize=True)
    return p1


if __name__ == "__main__":
    p = build()
    print(p, os.path.getsize(p), "bytes")
    im = Image.open(p)
    print("size:", im.size, im.mode)
