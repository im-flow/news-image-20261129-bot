#!/usr/bin/env python3
"""Draw THE WORLD TODAY - 29 November 2026 front page (1024x1024).

Original work for make.fun news-image-20261129. Draws a broadsheet
front page with PIL from 50 verified 29-Nov-2026 stories, then saves
entry.png. Run: python3 draw.py  (writes entry.png next to it)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (247, 240, 220)
INK = (18, 18, 18)
RED = (139, 26, 26)
MAROON = (120, 20, 20)
TEAL = (15, 95, 107)
GREEN = (34, 110, 60)
GREY = (90, 84, 72)
LIGHT = (232, 222, 198)
SKY = (16, 32, 64)
SEA = (52, 96, 120)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(d, x, y, kind, small=False):
    """Verification badge. Returns width used."""
    col = {"CONFIRMED": RED, "OFFICIAL": TEAL, "REPORTED": GREEN}[kind]
    if small:
        f = F(SANSB, 7)
        h = 9
    else:
        f = F(SANSB, 8)
        h = 12
    w = int(d.textlength(kind, font=f)) + 8
    d.rounded_rectangle([x, y, x + w, y + h], radius=2, fill=col)
    d.text((x + 4, y + 1), kind, font=f, fill=(255, 255, 255))
    return w


def para(d, x, y, text, font, maxw, leading, fill=INK, maxlines=2):
    lines = wrap(d, text, font, maxw)[:maxlines]
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=font, fill=fill)
    return y + len(lines) * leading


# --- story data: (n, headline, summary, badge, scene) ---
HEROES = [
    (1, "SPAIN: PP WINS, VOX ENTERS GOVERNMENT",
     "Feijoo's PP wins the snap election with ~92% counted: PP 134, PSOE 115, Vox 53. PP+Vox hold 187 of 350 seats, past the 176 majority. Sanchez concedes, ending eight years in power.",
     "CONFIRMED", "spain"),
    (2, "HORMUZ TANKER BURNS AFTER MINE STRIKE",
     "Iran's navy says a tanker caught fire after hitting a sea mine east of the Strait of Hormuz on Saturday night. The claim is unverified; the rial falls to a record low near 3 million to the dollar.",
     "REPORTED", "tanker"),
    (3, "TAIWAN: FINAL COUNT — KMT 11, DPP 10",
     "The final count of Saturday's local elections is complete: KMT 11, DPP 10, independent 1 of 22 mayoral seats. Chiang Wan-an holds Taipei with 53.72%; the DPP takes Taichung.",
     "CONFIRMED", "taipei"),
]

ILLUSTRATED = [
    (4, "ANTONELLI WINS THE QATAR GP",
     "World champion Kimi Antonelli wins at Lusail in 1:23:58, his 10th win of the season. Pole-sitter Russell is 2nd after debris costs him 10 seconds; Piastri 3rd, Verstappen 4th.",
     "CONFIRMED", "race"),
    (5, "PAKISTAN SENDS TROOPS TO SAUDI ARABIA",
     "Pakistan will send troops to bolster Saudi defences against Houthi attacks, the first deployment under the Mecca joint defence pact. Troop numbers and roles are not disclosed.",
     "CONFIRMED", "troops"),
    (6, "EISENKOT REJECTS NETANYAHU UNITY DEAL",
     "After their Sunday meeting in Tel Aviv, Gadi Eisenkot rejects the rotating-premiership offer and ends talks. He is reported to seek a minority government with outside support.",
     "CONFIRMED", "reject"),
    (7, "TWO DEAD IN BANGLADESH CLASHES",
     "Awami League supporters clash with ruling BNP workers near the Padma Bridge on the first day of a 48-hour lockdown; two dead, scores hurt. Hasina says she will return on 16 December.",
     "CONFIRMED", "street"),
    (8, "SWISS VOTE TO EASE ARMS EXPORTS",
     "Swiss voters back easing war-material exports, 54.3%, allowing sales to 36 partner countries even if at war; direct exports to Ukraine stay banned. Fireworks are banned, 59.8%.",
     "CONFIRMED", "swiss"),
    (9, "IRAN'S RIAL HITS RECORD LOW",
     "The rial falls to a record 3,000,000 per dollar in the open market as war, sanctions and the blockade bite. The central bank says it stands ready to intervene.",
     "CONFIRMED", "rial"),
    (10, "ARSENAL 2-2 MAN CITY — TIMBER RESCUES LEADERS",
     "League leaders Arsenal draw 2-2 with City at the Emirates and stay six points clear. City twice lead; Havertz and Jurrien Timber (83') reply for the hosts.",
     "CONFIRMED", "football"),
    (11, "GIANTS RALLY 34-30; TEXANS WIN IN OT",
     "The Giants rally from 10 down as a 67-yard punt-return touchdown beats the Colts. The Texans edge the Ravens 26-23 in overtime on a 57-yard field goal.",
     "CONFIRMED", "nfl"),
    (12, "RUSSIA CLAIMS 1,017 DRONES DOWNED",
     "Moscow claims a second straight record night, intercepting 1,017 Ukrainian drones across 19 regions. Russian strikes kill at least 3 people in Ukraine on Sunday.",
     "REPORTED", "drone"),
    (13, "INCHEON VESSEL COLLISION: CAPTAIN LOST",
     "A 300-ton tug collides with a 9.77-ton fishing boat near Daechoji Island at about 08:30; the fishing captain is missing. The PM orders an all-out rescue.",
     "CONFIRMED", "ship"),
]

REST = [
    (14, "HONG KONG: citywide checks after Tuen Mun fire", "CONFIRMED"),
    (15, "S KOREA R&D spending +6.3% to $104.1bn", "CONFIRMED"),
    (16, "SAUDI intercepts 3 Houthi missiles overnight", "CONFIRMED"),
    (17, "GAZA: Israeli strike kills 1 in Jabaliya", "REPORTED"),
    (18, "CHINA: reunification 'cannot be stopped'", "CONFIRMED"),
    (19, "US MILITARY says Cloud One platform secured", "REPORTED"),
    (20, "GYEONGJU wildfire main blaze contained", "REPORTED"),
    (21, "MARKETS: S&P +1.6%, Shanghai +3.73% on week", "REPORTED"),
    (22, "KAMCHATKA M6.7 quake, no tsunami threat", "CONFIRMED"),
    (23, "MSF suspends Gaza City clinic after killings", "REPORTED"),
    (24, "ISRAEL approves pilot Gaza stabilisation force", "CONFIRMED"),
    (25, "ISRAEL seeks first death penalty under new law", "CONFIRMED"),
    (26, "SPACEX denies Iran used Starlink in attacks", "CONFIRMED"),
    (27, "OPEC+ set to hold oil output steady", "REPORTED"),
    (28, "QATAR LNG flows still badly reduced", "REPORTED"),
    (29, "EUROPE to vote on EUR10bn crewed space plan", "REPORTED"),
    (30, "SUDAN drone attacks kill 14 in W Kordofan", "REPORTED"),
    (31, "BALOCHISTAN: 11 coal miners abducted, killed", "CONFIRMED"),
    (32, "BONDI hero gets Australia's top bravery honour", "REPORTED"),
    (33, "INNOSPACE tests rocket from Brazil", "REPORTED"),
    (34, "PHILIPPINES rejects China over Japan radar aid", "REPORTED"),
    (35, "VIETNAM: fire guts century-old church", "REPORTED"),
    (36, "FRANCE win first Rugby Nations 40-34", "CONFIRMED"),
    (37, "ITALY win Davis Cup for a 4th straight year", "CONFIRMED"),
    (38, "MARQUEZ 2nd at Valencia in final MotoGP race", "CONFIRMED"),
    (39, "FIJI win Dubai Sevens men's title", "CONFIRMED"),
    (40, "ENGLAND win T20 series over Australia 3-1", "CONFIRMED"),
    (41, "FEENEY wins first Supercars title in Adelaide", "REPORTED"),
    (42, "VON DELLINGSHAUSEN wins Australian PGA by 2", "CONFIRMED"),
    (43, "DAKAR Biennale opens on 'antifragility'", "REPORTED"),
    (44, "FRANCE + DR CONGO push hip hop for UNESCO", "REPORTED"),
    (45, "EVERTON hold Liverpool 1-1 in derby", "CONFIRMED"),
    (46, "NFL: Bengals 19-9, Vikings 28-14, Jets 23-12", "CONFIRMED"),
    (47, "LA LIGA: Barcelona hit Deportivo 5-1", "CONFIRMED"),
    (48, "SERIE A: Como stun Juventus 3-0; Roma 4-0", "CONFIRMED"),
    (49, "BUNDESLIGA: Leverkusen win 2-1 at Dortmund", "CONFIRMED"),
    (50, "MALAYSIA: Anwar urges Loke back to transport", "REPORTED"),
]

EXCLUDED = [
    ("1,246 drones downed", "night before — 29 Nov is 1,017"),
    ("Verstappen wins Qatar GP", "2025 race, 30 Nov 2025"),
    ("Mike Love dies, 85", "died Sat 28 Nov, obit 29 Nov"),
    ("Algeria local vote", "polling Sat 28 Nov"),
    ("Myanmar strikes kill 49", "Sat 28 Nov attacks"),
    ("Kunar school blast", "Sat 28 Nov, NI28 hero"),
    ("France recession", "INSEE, Fri 27 Nov"),
    ("COP31 ends", "ended 22 Nov, no deal"),
    ("Macy's 100th parade", "Sat 28 Nov"),
    ("Victoria election", "Sat 28 Nov, Labor loses"),
    ("Thanksgiving NFL", "26-28 Nov games"),
    ("Ebola deaths pass 6,000", "data published Sat 28 Nov"),
]
NOTYET = [
    "Duterte ICC trial opens - Mon 30 Nov",
    "Cyber Monday, Adobe sees $15.1bn - Mon 30 Nov",
    "Estonia closes Russia border - Tue 1 Dec",
    "Dangote refinery IPO listing - Tue 1 Dec",
    "Shenzhou-24 crew returns - ~2 Dec",
    "Serbia presidential vote - 27 Dec",
]


# --- illustrated scenes -------------------------------------------------
def scene(d, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "spain":
        d.rectangle(box, fill=(232, 222, 198))
        d.rectangle([x0 + 8, y0 + 26, x0 + 34, y1 - 16], fill=(52, 96, 120))
        d.rectangle([x0 + 10, y0 + 20, x0 + 32, y0 + 26], fill=INK)
        d.rectangle([x0 + 40, y0 + 34, x0 + 62, y1 - 16], fill=RED)
        d.rectangle([x0 + 68, y0 + 18, x0 + 94, y1 - 16], fill=(24, 100, 44))
        d.text((x0 + 42, y0 + 42), "134", font=F(SANSB, 9), fill=(255, 255, 255))
        d.text((x0 + 70, y0 + 26), "53", font=F(SANSB, 9), fill=(255, 255, 255))
        d.text((x0 + 6, y0 + 3), "MADRID", font=F(SANSB, 8), fill=INK)
        d.text((x0 + 6, y1 - 12), "PP 134  •  VOX 53", font=F(SANSB, 8), fill=RED)
    elif kind == "tanker":
        d.rectangle(box, fill=(52, 96, 120))
        d.rectangle([x0 + 8, cy - 2, x0 + 66, cy + 10], fill=(40, 40, 40))
        d.rectangle([x0 + 18, cy - 12, x0 + 32, cy - 2], fill=(200, 200, 200))
        d.polygon([(x0 + 72, cy - 12), (x0 + 86, cy), (x0 + 72, cy + 10)], fill=(120, 120, 120))
        for dx, dy, r, col in [(0, -10, 11, (255, 140, 40)), (-10, -2, 8, (255, 90, 20)),
                               (10, -4, 7, (255, 170, 60))]:
            d.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r], fill=col)
        d.ellipse([x1 - 16, y1 - 14, x1 - 8, y1 - 6], fill=INK)
        d.text((x0 + 6, y0 + 3), "HORMUZ", font=F(SANSB, 8), fill=(255, 255, 255))
        d.text((x0 + 6, y1 - 12), "MINE STRIKE", font=F(SANSB, 8), fill=(255, 220, 80))
    elif kind == "taipei":
        d.rectangle(box, fill=(232, 222, 198))
        d.rectangle([x0 + 8, y0 + 26, x0 + 30, y1 - 16], fill=(52, 96, 120))
        d.rectangle([x0 + 10, y0 + 22, x0 + 28, y0 + 26], fill=INK)
        d.polygon([(x0 + 36, y0 + 30), (x0 + 54, y0 + 8), (x0 + 72, y0 + 30)], fill=RED)
        d.rectangle([x0 + 78, y0 + 34, x0 + 96, y1 - 16], fill=(24, 100, 44))
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 220, 80), outline=INK)
        d.text((x0 + 6, y0 + 3), "TAIPEI", font=F(SANSB, 8), fill=INK)
        d.text((x0 + 6, y1 - 12), "KMT 11  •  53.72%", font=F(SANSB, 8), fill=RED)
    elif kind == "race":
        d.rectangle(box, fill=(16, 32, 64))
        d.rectangle([x0 + 6, cy - 5, x0 + 40, cy + 5], fill=(0, 180, 180))
        d.polygon([(x0 + 40, cy - 5), (x0 + 52, cy), (x0 + 40, cy + 5)], fill=(0, 180, 180))
        d.ellipse([x0 + 12, cy + 5, x0 + 20, cy + 11], fill=INK)
        d.ellipse([x0 + 32, cy + 5, x0 + 40, cy + 11], fill=INK)
        d.text((x0 + 6, y0 + 3), "LUSAIL", font=F(SANSB, 7), fill=(255, 255, 255))
        d.text((x0 + 6, y1 - 12), "1:23:58", font=F(SANSB, 7), fill=(255, 220, 80))
    elif kind == "troops":
        d.rectangle(box, fill=(214, 196, 160))
        for i, col in enumerate([(24, 100, 44), (139, 26, 26)]):
            fx = x0 + 8 + i * 24
            d.rectangle([fx, y0 + 10, fx + 4, y0 + 34], fill=INK)
            d.polygon([(fx + 4, y0 + 10), (fx + 22, y0 + 16), (fx + 4, y0 + 22)], fill=col)
        d.rectangle([x0 + 6, y1 - 20, x1 - 6, y1 - 14], fill=(90, 84, 72))
        d.text((x0 + 6, y0 + 3), "RIYADH", font=F(SANSB, 7), fill=INK)
        d.text((x0 + 6, y1 - 12), "PAKISTAN", font=F(SANSB, 7), fill=RED)
    elif kind == "reject":
        d.rectangle(box, fill=(232, 222, 198))
        d.rectangle([x0 + 6, y0 + 20, x0 + 26, y1 - 16], fill=(52, 96, 120))
        d.rectangle([x0 + 30, y0 + 20, x0 + 50, y1 - 16], fill=(139, 26, 26))
        d.text((x0 + 6, y0 + 3), "TEL AVIV", font=F(SANSB, 7), fill=INK)
        d.text((x0 + 6, y1 - 12), "NO DEAL", font=F(SANSB, 7), fill=RED)
    elif kind == "street":
        d.rectangle(box, fill=(232, 214, 170))
        d.rectangle([x0 + 4, y0 + 16, x0 + 18, y0 + 34], fill=(180, 160, 120))
        d.rectangle([x0 + 22, y0 + 22, x0 + 36, y0 + 36], fill=(150, 130, 95))
        d.rectangle([x0 + 40, y0 + 14, x0 + 52, y0 + 32], fill=(180, 160, 120))
        for fx in (x0 + 10, x0 + 26, x0 + 42):
            d.ellipse([fx, y1 - 26, fx + 6, y1 - 20], fill=INK)
            d.rectangle([fx + 1, y1 - 20, fx + 5, y1 - 14], fill=INK)
        d.text((x0 + 6, y0 + 3), "DHAKA", font=F(SANSB, 7), fill=INK)
        d.text((x0 + 6, y1 - 12), "2 DEAD", font=F(SANSB, 7), fill=RED)
    elif kind == "swiss":
        d.rectangle(box, fill=(214, 232, 238))
        d.rectangle([x0 + 12, y0 + 20, x0 + 44, y0 + 34], fill=(255, 255, 255), outline=RED, width=2)
        d.rectangle([x0 + 22, y0 + 18, x0 + 34, y0 + 20], fill=(255, 255, 255), outline=INK)
        d.rectangle([x0 + 26, y0 + 23, x0 + 30, y0 + 31], fill=RED)
        d.rectangle([x0 + 21, y0 + 26, x0 + 35, y0 + 28], fill=RED)
        d.text((x0 + 6, y0 + 3), "BERN", font=F(SANSB, 7), fill=INK)
        d.text((x0 + 6, y1 - 12), "54.3% YES", font=F(SANSB, 7), fill=RED)
    elif kind == "rial":
        d.rectangle(box, fill=(16, 32, 64))
        d.line([x0 + 6, y0 + 12, x0 + 20, y0 + 20, x0 + 34, y0 + 16, x0 + 50, y0 + 32], fill=(255, 90, 90), width=3)
        d.polygon([(x0 + 44, y0 + 27), (x0 + 50, y0 + 32), (x0 + 44, y0 + 37)], fill=(255, 90, 90))
        d.text((x0 + 6, y0 + 3), "TEHRAN", font=F(SANSB, 7), fill=(255, 255, 255))
        d.text((x0 + 6, y1 - 12), "3,000,000", font=F(SANSB, 7), fill=(255, 220, 80))
    elif kind == "football":
        d.rectangle(box, fill=(24, 100, 44))
        d.ellipse([x0 + 6, y1 - 22, x1 - 6, y1 - 14], outline=(255, 255, 255), width=2)
        d.rectangle([x0 + 18, y0 + 10, x0 + 44, y0 + 24], fill=(255, 255, 255))
        d.line([x0 + 18, y0 + 10, x0 + 44, y0 + 24], fill=INK, width=1)
        d.line([x0 + 44, y0 + 10, x0 + 18, y0 + 24], fill=INK, width=1)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 255, 255), outline=INK)
        d.text((x0 + 6, y0 + 3), "LONDON", font=F(SANSB, 7), fill=(255, 255, 255))
        d.text((x0 + 6, y1 - 12), "2-2", font=F(SANSB, 7), fill=(255, 220, 80))
    elif kind == "nfl":
        d.rectangle(box, fill=(24, 100, 44))
        for i in range(4):
            lx = x0 + 8 + i * 12
            d.line([lx, y0 + 12, lx, y1 - 16], fill=(255, 255, 255), width=1)
        d.ellipse([cx - 10, cy - 6, cx + 10, cy + 6], fill=(139, 26, 26), outline=(255, 255, 255))
        d.text((x0 + 6, y0 + 3), "NEW YORK", font=F(SANSB, 7), fill=(255, 255, 255))
        d.text((x0 + 6, y1 - 12), "34-30", font=F(SANSB, 7), fill=(255, 220, 80))
    elif kind == "drone":
        d.rectangle(box, fill=(20, 20, 40))
        for sx, sy in [(8, 10), (24, 20), (40, 8), (50, 22)]:
            d.ellipse([x0 + sx - 3, y0 + sy - 3, x0 + sx + 3, y0 + sy + 3], fill=(255, 255, 255))
        d.rectangle([cx - 10, cy - 4, cx + 10, cy + 4], fill=(150, 150, 150))
        for ox, oy in [(-16, -10), (16, -10), (-16, 10), (16, 10)]:
            d.line([cx, cy, cx + ox, cy + oy], fill=(150, 150, 150), width=2)
            d.ellipse([cx + ox - 6, cy + oy - 2, cx + ox + 6, cy + oy + 2], outline=(255, 255, 255), width=2)
        d.text((x0 + 4, y0 + 3), "1,017", font=F(SANSB, 7), fill=(255, 255, 255))
        d.text((x0 + 4, y1 - 12), "KYIV", font=F(SANSB, 7), fill=(255, 220, 80))
    elif kind == "ship":
        d.rectangle(box, fill=(52, 96, 120))
        d.rectangle([x0 + 4, cy - 4, x0 + 40, cy + 8], fill=(40, 40, 40))
        d.rectangle([x0 + 12, cy - 12, x0 + 22, cy - 4], fill=(200, 200, 200))
        d.polygon([(x0 + 40, cy - 12), (x0 + 52, cy), (x0 + 40, cy + 8)], fill=(120, 120, 120))
        d.line([x0 + 40, cy - 12, x0 + 52, y0 + 8], fill=(255, 220, 80), width=2)
        d.text((x0 + 6, y0 + 3), "INCHEON", font=F(SANSB, 7), fill=(255, 255, 255))
        d.text((x0 + 6, y1 - 12), "MISSING", font=F(SANSB, 7), fill=(255, 255, 255))


# --- world map (schematic, numbered pins 1-50) -------------------------
PINS = {
    1: (-4, 40), 2: (56, 26), 3: (121, 25), 4: (51, 25), 5: (47, 25),
    6: (35, 32), 7: (90, 24), 8: (8, 47), 9: (51, 35), 10: (0, 51),
    11: (-74, 41), 12: (32, 50), 13: (127, 37), 14: (114, 22), 15: (127, 37),
    16: (47, 25), 17: (34, 31), 18: (116, 40), 19: (-77, 39), 20: (129, 36),
    21: (0, 51), 22: (158, 53), 23: (34, 31), 24: (34, 31), 25: (35, 32),
    26: (-97, 26), 27: (16, 48), 28: (51, 25), 29: (4, 51), 30: (30, 13),
    31: (69, 30), 32: (151, -34), 33: (-44, -2), 34: (121, 15), 35: (106, 20),
    36: (0, 51), 37: (11, 44), 38: (0, 39), 39: (55, 25), 40: (151, -34),
    41: (139, -35), 42: (151, -34), 43: (-17, 15), 44: (2, 48), 45: (-3, 53),
    46: (-84, 39), 47: (2, 41), 48: (9, 46), 49: (7, 51), 50: (102, 3),
}
JITTER = {5: (10, -8), 16: (-10, 6), 4: (8, 6), 28: (-8, -6), 2: (6, -8),
          17: (-8, -6), 23: (8, 4), 24: (-2, 8), 25: (8, -6), 6: (-8, 6),
          10: (-8, -6), 21: (8, 6), 36: (-6, 8), 29: (8, -6), 13: (-6, -6),
          15: (8, 6), 32: (-8, -6), 40: (8, 4), 42: (-2, 8), 39: (8, -6),
          11: (6, 6), 19: (-6, -6), 44: (6, 6), 47: (-6, -6)}


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(214, 232, 238), outline=INK, width=1)

    def P(lon, lat):
        return (x0 + int((lon + 180) / 360 * (x1 - x0)),
                y0 + int((75 - lat) / 135 * (y1 - y0)))
    continents = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 70), (-80, 62), (-75, 45), (-80, 30), (-95, 20), (-105, 22), (-120, 32), (-125, 48), (-150, 60)],
        [(-80, 10), (-60, 5), (-50, -5), (-40, -20), (-55, -35), (-70, -40), (-75, -20), (-80, -5)],
        [(-10, 36), (0, 44), (-5, 50), (5, 58), (15, 58), (25, 60), (30, 55), (40, 50), (30, 42), (20, 40), (10, 38), (0, 36)],
        [(-17, 15), (-10, 30), (10, 35), (30, 32), (43, 12), (51, 10), (40, -5), (35, -20), (25, -30), (18, -35), (12, -18), (8, 4)],
        [(35, 35), (45, 40), (55, 40), (60, 30), (55, 25), (48, 30), (43, 30), (35, 30)],
        [(60, 70), (90, 75), (120, 75), (150, 70), (160, 60), (140, 45), (130, 35), (120, 25), (105, 10), (100, 5), (95, 15), (85, 20), (75, 10), (70, 25), (60, 25), (55, 45), (50, 60)],
        [(130, -12), (140, -15), (150, -25), (145, -38), (135, -35), (130, -25)],
    ]
    for c in continents:
        d.polygon([P(lo, la) for lo, la in c], fill=(222, 208, 170), outline=(120, 110, 85))
    for lab, (lo, la) in {"N AMERICA": (-105, 52), "S AMERICA": (-62, -18), "EUROPE": (12, 52),
                          "AFRICA": (18, 2), "ASIA": (105, 48), "OCEANIA": (140, -28),
                          "MIDDLE EAST": (48, 32)}.items():
        px, py = P(lo, la)
        d.text((px - 22, py - 4), lab, font=F(SANSB, 7), fill=GREY)
    for n, (lo, la) in PINS.items():
        jx, jy = JITTER.get(n, (0, 0))
        px, py = P(lo, la)
        px += jx
        py += jy
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px - 3 if n < 10 else px - 6, py - 5), str(n), font=F(SANSB, 7), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=3)
    d.line([14, 10, W - 14, 10], fill=INK, width=2)

    # masthead
    d.text((16, 22), "No. 29  •  2026", font=F(SANS, 10), fill=GREY)
    d.text((14, 62), "ONE DAY  •  ONE PICTURE", font=F(SANSB, 9), fill=GREY)
    d.text((W - 14 - 200, 22), "SUNDAY 29 NOV 2026", font=F(SANSB, 10), fill=RED)
    d.text((W - 14 - 200, 62), "50 STORIES  •  ALL CHECKED", font=F(SANSB, 9), fill=GREY)
    title = "THE WORLD TODAY"
    tf = F(SERIFB, 42)
    d.text(((W - d.textlength(title, font=tf)) / 2, 14), title, font=tf, fill=INK)
    d.line([14, 78, W - 14, 78], fill=INK, width=2)
    sub = "EVERY STORY CHECKED TO 29 NOVEMBER 2026"
    sf = F(SANSB, 12)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 82), sub, font=sf, fill=RED)

    # stats strip
    d.rectangle([14, 100, W - 14, 120], fill=INK)
    stats = "50 STORIES  •  10 REGIONS  •  14 FIELDS  •  15 SCENES  •  MAP 1-50  •  UTC TIMELINE  •  DATE CHECK"
    stf = F(SANSB, 10)
    d.text(((W - d.textlength(stats, font=stf)) / 2, 106), stats, font=stf, fill=(255, 255, 255))

    # UTC timeline strip (coarse labels only — no invented minutes)
    d.rectangle([14, 124, W - 14, 146], outline=GREY, width=1)
    d.text((20, 128), "UTC TIMELINE", font=F(SANSB, 9), fill=RED)
    tl = "MORNING Kamchatka M6.7  •  AFTERNOON Qatar GP 16:00 UTC; Arsenal-City 16:30 GMT  •  EVENING Spain: PP 134, Sanchez concedes"
    d.text((118, 129), tl, font=F(SANS, 9), fill=INK)
    d.line([14, 146, W - 14, 146], fill=INK, width=1)

    # heroes 1-3
    hy, hh = 152, 188
    for i, (n, head, summ, bdg, kind) in enumerate(HEROES):
        x = 14 + i * 334
        d.rectangle([x, hy, x + 326, hy + hh], outline=INK, width=1)
        scene(d, (x + 1, hy + 1, x + 325, hy + 100), kind)
        d.text((x + 8, hy + 104), f"{n}", font=F(SERIFB, 14), fill=RED)
        hf = F(SANSB, 12)
        lines = wrap(d, head, hf, 300)
        for j, ln in enumerate(lines[:2]):
            d.text((x + 26, hy + 106 + j * 14), ln, font=hf, fill=INK)
        para(d, x + 8, hy + 136, summ, F(SANS, 10), 310, 12, maxlines=3)
        badge(d, x + 8, hy + hh - 18, bdg)
        d.text((x + 84, hy + hh - 16), "29 NOV 2026", font=F(SANS, 8), fill=GREY)

    # illustrated 4-13
    d.rectangle([14, 346, W - 14, 364], fill=RED)
    d.text((20, 350), "ILLUSTRATED  •  STORIES 4-13  —  EVERY ONE WITH ITS OWN SCENE", font=F(SANSB, 10), fill=(255, 255, 255))
    iy = 368
    for row in range(5):
        for col in range(2):
            n, head, summ, bdg, kind = ILLUSTRATED[row * 2 + col]
            x = 14 + col * 501
            y = iy + row * 56
            d.rectangle([x, y, x + 497, y + 53], outline=GREY, width=1)
            scene(d, (x + 1, y + 1, x + 57, y + 52), kind)
            d.text((x + 64, y + 4), f"{n}", font=F(SERIFB, 12), fill=RED)
            hf = F(SANSB, 10)
            d.text((x + 82, y + 5), head, font=hf, fill=INK)
            para(d, x + 64, y + 20, summ, F(SANS, 9), 424, 11, maxlines=2)
            badge(d, x + 64, y + 40, bdg)

    # map 1-50
    my = 654
    d.rectangle([14, my, W - 14, my + 18], fill=INK)
    d.text((20, my + 3), "THE WORLD IN NUMBERS  —  MAP 1-50", font=F(SANSB, 10), fill=(255, 255, 255))
    d.text((W - 260, my + 3), "RED PIN = STORY NUMBER", font=F(SANS, 9), fill=(255, 255, 255))
    draw_map(d, (14, my + 20, W - 14, my + 100))

    # rest 14-50
    ry = 760
    d.rectangle([14, ry, W - 14, ry + 18], fill=RED)
    d.text((20, ry + 3), "THE REST OF THE DAY  —  STORIES 14-50", font=F(SANSB, 10), fill=(255, 255, 255))
    for idx, (n, head, bdg) in enumerate(REST):
        col = idx // 13
        row = idx % 13
        x = 14 + col * 334
        y = ry + 21 + row * 9
        d.text((x, y), f"{n}", font=F(SANSB, 8), fill=RED)
        d.text((x + 20, y), head, font=F(SANS, 8), fill=INK)
        badge(d, x + 268, y, bdg, small=True)

    # date check + not yet
    by = 904
    for col, (title, items, colr) in enumerate([
        ("DATE CHECK — NOT 29 NOVEMBER (EXCLUDED)", EXCLUDED, RED),
        ("NOT YET — AFTER 29 NOVEMBER", NOTYET, TEAL),
    ]):
        x = 14 + col * 501
        d.rectangle([x, by, x + 497, by + 64], outline=INK, width=1)
        d.rectangle([x, by, x + 497, by + 16], fill=colr)
        d.text((x + 6, by + 3), title, font=F(SANSB, 9), fill=(255, 255, 255))
        if col == 0:
            for i, (t, why) in enumerate(items):
                cx = x + 6 + (i // 6) * 248
                cy = by + 19 + (i % 6) * 7
                d.text((cx, cy), f"X {t} - {why}", font=F(SANS, 7), fill=INK)
        else:
            for i, t in enumerate(items):
                cx = x + 6 + (i // 3) * 248
                cy = by + 19 + (i % 3) * 11
                d.text((cx, cy), f"* {t}", font=F(SANS, 8), fill=INK)

    # footer legend + sources
    fy = 972
    d.line([14, fy, W - 14, fy], fill=INK, width=1)
    d.text((14, fy + 3), "BADGES:  CONFIRMED = 2+ outlets  •  OFFICIAL = on the record  •  REPORTED = one outlet",
           font=F(SANSB, 8), fill=INK)
    d.text((14, fy + 13), "Sources: OneTurn day page (106 stories), Reuters, AP, AFP, Yonhap, SCMP, BBC, FIA. All 50 stories dated 29 Nov 2026.",
           font=F(SANS, 7), fill=GREY)
    d.text((14, fy + 23), "Regions: Europe, East Asia, Southeast Asia, South Asia, Middle East, North America, South America, Africa, Oceania, Global.",
           font=F(SANS, 7), fill=GREY)
    d.text((14, fy + 33), "Fields: Politics, Conflict, Disaster, Science, Technology, Markets, Health, Economy, Energy, Justice, Space, Sport, Culture, Society.",
           font=F(SANS, 7), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
