#!/usr/bin/env python3
"""Compose the 4 December 2026 world-news front page (1024x1024).

Broadsheet: masthead naming the day, US jobs lead with big figures,
then a dense grid of short dated stories across six regions.
All text is drawn here so it stays crisp. Run: python3 draw.py -> entry.png
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024
PAPER = (246, 241, 231)
INK = (20, 33, 61)
RED = (179, 64, 42)
TEAL = (31, 111, 107)
GREY = (84, 90, 104)
PANEL = (252, 249, 242)
RULEC = (20, 33, 61)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 30
CW = W - 2 * MX

def tw(s, font):
    return d.textbbox((0, 0), s, font=font)[2]

def wrap(s, font, max_w):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(t, font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

# ---------------- masthead ----------------
y = 18
d.rectangle([MX, y, MX + CW, y + 5], fill=INK)
y += 10
f_title = F(SERIF_B, 48)
title = "THE WORLD IN ONE DAY"
d.text((MX + (CW - tw(title, f_title)) / 2, y), title, font=f_title, fill=INK)
y += 56
f_date = F(SERIF_B, 28)
date = "Friday · 4 December 2026"
d.text((MX + (CW - tw(date, f_date)) / 2, y), date, font=f_date, fill=RED)
y += 36
f_strap = F(SANS, 15)
strap = "20 stories · 6 regions · what happened, as reported on the day"
d.text((MX + (CW - tw(strap, f_strap)) / 2, y), strap, font=f_strap, fill=GREY)
y += 24
d.rectangle([MX, y, MX + CW, y + 3], fill=INK)
d.rectangle([MX, y + 6, MX + CW, y + 7], fill=INK)
y += 16

# ---------------- lead: US jobs ----------------
lead_h = 150
d.rectangle([MX, y, MX + CW, y + lead_h], fill=INK)
f_kick = F(SANS_B, 13)
d.text((MX + 14, y + 10), "UNITED STATES · LABOUR MARKET", font=f_kick, fill=(255, 210, 140))
f_lead = F(SERIF_B, 31)
lead1 = "US hiring turns negative: −6,000 jobs"
d.text((MX + 14, y + 30), lead1, font=f_lead, fill=(255, 255, 255))
f_lead2 = F(SANS, 15)
lead2 = ("November payrolls fell 6,000 vs +86,000 expected; unemployment eased to 4.0% "
         "as 178,000 left the labour force. Wages +0.2%; October revised to +144,000.")
for i, line in enumerate(wrap(lead2, f_lead2, CW - 240)):
    d.text((MX + 14, y + 72 + i * 19), line, font=f_lead2, fill=(230, 233, 240))
f_big = F(SERIF_B, 44)
d.text((MX + CW - 205, y + 34), "−6,000", font=f_big, fill=(255, 210, 140))
f_big2 = F(SANS_B, 15)
d.text((MX + CW - 205, y + 88), "4.0% jobless", font=f_big2, fill=(255, 255, 255))
d.text((MX + CW - 205, y + 110), "Fed path in doubt", font=f_big2, fill=(255, 255, 255))
y += lead_h + 12

# ---------------- story grid ----------------
# (region, headline, detail) — all happened or first reported 4 Dec 2026
stories = [
    ("EUROPE", "Kyiv mourns as strikes hit power grid",
     "Day of mourning for Dec 2–3 dead; overnight drones hit Kyiv, Kharkiv substations."),
    ("MIDDLE EAST", "Iran: 3 tankers hit Hormuz mines",
     "Guards claim fires off Khasab & Musandam; US says lanes mine-free. Unverified."),
    ("MIDDLE EAST", "500 troops to Gaza within 60 days",
     "US-led force to start in Rafah; Morocco, Kosovo, Albania committed."),
    ("EUROPE", "Italy general strike halts travel",
     "24-hour walkout; flights only 7–10am & 6–9pm protected; ~70,000 affected."),
    ("EUROPE", "5 dead at Russian nuclear centre",
     "Fire at Sarov Federal Nuclear Center; officials say radiation normal."),
    ("ASIA", "India hikes rates 50bp to 6.00%",
     "RBI jumbo rise on inflation; Sensex closes +0.52%, Nifty +0.20%."),
    ("ASIA-PACIFIC", "62 killed in Papua unrest",
     "Police give toll Friday; Prabowo orders forces to contain violence."),
    ("OCEANIA", "Sydney bakes above 40°C",
     "Observatory Hill past 40°, airport 41.7°; total fire bans, heatwave to Sunday."),
    ("OCEANIA", "Woolworths hack hits 14m records",
     "CEO apologises Friday; court also finds sham discounts misled shoppers."),
    ("MARKETS", "Bitcoin at 28-month low",
     "Encryption fears drive slide; tech warns to upgrade cryptography."),
    ("MARKETS", "Brent slips below $91; gold plunges",
     "Oil −2.5% on supply glut; silver −4.9%, gold −2.1% in India trade."),
    ("AFRICA", "Madagascar warrant for ex-president",
     "Court seeks Rajoelina & ex-PM Ntsay on terror-financing charges."),
    ("LATIN AMERICA", "González returns to Venezuela",
     "Opposition leader back from 2 years' exile; prisoners to free by year-end."),
    ("UNITED STATES", "2nd judge blocks Trump arch",
     "Chutkan injunction bars 250-ft Arlington arch without Congress."),
    ("UNITED STATES", "California drops death-penalty defence",
     "Attorney general says state will no longer defend capital punishment."),
    ("SPORT", "Woods plays 2nd round in comeback",
     "After 867 days out, 77 in opener (last of 20); Fitzpatrick leads at −7."),
    ("ASIA", "Kospi leads Asia gains",
     "Seoul extends rally as US chipmakers lift region; Nikkei +0.69%."),
    ("SCIENCE", "Gaia maps Milky Way in detail",
     "Telescope data yields thousands of exoplanet candidates, black holes."),
    ("DIPLOMACY", "China–Australia talks in Sydney",
     "10th High Level Dialogue held Friday as ties advance."),
]

cols = 3
gap = 10
col_w = (CW - gap * (cols - 1)) // cols
rows = (len(stories) + cols - 1) // cols
grid_top = y
footer_h = 34
grid_h = H - footer_h - grid_top - 8
row_h = grid_h // rows

f_reg = F(SANS_B, 10)
f_head = F(SERIF_B, 15)
f_body = F(SANS, 11.5)

for i, (region, head, body) in enumerate(stories):
    r, c = divmod(i, cols)
    x0 = MX + c * (col_w + gap)
    y0 = grid_top + r * row_h
    d.rectangle([x0, y0, x0 + col_w, y0 + row_h - 6], fill=PANEL, outline=RULEC, width=1)
    d.rectangle([x0, y0, x0 + col_w, y0 + 16], fill=TEAL)
    d.text((x0 + 7, y0 + 2), region, font=f_reg, fill=(255, 255, 255))
    yy = y0 + 21
    for line in wrap(head, f_head, col_w - 14)[:2]:
        d.text((x0 + 7, yy), line, font=f_head, fill=INK)
        yy += 18
    for line in wrap(body, f_body, col_w - 14)[:3]:
        d.text((x0 + 7, yy), line, font=f_body, fill=(40, 48, 66))
        yy += 14

# ---------------- footer ----------------
fy = H - footer_h
d.rectangle([MX, fy, MX + CW, fy + 2], fill=INK)
f_foot = F(SANS, 12)
foot = "Friday 4 December 2026 · Sources: Reuters, AP, BLS, RBI, police & officials as reported · Hormuz claim unverified"
d.text((MX + (CW - tw(foot, f_foot)) / 2, fy + 8), foot, font=f_foot, fill=GREY)

out = os.path.join(HERE, "entry.png")
img.save(out, "PNG", optimize=True)
print(f"wrote {out} {img.size} {os.path.getsize(out)} bytes")
