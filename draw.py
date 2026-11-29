#!/usr/bin/env python3
"""THE WORLD TODAY - front page for 29 November 2026 (1024x1024).

Original artwork for the make.fun news-image-20261129 bounty. It draws
a broadsheet front page from 50 verified stories of 29 Nov 2026 with
PIL and writes entry.png next to this file.

Run it with: python3 draw.py
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_W, PAGE_H = 1024, 1024

PAL = {
    "paper": (247, 240, 220),
    "ink": (18, 18, 18),
    "red": (139, 26, 26),
    "maroon": (120, 20, 20),
    "teal": (15, 95, 107),
    "green": (34, 110, 60),
    "grey": (90, 84, 72),
    "cream": (232, 222, 198),
    "navy": (16, 32, 64),
    "sea": (52, 96, 120),
    "sand": (214, 196, 160),
    "pale": (214, 232, 238),
    "land": (222, 208, 170),
    "gold": (255, 220, 80),
    "white": (255, 255, 255),
}

FONT_FILES = {
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}


def ft(style, size):
    return ImageFont.truetype(FONT_FILES[style], size)


def fit(d, text, font, width):
    """Split text into lines that fit inside width pixels."""
    out, line = [], ""
    for word in text.split():
        trial = word if not line else line + " " + word
        if d.textlength(trial, font=font) <= width:
            line = trial
        else:
            out.append(line)
            line = word
    if line:
        out.append(line)
    return out


def tag(d, x, y, label, tiny=False):
    """A verification tag (CONFIRMED / OFFICIAL / REPORTED)."""
    colour = {"CONFIRMED": PAL["red"], "OFFICIAL": PAL["teal"],
              "REPORTED": PAL["green"]}[label]
    fnt = ft("sans_b", 7 if tiny else 8)
    hgt = 9 if tiny else 12
    wid = int(d.textlength(label, font=fnt)) + 8
    d.rounded_rectangle([x, y, x + wid, y + hgt], radius=2, fill=colour)
    d.text((x + 4, y + 1), label, font=fnt, fill=PAL["white"])
    return wid


def block(d, x, y, text, font, width, leading, limit=2):
    """Draw wrapped text, at most `limit` lines. Returns the next y."""
    for i, ln in enumerate(fit(d, text, font, width)[:limit]):
        d.text((x, y + i * leading), ln, font=font, fill=PAL["ink"])
    return y + min(len(fit(d, text, font, width)), limit) * leading


# --- the 50 stories -----------------------------------------------------
# (number, headline, summary, badge, scene kind)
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


# --- scenes: one small drawing per illustrated story --------------------
def _spain(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["cream"])
    d.text((x0 + 6, y0 + 3), "MADRID", font=ft("sans_b", 8), fill=PAL["ink"])
    d.rectangle((x0 + 8, y0 + 26, x0 + 34, y1 - 16), fill=PAL["sea"])
    d.rectangle((x0 + 10, y0 + 20, x0 + 32, y0 + 26), fill=PAL["ink"])
    d.rectangle((x0 + 40, y0 + 34, x0 + 62, y1 - 16), fill=PAL["red"])
    d.rectangle((x0 + 68, y0 + 18, x0 + 94, y1 - 16), fill=PAL["green"])
    d.text((x0 + 42, y0 + 42), "134", font=ft("sans_b", 9), fill=PAL["white"])
    d.text((x0 + 70, y0 + 26), "53", font=ft("sans_b", 9), fill=PAL["white"])
    d.text((x0 + 6, y1 - 12), "PP 134  •  VOX 53", font=ft("sans_b", 8), fill=PAL["red"])


def _tanker(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["sea"])
    d.text((x0 + 6, y0 + 3), "HORMUZ", font=ft("sans_b", 8), fill=PAL["white"])
    cy = (y0 + y1) // 2
    d.rectangle((x0 + 8, cy - 2, x0 + 66, cy + 10), fill=(40, 40, 40))
    d.rectangle((x0 + 18, cy - 12, x0 + 32, cy - 2), fill=(200, 200, 200))
    d.polygon([(x0 + 72, cy - 12), (x0 + 86, cy), (x0 + 72, cy + 10)], fill=(120, 120, 120))
    cx = (x0 + x1) // 2
    for dx, dy, r, col in [(0, -10, 11, (255, 140, 40)), (-10, -2, 8, (255, 90, 20)),
                           (10, -4, 7, (255, 170, 60))]:
        d.ellipse((cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r), fill=col)
    d.ellipse((x1 - 16, y1 - 14, x1 - 8, y1 - 6), fill=PAL["ink"])
    d.text((x0 + 6, y1 - 12), "MINE STRIKE", font=ft("sans_b", 8), fill=PAL["gold"])


def _taipei(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["cream"])
    d.text((x0 + 6, y0 + 3), "TAIPEI", font=ft("sans_b", 8), fill=PAL["ink"])
    d.rectangle((x0 + 8, y0 + 26, x0 + 30, y1 - 16), fill=PAL["sea"])
    d.rectangle((x0 + 10, y0 + 22, x0 + 28, y0 + 26), fill=PAL["ink"])
    d.polygon([(x0 + 36, y0 + 30), (x0 + 54, y0 + 8), (x0 + 72, y0 + 30)], fill=PAL["red"])
    d.rectangle((x0 + 78, y0 + 34, x0 + 96, y1 - 16), fill=PAL["green"])
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=PAL["gold"], outline=PAL["ink"])
    d.text((x0 + 6, y1 - 12), "KMT 11  •  53.72%", font=ft("sans_b", 8), fill=PAL["red"])


def _race(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["navy"])
    d.text((x0 + 6, y0 + 3), "LUSAIL", font=ft("sans_b", 7), fill=PAL["white"])
    cy = (y0 + y1) // 2
    d.rectangle((x0 + 6, cy - 5, x0 + 40, cy + 5), fill=(0, 180, 180))
    d.polygon([(x0 + 40, cy - 5), (x0 + 52, cy), (x0 + 40, cy + 5)], fill=(0, 180, 180))
    d.ellipse((x0 + 12, cy + 5, x0 + 20, cy + 11), fill=PAL["ink"])
    d.ellipse((x0 + 32, cy + 5, x0 + 40, cy + 11), fill=PAL["ink"])
    d.text((x0 + 6, y1 - 12), "1:23:58", font=ft("sans_b", 7), fill=PAL["gold"])


def _troops(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["sand"])
    d.text((x0 + 6, y0 + 3), "RIYADH", font=ft("sans_b", 7), fill=PAL["ink"])
    for i, col in enumerate((PAL["green"], PAL["red"])):
        fx = x0 + 8 + i * 24
        d.rectangle((fx, y0 + 10, fx + 4, y0 + 34), fill=PAL["ink"])
        d.polygon([(fx + 4, y0 + 10), (fx + 22, y0 + 16), (fx + 4, y0 + 22)], fill=col)
    d.rectangle((x0 + 6, y1 - 20, x1 - 6, y1 - 14), fill=PAL["grey"])
    d.text((x0 + 6, y1 - 12), "PAKISTAN", font=ft("sans_b", 7), fill=PAL["red"])


def _reject(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["cream"])
    d.text((x0 + 6, y0 + 3), "TEL AVIV", font=ft("sans_b", 7), fill=PAL["ink"])
    d.rectangle((x0 + 6, y0 + 20, x0 + 26, y1 - 16), fill=PAL["sea"])
    d.rectangle((x0 + 30, y0 + 20, x0 + 50, y1 - 16), fill=PAL["red"])
    d.text((x0 + 6, y1 - 12), "NO DEAL", font=ft("sans_b", 7), fill=PAL["red"])


def _street(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(232, 214, 170))
    d.text((x0 + 6, y0 + 3), "DHAKA", font=ft("sans_b", 7), fill=PAL["ink"])
    d.rectangle((x0 + 4, y0 + 16, x0 + 18, y0 + 34), fill=(180, 160, 120))
    d.rectangle((x0 + 22, y0 + 22, x0 + 36, y0 + 36), fill=(150, 130, 95))
    d.rectangle((x0 + 40, y0 + 14, x0 + 52, y0 + 32), fill=(180, 160, 120))
    for fx in (x0 + 10, x0 + 26, x0 + 42):
        d.ellipse((fx, y1 - 26, fx + 6, y1 - 20), fill=PAL["ink"])
        d.rectangle((fx + 1, y1 - 20, fx + 5, y1 - 14), fill=PAL["ink"])
    d.text((x0 + 6, y1 - 12), "2 DEAD", font=ft("sans_b", 7), fill=PAL["red"])


def _swiss(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["pale"])
    d.text((x0 + 6, y0 + 3), "BERN", font=ft("sans_b", 7), fill=PAL["ink"])
    d.rectangle((x0 + 12, y0 + 20, x0 + 44, y0 + 34), fill=PAL["white"], outline=PAL["red"], width=2)
    d.rectangle((x0 + 22, y0 + 18, x0 + 34, y0 + 20), fill=PAL["white"], outline=PAL["ink"])
    d.rectangle((x0 + 26, y0 + 23, x0 + 30, y0 + 31), fill=PAL["red"])
    d.rectangle((x0 + 21, y0 + 26, x0 + 35, y0 + 28), fill=PAL["red"])
    d.text((x0 + 6, y1 - 12), "54.3% YES", font=ft("sans_b", 7), fill=PAL["red"])


def _rial(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["navy"])
    d.text((x0 + 6, y0 + 3), "TEHRAN", font=ft("sans_b", 7), fill=PAL["white"])
    d.line([(x0 + 6, y0 + 12), (x0 + 20, y0 + 20), (x0 + 34, y0 + 16), (x0 + 50, y0 + 32)],
           fill=(255, 90, 90), width=3)
    d.polygon([(x0 + 44, y0 + 27), (x0 + 50, y0 + 32), (x0 + 44, y0 + 37)], fill=(255, 90, 90))
    d.text((x0 + 6, y1 - 12), "3,000,000", font=ft("sans_b", 7), fill=PAL["gold"])


def _football(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["green"])
    d.text((x0 + 6, y0 + 3), "LONDON", font=ft("sans_b", 7), fill=PAL["white"])
    d.ellipse((x0 + 6, y1 - 22, x1 - 6, y1 - 14), outline=PAL["white"], width=2)
    d.rectangle((x0 + 18, y0 + 10, x0 + 44, y0 + 24), fill=PAL["white"])
    d.line([(x0 + 18, y0 + 10), (x0 + 44, y0 + 24)], fill=PAL["ink"], width=1)
    d.line([(x0 + 44, y0 + 10), (x0 + 18, y0 + 24)], fill=PAL["ink"], width=1)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=PAL["white"], outline=PAL["ink"])
    d.text((x0 + 6, y1 - 12), "2-2", font=ft("sans_b", 7), fill=PAL["gold"])


def _nfl(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["green"])
    d.text((x0 + 6, y0 + 3), "NEW YORK", font=ft("sans_b", 7), fill=PAL["white"])
    for i in range(4):
        lx = x0 + 8 + i * 12
        d.line([(lx, y0 + 12), (lx, y1 - 16)], fill=PAL["white"], width=1)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse((cx - 10, cy - 6, cx + 10, cy + 6), fill=PAL["red"], outline=PAL["white"])
    d.text((x0 + 6, y1 - 12), "34-30", font=ft("sans_b", 7), fill=PAL["gold"])


def _drone(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(20, 20, 40))
    d.text((x0 + 4, y0 + 3), "1,017", font=ft("sans_b", 7), fill=PAL["white"])
    for sx, sy in [(8, 10), (24, 20), (40, 8), (50, 22)]:
        d.ellipse((x0 + sx - 3, y0 + sy - 3, x0 + sx + 3, y0 + sy + 3), fill=PAL["white"])
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.rectangle((cx - 10, cy - 4, cx + 10, cy + 4), fill=(150, 150, 150))
    for ox, oy in [(-16, -10), (16, -10), (-16, 10), (16, 10)]:
        d.line([(cx, cy), (cx + ox, cy + oy)], fill=(150, 150, 150), width=2)
        d.ellipse((cx + ox - 6, cy + oy - 2, cx + ox + 6, cy + oy + 2),
                  outline=PAL["white"], width=2)
    d.text((x0 + 4, y1 - 12), "KYIV", font=ft("sans_b", 7), fill=PAL["gold"])


def _ship(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=PAL["sea"])
    d.text((x0 + 6, y0 + 3), "INCHEON", font=ft("sans_b", 7), fill=PAL["white"])
    cy = (y0 + y1) // 2
    d.rectangle((x0 + 4, cy - 4, x0 + 40, cy + 8), fill=(40, 40, 40))
    d.rectangle((x0 + 12, cy - 12, x0 + 22, cy - 4), fill=(200, 200, 200))
    d.polygon([(x0 + 40, cy - 12), (x0 + 52, cy), (x0 + 40, cy + 8)], fill=(120, 120, 120))
    d.line([(x0 + 40, cy - 12), (x0 + 52, y0 + 8)], fill=PAL["gold"], width=2)
    d.text((x0 + 6, y1 - 12), "MISSING", font=ft("sans_b", 7), fill=PAL["white"])


SCENE_DRAW = {
    "spain": _spain, "tanker": _tanker, "taipei": _taipei, "race": _race,
    "troops": _troops, "reject": _reject, "street": _street, "swiss": _swiss,
    "rial": _rial, "football": _football, "nfl": _nfl, "drone": _drone,
    "ship": _ship,
}


# --- the numbered world map ----------------------------------------------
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

# Simple schematic continents, each a list of (longitude, latitude).
CONTINENTS = [
    [(-165, 66), (-140, 70), (-120, 72), (-95, 70), (-80, 60), (-75, 45),
     (-80, 30), (-95, 20), (-105, 22), (-120, 32), (-125, 48), (-150, 60)],
    [(-80, 10), (-60, 5), (-50, -5), (-40, -20), (-55, -35), (-70, -40),
     (-75, -20), (-80, -5)],
    [(-10, 36), (0, 44), (-5, 50), (5, 58), (15, 58), (25, 60), (30, 55),
     (40, 50), (30, 42), (20, 40), (10, 38), (0, 36)],
    [(-17, 15), (-10, 30), (10, 35), (30, 32), (43, 12), (51, 10), (40, -5),
     (35, -20), (25, -30), (18, -35), (12, -18), (8, 4)],
    [(35, 35), (45, 40), (55, 40), (60, 30), (55, 25), (48, 30), (43, 30),
     (35, 30)],
    [(60, 70), (90, 75), (120, 75), (150, 70), (160, 60), (140, 45),
     (130, 35), (120, 25), (105, 10), (100, 5), (95, 15), (85, 20),
     (75, 10), (70, 25), (60, 25), (55, 45), (50, 60)],
    [(130, -12), (140, -15), (150, -25), (145, -38), (135, -35), (130, -25)],
]
REGION_LABELS = {"N AMERICA": (-105, 52), "S AMERICA": (-62, -18),
                 "EUROPE": (12, 52), "AFRICA": (18, 2), "ASIA": (105, 48),
                 "OCEANIA": (140, -28), "MIDDLE EAST": (48, 32)}


def _world(d, box):
    """Draw the schematic world map with numbered pins 1-50."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=PAL["pale"], outline=PAL["ink"], width=1)

    def proj(lon, lat):
        px = x0 + int((lon + 180) / 360 * (x1 - x0))
        py = y0 + int((75 - lat) / 135 * (y1 - y0))
        return px, py

    for shape in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in shape], fill=PAL["land"],
                  outline=(120, 110, 85))
    for name, (lo, la) in REGION_LABELS.items():
        px, py = proj(lo, la)
        d.text((px - 22, py - 4), name, font=ft("sans_b", 7), fill=PAL["grey"])
    for num, (lo, la) in PINS.items():
        jx, jy = JITTER.get(num, (0, 0))
        px, py = proj(lo, la)
        px, py = px + jx, py + jy
        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=PAL["red"],
                  outline=PAL["white"], width=1)
        off = -3 if num < 10 else -6
        d.text((px + off, py - 5), str(num), font=ft("sans_b", 7), fill=PAL["white"])


# --- page assembly --------------------------------------------------------
def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAL["paper"])
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, PAGE_W - 1, PAGE_H - 1), outline=PAL["ink"], width=3)
    d.line([(14, 10), (PAGE_W - 14, 10)], fill=PAL["ink"], width=2)

    # masthead
    d.text((16, 22), "No. 29  •  2026", font=ft("sans", 10), fill=PAL["grey"])
    d.text((14, 62), "ONE DAY  •  ONE PICTURE", font=ft("sans_b", 9), fill=PAL["grey"])
    d.text((PAGE_W - 214, 22), "SUNDAY 29 NOV 2026", font=ft("sans_b", 10), fill=PAL["red"])
    d.text((PAGE_W - 214, 62), "50 STORIES  •  ALL CHECKED", font=ft("sans_b", 9), fill=PAL["grey"])
    title = "THE WORLD TODAY"
    tf = ft("serif_b", 42)
    d.text(((PAGE_W - d.textlength(title, font=tf)) / 2, 14), title, font=tf, fill=PAL["ink"])
    d.line([(14, 78), (PAGE_W - 14, 78)], fill=PAL["ink"], width=2)
    sub = "EVERY STORY CHECKED TO 29 NOVEMBER 2026"
    sf = ft("sans_b", 12)
    d.text(((PAGE_W - d.textlength(sub, font=sf)) / 2, 82), sub, font=sf, fill=PAL["red"])

    # stats strip
    d.rectangle((14, 100, PAGE_W - 14, 120), fill=PAL["ink"])
    stats = "50 STORIES  •  10 REGIONS  •  14 FIELDS  •  15 SCENES  •  MAP 1-50  •  UTC TIMELINE  •  DATE CHECK"
    stf = ft("sans_b", 10)
    d.text(((PAGE_W - d.textlength(stats, font=stf)) / 2, 106), stats, font=stf, fill=PAL["white"])

    # UTC timeline strip (coarse labels only — no invented minutes)
    d.rectangle((14, 124, PAGE_W - 14, 146), outline=PAL["grey"], width=1)
    d.text((20, 128), "UTC TIMELINE", font=ft("sans_b", 9), fill=PAL["red"])
    tl = "MORNING Kamchatka M6.7  •  AFTERNOON Qatar GP 16:00 UTC; Arsenal-City 16:30 GMT  •  EVENING Spain: PP 134, Sanchez concedes"
    d.text((118, 129), tl, font=ft("sans", 9), fill=PAL["ink"])
    d.line([(14, 146), (PAGE_W - 14, 146)], fill=PAL["ink"], width=1)

    # heroes 1-3
    hy, hh = 152, 188
    for i, (num, head, summ, bdg, kind) in enumerate(HEROES):
        x = 14 + i * 334
        d.rectangle((x, hy, x + 326, hy + hh), outline=PAL["ink"], width=1)
        SCENE_DRAW[kind](d, x + 1, hy + 1, x + 325, hy + 100)
        d.text((x + 8, hy + 104), str(num), font=ft("serif_b", 14), fill=PAL["red"])
        hf = ft("sans_b", 12)
        for j, ln in enumerate(fit(d, head, hf, 300)[:2]):
            d.text((x + 26, hy + 106 + j * 14), ln, font=hf, fill=PAL["ink"])
        block(d, x + 8, hy + 136, summ, ft("sans", 10), 310, 12, limit=3)
        tag(d, x + 8, hy + hh - 18, bdg)
        d.text((x + 84, hy + hh - 16), "29 NOV 2026", font=ft("sans", 8), fill=PAL["grey"])

    # illustrated 4-13
    d.rectangle((14, 346, PAGE_W - 14, 364), fill=PAL["red"])
    d.text((20, 350), "ILLUSTRATED  •  STORIES 4-13  —  EVERY ONE WITH ITS OWN SCENE",
           font=ft("sans_b", 10), fill=PAL["white"])
    iy = 368
    for row in range(5):
        for col in range(2):
            num, head, summ, bdg, kind = ILLUSTRATED[row * 2 + col]
            x = 14 + col * 501
            y = iy + row * 56
            d.rectangle((x, y, x + 497, y + 53), outline=PAL["grey"], width=1)
            SCENE_DRAW[kind](d, x + 1, y + 1, x + 57, y + 52)
            d.text((x + 64, y + 4), str(num), font=ft("serif_b", 12), fill=PAL["red"])
            d.text((x + 82, y + 5), head, font=ft("sans_b", 10), fill=PAL["ink"])
            block(d, x + 64, y + 20, summ, ft("sans", 9), 424, 11, limit=2)
            tag(d, x + 64, y + 40, bdg)

    # map 1-50
    my = 654
    d.rectangle((14, my, PAGE_W - 14, my + 18), fill=PAL["ink"])
    d.text((20, my + 3), "THE WORLD IN NUMBERS  —  MAP 1-50", font=ft("sans_b", 10), fill=PAL["white"])
    d.text((PAGE_W - 260, my + 3), "RED PIN = STORY NUMBER", font=ft("sans", 9), fill=PAL["white"])
    _world(d, (14, my + 20, PAGE_W - 14, my + 100))

    # the rest 14-50
    ry = 760
    d.rectangle((14, ry, PAGE_W - 14, ry + 18), fill=PAL["red"])
    d.text((20, ry + 3), "THE REST OF THE DAY  —  STORIES 14-50", font=ft("sans_b", 10), fill=PAL["white"])
    for idx, (num, head, bdg) in enumerate(REST):
        col = idx // 13
        r = idx % 13
        x = 14 + col * 334
        y = ry + 21 + r * 9
        d.text((x, y), str(num), font=ft("sans_b", 8), fill=PAL["red"])
        d.text((x + 20, y), head, font=ft("sans", 8), fill=PAL["ink"])
        tag(d, x + 268, y, bdg, tiny=True)

    # date check + not yet
    by = 904
    for col, (heading, items, colour) in enumerate([
        ("DATE CHECK — NOT 29 NOVEMBER (EXCLUDED)", EXCLUDED, PAL["red"]),
        ("NOT YET — AFTER 29 NOVEMBER", NOTYET, PAL["teal"]),
    ]):
        x = 14 + col * 501
        d.rectangle((x, by, x + 497, by + 64), outline=PAL["ink"], width=1)
        d.rectangle((x, by, x + 497, by + 16), fill=colour)
        d.text((x + 6, by + 3), heading, font=ft("sans_b", 9), fill=PAL["white"])
        if col == 0:
            for i, (t, why) in enumerate(items):
                cx = x + 6 + (i // 6) * 248
                cy = by + 19 + (i % 6) * 7
                d.text((cx, cy), "X " + t + " - " + why, font=ft("sans", 7), fill=PAL["ink"])
        else:
            for i, t in enumerate(items):
                cx = x + 6 + (i // 3) * 248
                cy = by + 19 + (i % 3) * 11
                d.text((cx, cy), "* " + t, font=ft("sans", 8), fill=PAL["ink"])

    # footer: legend, sources, regions, fields
    fy = 972
    d.line([(14, fy), (PAGE_W - 14, fy)], fill=PAL["ink"], width=1)
    d.text((14, fy + 3), "BADGES:  CONFIRMED = 2+ outlets  •  OFFICIAL = on the record  •  REPORTED = one outlet",
           font=ft("sans_b", 8), fill=PAL["ink"])
    d.text((14, fy + 13), "Sources: OneTurn day page (106 stories), Reuters, AP, AFP, Yonhap, SCMP, BBC, FIA. All 50 stories dated 29 Nov 2026.",
           font=ft("sans", 7), fill=PAL["grey"])
    d.text((14, fy + 23), "Regions: Europe, East Asia, Southeast Asia, South Asia, Middle East, North America, South America, Africa, Oceania, Global.",
           font=ft("sans", 7), fill=PAL["grey"])
    d.text((14, fy + 33), "Fields: Politics, Conflict, Disaster, Science, Technology, Markets, Health, Economy, Energy, Justice, Space, Sport, Culture, Society.",
           font=ft("sans", 7), fill=PAL["grey"])

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
