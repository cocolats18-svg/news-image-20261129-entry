#!/usr/bin/env python3
"""Draw the front page of 29 November 2026: a newspaper-style one-day news image.
Fresh code written for this entry only. Output: entry.png (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 232)
INK = (24, 24, 24)
RED = (158, 28, 28)
BLUE = (28, 58, 110)
GREY = (96, 90, 82)
LIGHT = (232, 226, 214)
GOLD = (176, 128, 32)

FD = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_MAST = font("DejaVuSerif-Bold.ttf", 58)
F_DATE = font("DejaVuSerif-Bold.ttf", 30)
F_HEAD = font("DejaVuSerif-Bold.ttf", 40)
F_SUB = font("DejaVuSerif-Bold.ttf", 24)
F_KICK = font("DejaVuSans-Bold.ttf", 19)
F_BODY = font("DejaVuSans.ttf", 21)
F_SMALL = font("DejaVuSans.ttf", 18)
F_FOOT = font("DejaVuSans.ttf", 16)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(text, fnt, x, y, width, leading=None, color=INK):
    if leading is None:
        leading = fnt.size + 7
    for ln in wrap(text, fnt, width):
        d.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y

def kicker(x, y, text, color=RED):
    d.text((x, y), text.upper(), font=F_KICK, fill=color)
    return y + 26

def panel(x, y, w, h, fill=(255, 255, 255)):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=fill, outline=INK, width=2)

def hline(y, x0=40, x1=984, wdt=3, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=wdt)

# ---------- masthead ----------
d.text((40, 26), "THE WORLD IN ONE DAY", font=F_MAST, fill=INK)
hline(104)
d.text((40, 118), "SUNDAY, 29 NOVEMBER 2026", font=F_DATE, fill=RED)
d.text((700, 126), "ONE DAY  •  ONE PAGE", font=F_KICK, fill=GREY)
hline(164, wdt=2)

# ---------- lead: Spain ----------
panel(40, 182, 600, 340)
kicker(60, 198, "Lead story — Europe")
d.text((60, 224), "SPAIN SWINGS", font=F_HEAD, fill=INK)
d.text((60, 268), "RIGHT", font=F_HEAD, fill=RED)
para("Conservatives win the snap election and, with the far-right Vox, "
     "take a majority. Prime Minister Sánchez concedes after eight years "
     "in power. Far right set for power for the first time since Franco.",
     F_BODY, 60, 318, 560)
# mini parliament bars
bx, by = 60, 448
for i, (lab, n, col) in enumerate([("PP", 134, BLUE), ("PSOE", 115, RED), ("VOX", 52, GOLD)]):
    x0 = bx + i * 190
    d.rectangle([x0, by, x0 + 150, by + 16], fill=col)
    d.text((x0, by + 22), f"{lab}  {n} seats", font=F_SMALL, fill=INK)
d.text((60, 496), "Turnout highest since 1982  •  176 seats needed for a majority",
       font=F_SMALL, fill=GREY)

# ---------- right column: Red Sea ----------
panel(660, 182, 324, 160)
kicker(676, 196, "Middle East — Red Sea")
para("Houthis threaten Saudi ports, including Jeddah, after a coalition "
     "strike on Yemen's Ras Isa fuel port.", F_SMALL, 676, 224, 292)
d.line([(676, 330), (968, 330)], fill=RED, width=3)

panel(660, 352, 324, 160)
kicker(676, 366, "Middle East — Gulf")
para("Pakistan sends troops to Saudi Arabia to bolster its defences "
     "after Houthi attacks.", F_SMALL, 676, 394, 292)
# two flag blocks
d.rectangle([676, 472, 806, 502], fill=(20, 90, 50))
d.text((694, 478), "PAKISTAN", font=F_KICK, fill=(255, 255, 255))
d.rectangle([818, 472, 944, 502], fill=(0, 110, 70))
d.text((850, 478), "SAUDI", font=F_KICK, fill=(255, 255, 255))

hline(532, wdt=2)

# ---------- second row: three panels ----------
row2 = [
    (40, 552, 304, 190, "Israel — Politics",
     "Netanyahu and rival Eisenkot meet on a unity government — but the "
     "talks end with no deal, leaving the prime minister's future in doubt."),
    (360, 552, 304, 190, "Ukraine — War",
     "Russian attacks kill at least three in Ukraine as Moscow says it "
     "downed more than 1,000 drones in a day of heavy strikes."),
    (680, 552, 304, 190, "Economy — Shopping",
     "Black Friday online spending hits a record $13.1 billion in the US, "
     "up 11%, as shoppers hunt deals and AI gadgets."),
]
for x, y, w, h, kick, body in row2:
    panel(x, y, w, h)
    kicker(x + 16, y + 12, kick)
    para(body, F_SMALL, x + 16, y + 44, w - 32, leading=25)

# ---------- third row: three panels ----------
row3 = [
    (40, 762, 304, 190, "Culture — Music",
     "Mike Love, co-founder of the Beach Boys and voice of “California "
     "Girls”, dies aged 85."),
    (360, 762, 304, 190, "Americas — Honduras",
     "A bus crash in Honduras kills at least nine people and injures 28 "
     "more, officials say."),
    (680, 762, 304, 190, "Health & Energy",
     "Ebola deaths in DR Congo pass 6,000, officials say. OPEC+ puts off "
     "a decision on 2027 output levels."),
]
for x, y, w, h, kick, body in row3:
    panel(x, y, w, h)
    kicker(x + 16, y + 12, kick)
    para(body, F_BODY, x + 16, y + 42, w - 32)

hline(972, wdt=2)
d.text((40, 980), "All stories reported on Sunday 29 November 2026  •  Sources: Reuters, Associated Press",
       font=F_FOOT, fill=GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes", img.size)
