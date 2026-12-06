#!/usr/bin/env python3
"""Draw THE WORLD — Sunday 6 December 2026 (news-image-20261206 revival, round 2).

Fresh build: 13 drawn scenes + 16 briefs + timeline + date-check panel.
Local-only renderer (Pillow). The grader never runs this file; main.py only
copies the pre-rendered entry.png. Run: python3 draw_image.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 229)
INK = (25, 25, 25)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GOLD = (176, 141, 44)
GREY = (90, 86, 76)
LIGHT = (232, 226, 210)
WHITE = (255, 255, 255)
NIGHT = (16, 24, 48)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf"


def F(kind, size):
    return ImageFont.truetype(SERIF % kind, size)


F_TITLE = F("Bold", 46)
F_DATE = F("Bold", 20)
F_SUB = F("Bold", 12)
F_KICK = F("Bold", 12)
F_LEAD_H = F("Bold", 29)
F_LEAD_E = F("Regular", 14)
F_LEAD_W = F("Italic", 13)
F_H = F("Bold", 15)
F_E = F("Regular", 11)
F_TAG = F("Bold", 9)
F_BRIEF_H = F("Bold", 13)
F_BRIEF = F("Regular", 12)
F_FOOT = F("Regular", 10)
F_FOOT_B = F("Bold", 10)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_lines(d, x, y, lines, font, fill=INK, leading=None):
    lh = leading or int(font.size * 1.18)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def tag(d, x, y, s, color=RED):
    d.text((x, y), s, font=F_TAG, fill=color)
    return F_TAG.getlength(s)


# ---------------------------------------------------------------- scenes data
# headline <= ~44 chars (2 lines at 15px bold in 320px); explainer <= ~115 chars
SCENES = [
    dict(key="f1", region="ABU DHABI", headline="HADJAR ON POLE FOR THE FINALE",
         explainer="Red Bull's Isack Hadjar took his first pole, 1:23.956, ahead of Antonelli, the new world champion. The 58-lap finale starts at 17:00 local.",
         tag="CONFIRMED \u00b7 FORMULA1.COM / FIA",
         why="The season ends tonight under the Yas Marina lights."),
    dict(key="forthood", region="USA", headline="FIRST US MILITARY EXECUTION IN 65 YEARS",
         explainer="Nidal Hasan, who killed 13 at Fort Hood in 2009, was executed by a 14-soldier firing squad; pronounced dead at 1:17 p.m. CT.",
         tag="CONFIRMED \u00b7 AP / WSJ / CNN",
         why="The first military execution since 1961, at the base he attacked."),
    dict(key="rekodiq", region="PAKISTAN", headline="8 HOSTAGES DEAD AT PAKISTAN MINE",
         explainer="Gunmen stormed Barrick's Reko Diq copper-gold camp; 8 hostages executed, all 7 gunmen killed, 1 soldier dead, 14 hurt.",
         tag="CONFIRMED \u00b7 AP / REUTERS",
         why="Three nations' citizens among the dead."),
    dict(key="gaza", region="GAZA", headline="ISRAEL SAYS HAMAS MILITARY CHIEF KILLED",
         explainer="Israel announced the killing of Hamas's military chief in Gaza, the most senior Hamas figure named killed in months.",
         tag="REPORTED \u00b7 ISRAEL",
         why="A decapitation strike in a war that will not stop."),
    dict(key="gambia", region="GAMBIA", headline="GAMBIA VOTES \u2014 BARROW LEADS",
         explainer="Barrow seeks a third term in a single-round vote; with 19% counted he leads on 49%. Final results are due today.",
         tag="REPORTED \u00b7 PARTIAL COUNT",
         why="A marble-vote count decides a third term."),
    dict(key="saudi", region="SAUDI / YEMEN", headline="SAUDI COALITION HITS BACK AT HOUTHIS",
         explainer="The coalition says it launched a decisive response as Houthis threatened Riyadh sites, including the Aramco headquarters.",
         tag="REPORTED \u00b7 ARAB NEWS",
         why="Gulf escalation runs beside the Hormuz crisis."),
    dict(key="hormuz", region="GULF", headline="FIVE TANKERS ABLAZE IN HORMUZ",
         explainer="Iran says five tankers caught fire in the strait. The claim is unverified; Washington has rejected similar claims before.",
         tag="CLAIM \u00b7 IRAN",
         why="If true, the world's oil chokepoint is on fire."),
    dict(key="mi6", region="UK / UKRAINE", headline="SPY CHIEF: 600,000+ RUSSIANS KILLED",
         explainer="The head of MI6 put Russian dead in Ukraine above 600,000 since February 2022 \u2014 the starkest Western estimate yet.",
         tag="REPORTED \u00b7 UK CLAIM",
         why="A public toll figure after nearly five years of war."),
    dict(key="china", region="CHINA / SPACE", headline="CHINA TESTED SATELLITE MISSILE SHOT",
         explainer="Reuters: China used a satellite in orbit to try to intercept a ground-fired missile in late October \u2014 a first of its kind.",
         tag="REPORTED \u00b7 REUTERS EXCLUSIVE",
         why="A new rung in the US\u2013China space race."),
    dict(key="crypto", region="TECH", headline="AI LABS WARN INTERNET CRYPTO MAY FAIL",
         explainer="OpenAI and Anthropic say unreleased models found weaknesses in the maths behind internet security; both alerted the US government.",
         tag="REPORTED \u00b7 THE VERGE",
         why="The labs that build the models doubt the locks."),
    dict(key="mangione", region="USA", headline="MANGIONE: \u201cNOT A HERO\u201d",
         explainer="In a letter to the judge, Luigi Mangione apologised to the Thompson family; his lawyers ask for a 25-year maximum.",
         tag="CONFIRMED \u00b7 BBC / SCMP",
         why="The healthcare-anger case reaches sentencing."),
    dict(key="gaia", region="SPACE / ESA", headline="GAIA MAPS 2 BILLION STARS",
         explainer="ESA released half of Gaia's 11-year sky survey \u2014 a map of about 2 billion stars and a trove of discoveries.",
         tag="CONFIRMED \u00b7 ESA",
         why="The most detailed map of our galaxy ever made."),
    dict(key="brentford", region="SPORT", headline="THIAGO 88\u2032 STUNS CITY \u2014 1\u20131",
         explainer="Haaland opened the scoring; Igor Thiago struck in the 88th minute to earn Brentford a draw with the champions.",
         tag="CONFIRMED \u00b7 RESULT",
         why="The title race stays open."),
]

BRIEFS = [
    ("USA", "Democrats seek Iran-war curb in shutdown talks"),
    ("DOHA", "UN chief: Hormuz can reopen if US respects Iran nuclear rights"),
    ("GULF", "US probes friendly fire in F-16 loss near Iran"),
    ("LEBANON", "Hezbollah vows open-ended protests, day 5"),
    ("INDIA", "Modi opens 61st police chiefs' conference in Tirupati"),
    ("ISRAEL", "Eisenkot faces Sunday deadline to form government"),
    ("UKRAINE", "12 dead in Russian strikes; Kaniv dam targeted"),
    ("FRANCE", "Paris halves tourist visas for Russians"),
    ("INDONESIA", "Papua death toll rises to 62"),
    ("SENEGAL", "President visits families after Bargny tragedy"),
    ("CHANNEL", "Three migrants dead in two days"),
    ("AUSTRALIA", "Shark kills surfer; under-16 social ban hits 1.5m accounts"),
    ("ECUADOR", "Floods kill 1, leave 3 missing as El Ni\u00f1o grows"),
    ("INDIA", "Delimitation, women's quota bill clears Parliament"),
    ("SPACE", "NASA's Europa Clipper buzzes Earth en route to Jupiter"),
    ("USA", "Trump pardons jazz icon Billie Holiday posthumously"),
]

# ---------------------------------------------------------------- art helpers
def sky_ground(d, box, sky, ground, horizon=0.55):
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + int(h * horizon)], fill=sky)
    d.rectangle([x, y + int(h * horizon), x + w, y + h], fill=ground)


def sun(d, cx, cy, r, color=(245, 200, 60)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def building(d, x, y, w, h, color):
    d.rectangle([x, y, x + w, y + h], fill=color)
    for i in range(2):
        for j in range(3):
            d.rectangle([x + 3 + i * (w // 2), y + 4 + j * (h // 3),
                         x + 3 + i * (w // 2) + 4, y + 4 + j * (h // 3) + 4],
                        fill=(250, 240, 180))


def flag_us(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 34, 52))
    for i in range(6):
        d.rectangle([x, y + i * (h // 6), x + w, y + (i + 1) * (h // 6)],
                    fill=(255, 255, 255) if i % 2 else (178, 34, 52))
    d.rectangle([x, y, x + int(w * 0.4), y + int(h * 0.55)], fill=(31, 58, 120))


def race_car(d, cx, cy, s, body=(200, 30, 40)):
    # simple open-wheel car, side view, facing right
    d.polygon([(cx - 3.2 * s, cy + 0.4 * s), (cx - 2.2 * s, cy - 0.5 * s),
               (cx + 0.6 * s, cy - 0.7 * s), (cx + 2.6 * s, cy - 0.2 * s),
               (cx + 3.2 * s, cy + 0.4 * s)], fill=body)
    d.polygon([(cx - 3.4 * s, cy - 0.6 * s), (cx - 3.4 * s, cy + 0.2 * s),
               (cx - 2.6 * s, cy + 0.2 * s), (cx - 2.6 * s, cy - 0.6 * s)], fill=(30, 30, 30))
    d.polygon([(cx + 2.8 * s, cy - 0.5 * s), (cx + 2.8 * s, cy + 0.2 * s),
               (cx + 3.4 * s, cy + 0.2 * s), (cx + 3.4 * s, cy - 0.5 * s)], fill=(30, 30, 30))
    for wx in (-2.0 * s, 1.9 * s):
        d.ellipse([cx + wx - 0.55 * s, cy - 0.1 * s, cx + wx + 0.55 * s, cy + 1.0 * s],
                  fill=(20, 20, 20))
        d.ellipse([cx + wx - 0.25 * s, cy + 0.2 * s, cx + wx + 0.25 * s, cy + 0.7 * s],
                  fill=(120, 120, 120))
    d.ellipse([(cx - 0.4 * s, cy - 1.1 * s), (cx + 0.5 * s, cy - 0.4 * s)], fill=(200, 220, 240))


def checkered(d, x, y, cell, cols=8, rows=2):
    for r in range(rows):
        for c in range(cols):
            if (r + c) % 2 == 0:
                d.rectangle([x + c * cell, y + r * cell, x + (c + 1) * cell,
                             y + (r + 1) * cell], fill=(20, 20, 20))
            else:
                d.rectangle([x + c * cell, y + r * cell, x + (c + 1) * cell,
                             y + (r + 1) * cell], fill=(255, 255, 255))


# ---------------------------------------------------------------- scene art
def art_f1(d, box):
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy in [(8, 8), (30, 20), (55, 6), (80, 16), (100, 10), (140, 12), (200, 8)]:
        d.ellipse([x + sx % w, y + sy, x + sx % w + 2, y + sy + 2], fill=(255, 255, 255))
    # floodlight pylons with light cones
    for px in (18, w - 24):
        d.polygon([(x + px, y + 10), (x + px - 26, y + int(h * 0.62)),
                   (x + px + 30, y + int(h * 0.62))], fill=(40, 48, 84))
        d.rectangle([x + px, y + 6, x + px + 3, y + int(h * 0.62)], fill=(90, 90, 100))
        d.ellipse([x + px - 6, y + 2, x + px + 9, y + 12], fill=(255, 244, 180))
    # grandstand strip
    d.rectangle([x, y + int(h * 0.42), x + w, y + int(h * 0.58)], fill=(52, 56, 72))
    for gx in range(0, w, 14):
        d.rectangle([x + gx + 3, y + int(h * 0.46), x + gx + 9, y + int(h * 0.54)],
                    fill=(150, 160, 190))
    # track band
    ty = y + int(h * 0.62)
    d.rectangle([x, ty, x + w, y + h], fill=(44, 44, 52))
    d.line([x, ty, x + w, ty], fill=(255, 255, 255), width=2)
    d.line([x, y + h - 6, x + w, y + h - 6], fill=(200, 30, 40), width=3)
    race_car(d, x + int(w * 0.34), y + int(h * 0.76), 15)
    race_car(d, x + int(w * 0.70), y + int(h * 0.82), 13, body=(31, 78, 180))
    checkered(d, x + w - 40, y + 8, 5)
    d.text((x + 8, y + h - 20), "58 LAPS \u00b7 YAS MARINA", font=F_TAG, fill=(255, 255, 255))


def art_forthood(d, box):
    x, y, w, h = box
    sky_ground(d, box, (168, 196, 222), (122, 142, 96))
    sun(d, x + int(w * 0.8), y + 12, 9)
    flag_us(d, x + 8, y + 6, 34, 20)
    d.rectangle([x + 8, y + 6, x + 10, y + int(h * 0.6)], fill=(60, 50, 40))
    # firing-squad formation: 14 figures in a line
    base = y + int(h * 0.62)
    for i in range(7):
        fx = x + 52 + i * 11
        d.rectangle([fx, base - 16, fx + 6, base], fill=(52, 68, 52))
        d.ellipse([fx + 1, base - 22, fx + 5, base - 16], fill=(220, 190, 150))
        d.rectangle([fx + 6, base - 12, fx + 12, base - 10], fill=(40, 40, 40))
    for i in range(7):
        fx = x + 52 + i * 11
        d.rectangle([fx, base - 16 + 26, fx + 6, base + 26], fill=(52, 68, 52))
        d.ellipse([fx + 1, base - 22 + 26, fx + 5, base - 16 + 26], fill=(220, 190, 150))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(90, 100, 70))


def art_rekodiq(d, box):
    x, y, w, h = box
    sky_ground(d, box, (232, 196, 130), (150, 105, 60))
    sun(d, x + int(w * 0.82), y + 10, 10)
    # open-pit terraces
    for i, (tx, ty, tw) in enumerate([(0, 26, 70), (20, 34, 80), (45, 42, 90)]):
        d.rectangle([x + tx, y + ty, x + tx + tw, y + ty + 8], fill=(120, 82, 45))
    d.polygon([(x + 8, y + h - 8), (x + 30, y + 30), (x + 55, y + h - 8)], fill=(110, 74, 40))
    # haul truck
    d.rectangle([x + w - 52, y + h - 26, x + w - 14, y + h - 12], fill=(240, 200, 60))
    d.rectangle([x + w - 30, y + h - 34, x + w - 16, y + h - 26], fill=(240, 200, 60))
    for wx in (w - 48, w - 20):
        d.ellipse([x + wx, y + h - 12, x + wx + 10, y + h - 2], fill=(30, 30, 30))
    # tents
    for tx in (60, 82):
        d.polygon([(x + tx, y + h - 22), (x + tx + 9, y + h - 32), (x + tx + 18, y + h - 22)],
                  fill=(240, 235, 210))


def art_gaza(d, box):
    x, y, w, h = box
    sky_ground(d, box, (214, 178, 140), (96, 84, 70))
    for bx, bw, bh in [(4, 18, 34), (26, 14, 26), (44, 20, 40), (68, 16, 28), (88, 18, 36)]:
        building(d, x + bx, y + h - 8 - bh, bw, bh, (120, 100, 82))
    # smoke plume
    for i, r in enumerate([7, 10, 13, 16]):
        d.ellipse([x + 52 - r, y + 4 + i * 7, x + 52 + r, y + 4 + i * 7 + 2 * r],
                  fill=(70, 66, 60))
    d.ellipse([x + 46, y + 2, x + 58, y + 14], fill=(220, 120, 40))
    d.ellipse([x + 49, y + 5, x + 55, y + 11], fill=(255, 200, 60))


def art_gambia(d, box):
    x, y, w, h = box
    sky_ground(d, box, (140, 190, 210), (190, 160, 110))
    sun(d, x + int(w * 0.8), y + 10, 9)
    # ballot drum + marbles
    d.rectangle([x + 34, y + h - 34, x + 66, y + h - 6], fill=(60, 90, 130))
    d.ellipse([x + 32, y + h - 38, x + 68, y + h - 28], fill=(90, 120, 160))
    d.ellipse([x + 44, y + h - 40, x + 56, y + h - 30], fill=(200, 60, 60))
    # voter hand dropping a marble
    d.rectangle([x + 78, y + 12, x + 84, y + 30], fill=(150, 105, 70))
    d.ellipse([x + 76, y + 8, x + 86, y + 16], fill=(150, 105, 70))
    d.ellipse([x + 46, y + 18, x + 54, y + 26], fill=(60, 140, 90))
    # second drum
    d.rectangle([x + 84, y + h - 30, x + 108, y + h - 6], fill=(130, 70, 60))
    d.ellipse([x + 82, y + h - 34, x + 110, y + h - 26], fill=(160, 95, 80))


def art_saudi(d, box):
    x, y, w, h = box
    sky_ground(d, box, (200, 215, 230), (150, 140, 120))
    sun(d, x + int(w * 0.82), y + 10, 9)
    # Riyadh towers
    building(d, x + 8, y + h - 40, 16, 32, (110, 120, 130))
    d.polygon([(x + 30, y + h - 8), (x + 38, y + h - 52), (x + 46, y + h - 8)], fill=(90, 105, 120))
    building(d, x + 52, y + h - 34, 18, 26, (120, 128, 136))
    building(d, x + 76, y + h - 28, 14, 20, (105, 115, 125))
    # jet
    jx, jy = x + 60, y + 12
    d.polygon([(jx, jy), (jx + 34, jy + 5), (jx, jy + 10)], fill=(70, 80, 90))
    d.polygon([(jx + 10, jy - 5), (jx + 16, jy + 5), (jx + 10, jy + 6)], fill=(70, 80, 90))
    d.line([jx, jy + 5, jx - 22, jy + 5], fill=(200, 200, 200), width=2)


def art_hormuz(d, box):
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + h], fill=(30, 70, 110))
    d.rectangle([x, y, x + w, y + 14], fill=(240, 190, 120))
    sun(d, x + int(w * 0.78), y + 8, 8, color=(255, 220, 120))
    # five tankers with flames
    for i in range(5):
        tx = x + 4 + i * 22
        ty = y + 30 + (i % 2) * 8
        d.rectangle([tx, ty, tx + 18, ty + 8], fill=(40, 40, 44))
        d.rectangle([tx + 12, ty - 7, tx + 16, ty], fill=(60, 60, 66))
        d.ellipse([tx + 4, ty - 14, tx + 14, ty - 4], fill=(255, 140, 30))
        d.ellipse([tx + 7, ty - 11, tx + 11, ty - 5], fill=(255, 220, 80))
    for wy in (h - 12, h - 6):
        d.arc([x - 10, y + wy, x + w + 10, y + wy + 10], 0, 180, fill=(200, 220, 240), width=1)


def art_mi6(d, box):
    x, y, w, h = box
    sky_ground(d, box, (170, 185, 205), (110, 120, 110))
    # Big Ben + London skyline
    d.rectangle([x + 14, y + 8, x + 26, y + h - 8], fill=(90, 80, 60))
    d.polygon([(x + 14, y + 8), (x + 20, y - 2), (x + 26, y + 8)], fill=(70, 62, 48))
    d.ellipse([x + 15, y + 12, x + 25, y + 22], fill=(250, 245, 220))
    building(d, x + 32, y + h - 34, 18, 26, (120, 118, 110))
    building(d, x + 54, y + h - 28, 16, 20, (105, 105, 100))
    building(d, x + 74, y + h - 38, 20, 30, (125, 122, 115))
    # poppies row
    for px in range(6):
        cx = x + 40 + px * 10
        d.ellipse([cx, y + h - 14, cx + 6, y + h - 8], fill=(180, 30, 40))
        d.ellipse([cx + 2, y + h - 12, cx + 4, y + h - 10], fill=(30, 30, 30))


def art_china(d, box):
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 40))
    for sx, sy in [(10, 10), (40, 6), (80, 14), (100, 8), (60, 20)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # Earth dome rising from the bottom edge, clipped inside the box
    d.chord([x - 30, y + h - 18, x + w + 30, y + h + 18], 180, 360, fill=(40, 90, 160))
    d.arc([x - 30, y + h - 18, x + w + 30, y + h + 18], 180, 360, fill=(120, 200, 240), width=2)
    # satellite
    sx, sy = x + 62, y + 16
    d.rectangle([sx, sy, sx + 18, sy + 10], fill=(180, 180, 190))
    d.rectangle([sx - 12, sy + 2, sx, sy + 8], fill=(60, 90, 200))
    d.rectangle([sx + 18, sy + 2, sx + 30, sy + 8], fill=(60, 90, 200))
    # missile arc from ground to satellite
    d.arc([x + 10, y - 6, x + 90, y + 56], 300, 60, fill=(255, 120, 60), width=2)
    d.polygon([(x + 22, y + h - 16), (x + 26, y + h - 30), (x + 30, y + h - 16)], fill=(220, 220, 220))
    d.ellipse([x + 22, y + h - 16, x + 30, y + h - 10], fill=(255, 150, 50))


def art_crypto(d, box):
    x, y, w, h = box
    sky_ground(d, box, (36, 48, 74), (60, 58, 66))
    # laptop
    d.rectangle([x + 28, y + 12, x + 84, y + h - 26], fill=(20, 22, 30))
    d.rectangle([x + 32, y + 16, x + 80, y + h - 30], fill=(80, 200, 120))
    for i, c in enumerate([(255, 255, 255), (255, 220, 80), (120, 200, 255)]):
        d.text((x + 36, y + 18 + i * 8), "01" if i < 2 else "10", font=F_TAG, fill=c)
    d.rectangle([x + 20, y + h - 26, x + 92, y + h - 20], fill=(40, 42, 52))
    # broken padlock
    d.ellipse([x + 88, y + 26, x + 104, y + 42], fill=(240, 200, 60))
    d.arc([x + 90, y + 16, x + 102, y + 30], 180, 340, fill=(240, 200, 60), width=3)
    d.line([x + 104, y + 26, x + 112, y + 18], fill=(240, 200, 60), width=3)
    # warning triangle
    d.polygon([(x + 8, y + h - 22), (x + 18, y + h - 38), (x + 28, y + h - 22)], fill=(255, 200, 40))
    d.text((x + 15, y + h - 34), "!", font=F("Bold", 12), fill=(20, 20, 20))


def art_mangione(d, box):
    x, y, w, h = box
    sky_ground(d, box, (190, 200, 215), (140, 135, 125))
    # courthouse
    d.rectangle([x + 24, y + 12, x + 92, y + h - 10], fill=(210, 205, 190))
    d.polygon([(x + 18, y + 14), (x + 58, y - 2), (x + 98, y + 14)], fill=(180, 172, 155))
    for cx in (30, 48, 66, 84):
        d.rectangle([x + cx, y + 20, x + cx + 6, y + h - 10], fill=(160, 152, 135))
    d.rectangle([x + 52, y + 34, x + 64, y + h - 10], fill=(90, 80, 70))
    # letter
    d.rectangle([x + 6, y + h - 30, x + 24, y + h - 8], fill=(255, 255, 255))
    d.line([x + 9, y + h - 25, x + 21, y + h - 25], fill=INK, width=1)
    d.line([x + 9, y + h - 21, x + 21, y + h - 21], fill=INK, width=1)
    d.line([x + 9, y + h - 17, x + 17, y + h - 17], fill=INK, width=1)


def art_gaia(d, box):
    x, y, w, h = box
    d.rectangle([x, y, x + w, y + h], fill=(10, 12, 36))
    # milky way band
    d.polygon([(x, y + 34), (x + w, y + 12), (x + w, y + 30), (x, y + 52)], fill=(70, 80, 160))
    for i in range(60):
        px = x + (i * 37) % w
        py = y + (i * 53) % h
        r = 1 if i % 5 else 2
        d.ellipse([px, py, px + r, py + r], fill=(255, 255, 255))
    # telescope satellite
    d.rectangle([x + 44, y + 16, x + 72, y + 26], fill=(200, 200, 210))
    d.rectangle([x + 30, y + 19, x + 44, y + 23], fill=(60, 90, 200))
    d.rectangle([x + 72, y + 19, x + 86, y + 23], fill=(60, 90, 200))
    d.ellipse([x + 52, y + 8, x + 64, y + 18], fill=(240, 200, 60))


def art_brentford(d, box):
    x, y, w, h = box
    sky_ground(d, box, (150, 200, 150), (40, 130, 60))
    # pitch lines
    d.rectangle([x + 4, y + int(h * 0.62), x + w - 4, y + h - 4], outline=(255, 255, 255), width=1)
    d.ellipse([x + int(w * 0.42), y + int(h * 0.72), x + int(w * 0.58), y + int(h * 0.92)],
              outline=(255, 255, 255), width=1)
    # goal + ball in net
    d.rectangle([x + w - 30, y + 10, x + w - 4, y + 34], outline=(255, 255, 255), width=2)
    for gx in range(w - 30, w - 4, 5):
        d.line([gx, y + 10, gx, y + 34], fill=(255, 255, 255), width=1)
    d.ellipse([x + w - 20, y + 20, x + w - 10, y + 30], fill=(255, 255, 255))
    d.polygon([(x + w - 15, y + 20), (x + w - 13, y + 24), (x + w - 17, y + 24)], fill=(20, 20, 20))
    # players: red scorer, blue keeper
    d.rectangle([x + 18, y + 30, x + 24, y + 48], fill=(200, 30, 40))
    d.ellipse([x + 19, y + 24, x + 23, y + 30], fill=(220, 190, 150))
    d.rectangle([x + w - 40, y + 36, x + w - 34, y + 52], fill=(31, 78, 180))
    d.ellipse([x + w - 39, y + 30, x + w - 35, y + 36], fill=(220, 190, 150))
    d.text((x + 6, y + 4), "88\u2032  1\u20131", font=F("Bold", 13), fill=(255, 255, 255))


ART = {s["key"]: globals()["art_" + s["key"]] for s in SCENES}

# ---------------------------------------------------------------- layout
def draw_masthead(d):
    d.rectangle([0, 0, W, 74], fill=PAPER)
    d.text((16, 6), "THE WORLD", font=F_TITLE, fill=INK)
    date_s = "SUNDAY, 6 DECEMBER 2026"
    d.text((W - 16 - F_DATE.getlength(date_s), 12), date_s, font=F_DATE, fill=RED)
    sub = "13 DRAWN SCENES  \u00b7  29 STORIES  \u00b7  EVERY STORY SOURCED  \u00b7  SUNDAY EDITION"
    d.text((16, 56), sub, font=F_SUB, fill=GREY)
    d.line([16, 72, W - 16, 72], fill=INK, width=2)


def draw_lead(d):
    s = SCENES[0]
    art_f1(d, (8, 82, 452, 196))
    d.rectangle([8, 82, 460, 278], outline=INK, width=2)
    x, w = 476, 540
    d.text((x, 84), "SPORT \u00b7 ABU DHABI \u00b7 TONIGHT 20:00 WIB", font=F_KICK, fill=RED)
    y = text_lines(d, x, 104, wrap(s["headline"], F_LEAD_H, w), F_LEAD_H, leading=33)
    y = text_lines(d, x, y + 6, wrap(s["explainer"], F_LEAD_E, w), F_LEAD_E, leading=18)
    d.text((x, 232), s["tag"], font=F_TAG, fill=RED)
    text_lines(d, x, 250, wrap(s["why"], F_LEAD_W, w), F_LEAD_W, leading=16)
    d.text((476, 282), "POLE 1:23.956  \u00b7  ANTONELLI P2  \u00b7  RUSSELL P3  \u00b7  VERSTAPPEN P4",
           font=F_TAG, fill=BLUE)


def draw_cell(d, s, cx, cy, cw, ch):
    x0, y0 = cx + 6, cy + 4
    iw = cw - 12
    # headline, one line (shrink if needed)
    hf = F_H
    if hf.getlength(s["headline"]) > iw:
        hf = F("Bold", 14)
    assert hf.getlength(s["headline"]) <= iw, s["headline"]
    d.text((x0, y0), s["headline"], font=hf, fill=INK)
    # art left, region + why right
    ay = y0 + 24
    ART[s["key"]](d, (x0, ay, 165, 56))
    d.rectangle([x0, ay, x0 + 165, ay + 56], outline=INK, width=1)
    sx = x0 + 175
    sw = iw - 175
    d.text((sx, ay), s["region"], font=F("Bold", 10), fill=RED)
    why_lines = wrap(s["why"], F("Italic", 11), sw)
    assert len(why_lines) <= 3, s["why"]
    text_lines(d, sx, ay + 14, why_lines, F("Italic", 11), fill=GREY, leading=13)
    # explainer + tag, full width below art
    ey = ay + 62
    el = wrap(s["explainer"], F_E, iw)
    assert len(el) <= 2, s["explainer"]
    text_lines(d, x0, ey, el, F_E, leading=12)
    d.text((x0, ey + 26), s["tag"], font=F_TAG, fill=RED)


def draw_grid(d):
    rest = SCENES[1:]
    assert len(rest) == 12
    rows_h = [130, 129, 130, 129]
    cols_w = [341, 341, 342]
    y = 292
    for r in range(4):
        x = 0
        for c in range(3):
            s = rest[r * 3 + c]
            draw_cell(d, s, x, y, cols_w[c], rows_h[r])
            d.line([x + cols_w[c], 292, x + cols_w[c], 810], fill=(200, 194, 178), width=1)
            x += cols_w[c]
        y += rows_h[r]
        if r < 3:
            d.line([0, y, W, y], fill=(200, 194, 178), width=1)


def draw_briefs(d):
    d.rectangle([0, 810, W, 926], fill=LIGHT)
    d.line([0, 810, W, 810], fill=INK, width=2)
    d.text((16, 816), "ALSO TODAY \u2014 16 MORE STORIES", font=F_BRIEF_H, fill=INK)
    for i, (region, head) in enumerate(BRIEFS):
        col = i // 8
        row = i % 8
        bx = 16 + col * 508
        by = 836 + row * 11
        d.text((bx, by), region + " \u2014 ", font=F("Bold", 12), fill=RED)
        rx = bx + F("Bold", 12).getlength(region + " \u2014 ")
        d.text((rx, by), head, font=F_BRIEF, fill=INK)


def draw_footer(d):
    d.line([0, 926, W, 926], fill=INK, width=2)
    d.text((16, 932), "THE DAY IN WIB \u2014 02:17  Fort Hood execution confirmed in Asia  \u00b7  "
           "03:00 GMT  Gambia count: Barrow 49%  \u00b7  20:00 WIB  F1 finale lights out, Yas Marina",
           font=F_FOOT_B, fill=INK)
    d.text((16, 950), "DATE CHECK \u2014 NOT 6 DECEMBER:", font=F_FOOT_B, fill=RED)
    d.text((16, 964), "Fujian tunnel fire, 26 dead (4 Dec)  \u00b7  Hadjar's maiden pole (5 Dec \u2014 the race is tonight)  "
           "\u00b7  F-16 downed (5 Dec; the probe is today)", font=F_FOOT, fill=INK)
    d.text((16, 978), "Trump names Waltz press secretary (4 Dec)  \u00b7  Bolton jailed 6 months (4 Dec)  "
           "\u00b7  Gukesh\u2013Sindarov draw (3 Dec)  \u00b7  EA shuts BioWare (21 Oct)  \u00b7  Trump\u2013Xi\u2013Putin summit (19 Nov)",
           font=F_FOOT, fill=INK)
    d.text((16, 998), "Sources: AP, Reuters, WSJ, CNN, BBC, Formula1.com, FIA, ESA, Arab News, The Verge, SCMP.",
           font=F_FOOT, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead(d)
    draw_grid(d)
    draw_briefs(d)
    draw_footer(d)
    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
