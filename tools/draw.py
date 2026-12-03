#!/usr/bin/env python3
"""Draw entry.png for news-image-20261203: 'THE WORLD IN ONE PAGE',
Thursday 3 December 2026. Flat-colour newspaper, 1024x1024, quantized.

Run: python3 tools/draw.py  -> writes entry.png next to this file's parent
(or pass an output path). Deterministic: no time, no randomness.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)
INK = (22, 22, 22)
RED = (178, 32, 44)
NAVY = (28, 52, 84)
BLUE = (31, 78, 121)
TEAL = (18, 96, 92)
GOLD = (176, 124, 24)
GREEN = (46, 110, 58)
AMBER = (176, 124, 24)
GREY = (90, 90, 90)
LIGHT = (232, 226, 208)
WHITE = (255, 255, 255)
BLACK = (16, 16, 16)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS_O = FD + "DejaVuSerif.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


f_mast = F(SERIF_B, 44)
f_mast_sub = F(SANS_B, 13)
f_banner = F(SANS_B, 13)
f_tick = F(SANS_B, 12)
f_sec = F(SANS_B, 11)
f_head = F(SANS_B, 12)
f_head_s = F(SANS_B, 11)
f_body = F(SANS, 10)
f_body_s = F(SANS, 9)
f_src = F(SANS_O, 8)
f_tag = F(SANS_B, 8)
f_num = F(SANS_B, 20)
f_num_s = F(SANS_B, 15)
f_pin = F(SANS_B, 9)


def wrap(draw, text, font, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, font, fill, leading=None):
    if leading is None:
        leading = font.size + 2
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def trunc(draw, text, font, width):
    if draw.textlength(text, font=font) <= width:
        return text
    while text and draw.textlength(text + "...", font=font) > width:
        text = text[:-1]
    return text + "..."


def tag_chip(draw, x, y, tag):
    colors = {"OFFICIAL": GREEN, "REPORTED": AMBER, "CLAIM": RED}
    c = colors.get(tag, GREY)
    w = draw.textlength(tag, font=f_tag) + 8
    draw.rounded_rectangle([x, y, x + w, y + 11], radius=2, fill=c)
    draw.text((x + 4, y + 1), tag, font=f_tag, fill=WHITE)
    return w


def scene_header(draw, x, y, w, num, region, tag):
    draw.rectangle([x, y, x + w, y + 16], fill=NAVY)
    draw.text((x + 4, y + 2), "%02d  %s" % (num, region), font=f_sec, fill=WHITE)
    tw = draw.textlength(tag, font=f_tag) + 8
    tag_chip(draw, x + w - tw - 4, y + 2, tag)


def scene_box(img, draw, x, y, w, h, num, region, tag, headline, body,
              source, art, head_font=None):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=WHITE)
    scene_header(draw, x, y, w, num, region, tag)
    hf = head_font or f_head
    hl = wrap(draw, headline, hf, w - 10)[:2]
    head_h = len(hl) * (hf.size + 2)
    # body lines: fit what is left after art gets at least 30px
    bl_all = wrap(draw, body, f_body_s, w - 10)
    avail = h - 16 - 12 - 6 - head_h
    max_bl = 2
    ih = avail - max_bl * (f_body_s.size + 2)
    if ih < 30:
        max_bl = 1
        ih = avail - (f_body_s.size + 2)
    if ih > 62:
        ih = 62
    iy = y + 16
    # draw art at fixed 62px height, then scale to ih (never overflows)
    tmp = Image.new("RGB", (w - 2, 62), WHITE)
    td = ImageDraw.Draw(tmp)
    art(td, 0, 0, w - 2, 62)
    if ih != 62:
        tmp = tmp.resize((w - 2, ih), Image.BILINEAR)
    img.paste(tmp, (x + 1, iy))
    ty = iy + ih + 3
    ty = text_block(draw, x + 5, ty, hl, hf, INK, hf.size + 2)
    ty = text_block(draw, x + 5, ty + 1, bl_all[:max_bl], f_body_s,
                    (40, 40, 40), f_body_s.size + 2)
    draw.text((x + 5, y + h - 12), trunc(draw, source, f_src, w - 10),
              font=f_src, fill=GREY)


# ------------------------- scene art (flat pictograms) -------------------------

def art_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 64, 96))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(20, 36, 56))
    d.rectangle([x, y + h - 20, x + w, y + h - 18], fill=(120, 120, 120))
    # mountains
    d.polygon([(x, y + h - 20), (x + 40, y + 12), (x + 80, y + h - 20)],
              fill=(24, 44, 68))
    d.polygon([(x + 60, y + h - 20), (x + 110, y + 22), (x + 160, y + h - 20)],
              fill=(24, 44, 68))
    # train body
    tx, ty, tw, th = x + w // 2 - 78, y + 14, 156, 30
    d.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=4, fill=RED)
    d.rectangle([tx, ty + 8, tx + tw, ty + 12], fill=(255, 255, 255))
    for i in range(5):
        d.rectangle([tx + 10 + i * 30, ty + 16, tx + 24 + i * 30, ty + 26],
                    fill=(255, 236, 160))
    for wx in (tx + 22, tx + 78, tx + 134):
        d.ellipse([wx - 6, ty + th - 2, wx + 6, ty + th + 8], fill=BLACK)
    d.rectangle([x + w - 34, y + 4, x + w - 30, y + 16], fill=(120, 40, 40))
    d.rectangle([x + w - 34, y + 4, x + w - 14, y + 12], fill=RED)


def art_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(30, 32, 40))
    # buildings
    for bx, bw, bh in ((0, 34, 30), (38, 26, 44), (68, 30, 36), (102, 28, 48),
                       (134, 30, 34), (168, 26, 42), (198, 30, 30),
                       (232, 26, 40), (262, 30, 34), (296, 24, 44)):
        d.rectangle([x + bx, y + h - 8 - bh, x + bx + bw, y + h - 8],
                    fill=(24, 26, 34))
        for wy in range(2):
            for wx in range(2):
                d.rectangle([x + bx + 5 + wx * 11, y + h - 8 - bh + 6 + wy * 12,
                             x + bx + 9 + wx * 11, y + h - 8 - bh + 10 + wy * 12],
                            fill=(255, 214, 120))
    # explosion star
    ex, ey = x + w - 52, y + 12
    for dx, dy in ((0, -12), (9, -9), (12, 0), (9, 9), (0, 12), (-9, 9),
                   (-12, 0), (-9, -9)):
        d.line([ex, ey, ex + dx, ey + dy], fill=(255, 170, 40), width=3)
    d.ellipse([ex - 6, ey - 6, ex + 6, ey + 6], fill=(255, 210, 90))
    # drone
    dx, dy = x + 52, y + 14
    d.ellipse([dx - 4, dy - 3, dx + 4, dy + 3], fill=(200, 200, 200))
    d.line([dx - 14, dy - 6, dx + 14, dy - 6], fill=(200, 200, 200), width=2)
    d.ellipse([dx - 18, dy - 9, dx - 10, dy - 3], fill=(220, 220, 220))
    d.ellipse([dx + 10, dy - 9, dx + 18, dy - 3], fill=(220, 220, 220))


def art_lebanon(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(31, 78, 121))
    # UN emblem: circle + grid
    cx, cy, r = x + 42, y + h // 2 + 2, 20
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE, width=2)
    for k in range(-2, 3):
        d.line([cx - r + 4, cy + k * 7, cx + r - 4, cy + k * 7], fill=WHITE,
               width=1)
    d.line([cx, cy - r, cx, cy + r], fill=WHITE, width=1)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=WHITE)
    # rubble blocks
    for bx, by, bw, bh in ((90, 34, 60, 10), (100, 24, 44, 10),
                           (120, 14, 52, 10), (150, 34, 60, 10),
                           (170, 24, 40, 10), (200, 34, 70, 10)):
        d.rectangle([x + bx, y + by, x + bx + bw, y + by + bh],
                    fill=(120, 110, 96))
    d.rectangle([x + 90, y + h - 8, x + w, y + h], fill=(90, 82, 70))


def art_asteroid(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(10, 12, 26))
    for sx, sy in ((14, 8), (60, 20), (110, 6), (170, 14), (230, 8),
                   (290, 18), (40, 44), (250, 40)):
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    # earth
    ex, ey, er = x + 46, y + h // 2 + 4, 18
    d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=(52, 120, 200))
    d.ellipse([ex - er + 6, ey - 8, ex + 2, ey + 2], fill=(70, 160, 90))
    d.ellipse([ex - 4, ey + 6, ex + er - 8, ey + er - 2], fill=(70, 160, 90))
    # orbit + rocks
    d.ellipse([x + 70, y - 6, x + w + 30, y + h + 26], outline=(90, 110, 150),
              width=1)
    for rx, ry, rr in ((150, 10, 7), (230, 34, 5), (280, 16, 4)):
        d.ellipse([x + rx - rr, y + ry - rr, x + rx + rr, y + ry + rr],
                  fill=(150, 140, 130))
        d.ellipse([x + rx - 2, y + ry - 2, x + rx + 1, y + ry + 1],
                  fill=(110, 100, 90))


def art_heat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 120, 40))
    # sun
    sx, sy, r = x + 52, y + h // 2, 20
    for a in range(8):
        import math
        x1 = sx + int((r + 4) * math.cos(a * math.pi / 4))
        y1 = sy + int((r + 4) * math.sin(a * math.pi / 4))
        x2 = sx + int((r + 12) * math.cos(a * math.pi / 4))
        y2 = sy + int((r + 12) * math.sin(a * math.pi / 4))
        d.line([x1, y1, x2, y2], fill=(255, 220, 90), width=3)
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 214, 80))
    # thermometer
    tx = x + w - 52
    d.rounded_rectangle([tx, y + 6, tx + 16, y + h - 14], radius=8,
                        fill=WHITE)
    d.ellipse([tx - 5, y + h - 24, tx + 21, y + h - 2], fill=RED)
    d.rectangle([tx + 6, y + 14, tx + 10, y + h - 16], fill=RED)
    d.text((tx + 24, y + 8), "46", font=F(SANS_B, 16), fill=WHITE)
    d.text((tx + 24, y + 28), "C", font=F(SANS_B, 12), fill=WHITE)


def art_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 96, 120))
    # cloud
    d.ellipse([x + 20, y + 4, x + 80, y + 26], fill=(220, 226, 232))
    d.ellipse([x + 60, y - 2, x + 120, y + 24], fill=(220, 226, 232))
    # rain
    for rx in range(16, w, 18):
        d.line([x + rx, y + 26, x + rx - 5, y + 40], fill=(180, 200, 220),
               width=2)
    # flood water
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(40, 70, 100))
    # car half-submerged
    cx, cy = x + w // 2 - 40, y + h - 30
    d.rounded_rectangle([cx, cy, cx + 80, cy + 16], radius=5, fill=RED)
    d.rectangle([cx + 14, cy - 10, cx + 64, cy], fill=RED)
    d.rectangle([cx + 20, cy - 8, cx + 36, cy - 1], fill=(180, 220, 240))
    d.rectangle([cx + 42, cy - 8, cx + 58, cy - 1], fill=(180, 220, 240))
    # rescue boat
    bx = x + w - 70
    d.polygon([(bx, y + h - 14), (bx + 44, y + h - 14), (bx + 38, y + h - 4),
               (bx + 6, y + h - 4)], fill=(255, 170, 40))


def art_india(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 90, 60))
    # parliament dome
    px, py = x + w // 2, y + h - 8
    d.rectangle([px - 70, py - 22, px + 70, py], fill=(240, 235, 220))
    d.ellipse([px - 26, py - 44, px + 26, py - 14], fill=(240, 235, 220))
    d.rectangle([px - 2, py - 52, px + 2, py - 44], fill=(240, 235, 220))
    for i in range(7):
        cx = px - 60 + i * 20
        d.rectangle([cx, py - 20, cx + 8, py], fill=(200, 192, 172))
    # big number
    d.text((x + 8, y + 4), "363", font=F(SANS_B, 20), fill=WHITE)
    d.text((x + 8, y + 26), "VOTES", font=F(SANS_B, 10), fill=(255, 220, 120))


def art_cyber(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 28, 40))
    # binary rain
    for i, (bx, by, s) in enumerate(((8, 6, "01"), (30, 16, "10"),
                                     (52, 6, "11"), (200, 10, "01"),
                                     (226, 22, "10"), (250, 6, "00"))):
        d.text((x + bx, y + by), s, font=F(SANS, 9), fill=(70, 120, 90))
    # laptop
    lx, ly = x + w // 2 - 44, y + 12
    d.rectangle([lx, ly, lx + 88, ly + 30], outline=(180, 180, 180), width=2,
                fill=(40, 46, 64))
    d.polygon([(lx - 8, ly + 34), (lx + 96, ly + 34), (lx + 88, ly + 30),
               (lx, ly + 30)], fill=(120, 120, 120))
    # warning triangle
    tx, ty = lx + 44, ly + 15
    d.polygon([(tx, ty - 9), (tx + 10, ty + 8), (tx - 10, ty + 8)],
              fill=(255, 200, 40))
    d.text((tx - 1, ty - 6), "!", font=F(SANS_B, 11), fill=BLACK)


def art_schumer(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 52, 84))
    # capitol dome
    px, py = x + 56, y + h - 6
    d.rectangle([px - 34, py - 20, px + 34, py], fill=(235, 232, 222))
    d.ellipse([px - 18, py - 36, px + 18, py - 16], fill=(235, 232, 222))
    d.rectangle([px - 1, py - 42, px + 1, py - 36], fill=(235, 232, 222))
    for i in range(5):
        cx = px - 28 + i * 12
        d.rectangle([cx, py - 18, cx + 6, py], fill=(200, 196, 182))
    d.text((x + 108, y + 6), "38-12", font=F(SANS_B, 22), fill=WHITE)
    d.text((x + 108, y + 30), "SCHUMER", font=F(SANS_B, 11),
           fill=(255, 220, 120))
    d.text((x + 108, y + 43), "KEEPS LEAD", font=F(SANS_B, 11), fill=WHITE)


def art_knesset(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 60, 110))
    px, py = x + w // 2, y + h - 6
    d.rectangle([px - 64, py - 22, px + 64, py], fill=(235, 230, 220))
    d.polygon([(px - 70, py - 22), (px + 70, py - 22), (px, py - 34)],
              fill=(220, 214, 200))
    for i in range(6):
        cx = px - 54 + i * 19
        d.rectangle([cx, py - 20, cx + 8, py], fill=(190, 184, 170))
    # seats bar 48/120
    bx, by = x + 10, y + 6
    d.rectangle([bx, by, bx + 120, by + 10], outline=WHITE, width=1)
    d.rectangle([bx, by, bx + 48, by + 10], fill=(255, 220, 120))
    d.text((bx + 126, by - 1), "48/120", font=F(SANS_B, 10), fill=WHITE)


def art_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 110, 140))
    # sea
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(24, 70, 100))
    # tanker
    tx, ty = x + 14, y + h - 34
    d.rectangle([tx, ty, tx + 130, ty + 16], fill=(60, 60, 60))
    d.rectangle([tx + 96, ty - 14, tx + 126, ty], fill=(200, 200, 200))
    d.rectangle([tx + 8, ty - 8, tx + 88, ty], fill=(140, 40, 40))
    # frigate
    fx = x + w - 92
    d.polygon([(fx, y + h - 20), (fx + 84, y + h - 20), (fx + 76, y + h - 8),
               (fx + 8, y + h - 8)], fill=(150, 150, 150))
    d.rectangle([fx + 30, y + h - 34, fx + 52, y + h - 20], fill=(170, 170, 170))
    # helicopter
    hx, hy = x + w // 2 + 20, y + 8
    d.ellipse([hx, hy, hx + 26, hy + 8], fill=(200, 200, 200))
    d.line([hx - 12, hy + 2, hx + 38, hy + 2], fill=(220, 220, 220), width=2)
    d.line([hx + 20, hy + 4, hx + 20, hy + 14], fill=(200, 200, 200), width=2)


def art_un(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(31, 78, 121))
    # ballot box
    bx, by = x + 16, y + 12
    d.rectangle([bx, by, bx + 44, by + 30], fill=(240, 240, 240))
    d.rectangle([bx + 14, by - 6, bx + 30, by], fill=(220, 220, 220))
    d.line([bx + 18, by - 12, bx + 26, by - 6], fill=WHITE, width=2)
    # poll bars
    gx, gy = x + 76, y + 8
    d.text((gx, gy), "GRYNSPAN 11", font=F(SANS_B, 10), fill=WHITE)
    d.rectangle([gx, gy + 12, gx + 88, gy + 20], fill=(255, 220, 120))
    d.text((gx, gy + 24), "NUSSEIBEH 8", font=F(SANS_B, 10), fill=WHITE)
    d.rectangle([gx, gy + 36, gx + 64, gy + 44], fill=(140, 190, 220))
    d.line([gx + 72, gy + 10, gx + 72, gy + 46], fill=RED, width=2)
    d.text((gx + 76, gy + 10), "NEED 9", font=F(SANS_B, 8), fill=(255, 180, 180))


def art_cricket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(46, 110, 58))
    # pitch
    d.rectangle([x + 30, y + h - 16, x + w - 30, y + h - 8],
                fill=(210, 190, 150))
    # stumps
    for sx in (x + 44, x + 50, x + 56):
        d.rectangle([sx, y + h - 30, sx + 3, y + h - 16], fill=(255, 230, 150))
    for sx in (x + w - 58, x + w - 52, x + w - 46):
        d.rectangle([sx, y + h - 30, sx + 3, y + h - 16], fill=(255, 230, 150))
    # bat
    d.polygon([(x + w // 2 - 6, y + 8), (x + w // 2 + 6, y + 8),
               (x + w // 2 + 4, y + 34), (x + w // 2 - 4, y + 34)],
              fill=(220, 190, 130))
    d.rectangle([x + w // 2 - 2, y + 34, x + w // 2 + 2, y + 44],
                fill=(120, 80, 40))
    # ball
    d.ellipse([x + w // 2 + 26, y + 16, x + w // 2 + 36, y + 26], fill=RED)
    d.text((x + w - 62, y + 4), "0-0", font=F(SANS_B, 18), fill=WHITE)


# ------------------------- content data -------------------------

SCENES = [
    # num, region, tag, headline, body, source, art
    (1, "EAST ASIA", "OFFICIAL",
     "Kim ends Beijing visit, train rolls home",
     "Kim Jong Un leaves Beijing by armoured train via Tianjin after his "
     "first state visit to China in 44 years. Seoul expects him home in "
     "Pyongyang today.",
     "AP / KCNA / CSIS", art_train),
    (2, "EUROPE", "REPORTED",
     "Kyiv hit again: 10 dead in the capital",
     "Russian drones struck Kyiv on Wednesday: 10 killed in the city, 21 "
     "across Ukraine. The German embassy was damaged; an opera orchestra "
     "member was killed.",
     "Reuters, 2-3 Dec", art_kyiv),
    (3, "MIDDLE EAST", "OFFICIAL",
     "UN: war crimes in Lebanon, both sides",
     "A UN report finds reasonable grounds Israel committed war crimes and "
     "may have committed crimes against humanity; Hezbollah war crimes too. "
     "3,798 killed Mar-Jun, incl. 247 children.",
     "OHCHR / Reuters", art_lebanon),
    (4, "SPACE", "OFFICIAL",
     "Three rocks sweep past Earth today",
     "2026 WK1 (~23 m) passes at 5.3 Moon distances, 12:43 UTC; WY4 at 3.8, "
     "17:17 UTC; WA5 at 6.1, 22:44 UTC. Every one a predicted miss.",
     "NASA JPL CNEOS", art_asteroid),
    (5, "OCEANIA", "OFFICIAL",
     "Australia bakes: 40C in every state",
     "An extreme heatwave grips eastern NSW. Sydney hits 37C on Friday, "
     "Birdsville 46C, as a heat dome parks over the centre and El Nino builds.",
     "BoM / Weatherzone", art_heat),
    (6, "NORTH AMERICA", "REPORTED",
     "LA drowns, then the storm rolls east",
     "A record storm floods Southern California: 1 dead in Ventura County, "
     "215 homes evacuated, 85bn gallons of rain. Now Arizona and New Mexico "
     "face flash floods.",
     "Fox Weather / NWS", art_storm),
    (7, "SOUTH ASIA", "OFFICIAL",
     "India: 790 seats become 850",
     "The Lok Sabha passes the Delimitation Bill with 363 votes: parliament "
     "grows from 790 to 850 seats, with a 33% quota for women.",
     "Parliament / JagranJosh", art_india),
    (8, "NORTH AMERICA", "OFFICIAL",
     "Canada: AI-enabled breach steals data",
     "Data was stolen in an AI-enabled cyberattack on Canadian government "
     "networks: ~125,000 documents, ~4,600 people and groups hit. The export-"
     "permit system was breached 25 Nov.",
     "SecurityWeek / AP", art_cyber),
    (9, "NORTH AMERICA", "OFFICIAL",
     "Schumer keeps the gavel, 38-12",
     "Schumer beats Van Hollen in the first contested Democratic leadership "
     "vote in 30+ years and will be Senate majority leader when Democrats "
     "take the chamber in January.",
     "AP / USA Today", art_schumer),
    (10, "MIDDLE EAST", "REPORTED",
     "Eisenkot's path narrows overnight",
     "Eisenkot seals a pact with Bennett (bloc 48/120 seats) - then Bennett "
     "refuses a minority government relying on the Joint List. Deadline: 6 Dec.",
     "Reuters, 2 Dec", art_knesset),
    (11, "MIDDLE EAST", "OFFICIAL",
     "EU boards shadow-fleet tanker",
     "Operation ATALANTA boards the EU-sanctioned tanker Soufia 1 off Oman, "
     "its first flag check: flagless, 24 crew, 8 aliases, ~5.2M barrels of "
     "Russian and Iranian crude since 2021.",
     "EUNAVFOR / Naval News", art_tanker),
    (12, "GLOBAL", "REPORTED",
     "Race for UN chief: Espinosa quits",
     "Espinosa withdraws; Nusseibeh gains (8 encourage votes, 1 P5 opposed). "
     "Grynspan leads 11-4. Guterres steps down 31 Dec; 7 candidates remain.",
     "Reuters, 1 Dec", art_un),
    (13, "SOUTH ASIA", "REPORTED",
     "Draw in the second Test, 0-0",
     "India v New Zealand ends drawn; the two-match series finishes 0-0. "
     "KL Rahul is Player of the Series.",
     "JagranJosh", art_cricket),
]

TEXT_STORIES = [
    ("Witkoff & Kushner brief Senate", "First Senate briefing on Ukraine talks [AP]", "AP"),
    ("NATO: Russia struggling", "Ukraine retook 875 sq km, 37 towns [NATO]", "NATO"),
    ("Kharkiv bus station hit", "6 killed, 12 hurt in rush-hour strike [AP]", "AP"),
    ("German embassy damaged", "No injuries; UK envoy's home hit first [Reuters]", "Reuters"),
    ("MSF: 2 staff killed in Gaza", "27 Nov clinic strike; MSF toll now 17 [MSF]", "MSF"),
    ("Settlers torch West Bank church", "Israeli settlers set fire to churches [Press]", "Press"),
    ("Iran 'used Starlink' - WaPo", "Post: Iran used Starlink; SpaceX denies [WaPo]", "WaPo"),
    ("Trump: Syria can get US arms", "Trump declares Syria eligible for US aid [Press]", "Press"),
    ("Pakistan PM meets Putin", "Talks in Moscow on closer cooperation [Press]", "Press"),
    ("Vatican warns Holy Land flock", "Vatican warns Christian presence in danger [Press]", "Press"),
    ("Falklands drilling goes on", "Tribunal rejects Argentina's drilling bid [Press]", "Press"),
    ("Colombia: cartel man surrenders", "President: Jimmy Martinez surrendered [Press]", "Press"),
    ("Botswana: 41 elephants dead", "41 elephants die; lack of water suspected [Press]", "Press"),
    ("Taiwan: China patrols break rules", "Taipei protests patrols after island elections [Press]", "Press"),
    ("Yemen resists Houthi forts", "Residents oppose Houthi village fortifications [Press]", "Press"),
    ("Venezuela ex-chief: no immunity", "NY rejects immunity claims of ex-president [Press]", "Press"),
    ("Judge halts Hasan execution", "Federal judge halts firing-squad execution [Press]", "Press"),
    ("US air traffic 'is failing'", "Transport chief warns senators on air system [Press]", "Press"),
    ("UK welfare dept hit by AI attack", "AI attack disrupts welfare dept, PM says [NPR]", "NPR"),
    ("Sensex slides 852 points", "Sensex 83,630; Nifty 25,670 [JagranJosh]", "JagranJosh"),
    ("Tata feeds Air India 11,500 cr", "Rs 11,500 cr for Air India after big loss [JagranJosh]", "JagranJosh"),
    ("Brent tops $96", "Brent above $96 on Hormuz fears [JagranJosh]", "JagranJosh"),
    ("UNESCO lists Lithuanian Xmas", "Christmas Eve traditions join heritage list [UNESCO]", "UNESCO"),
    ("Sanctioned tankers dodge Batumi", "7 tankers listed Batumi, never entered waters [Press]", "Press"),
    ("Flames beat Red Wings 3-1", "Calgary ends road trip 2-3-0 in Detroit [Press]", "Press"),
    ("Hanuman Ansh tops Rs 450 cr", "Film grosses over Rs 450 crore worldwide [Press]", "Press"),
    ("PNG tycoon fined in China", "$625M project man fined for defaulted loans [Press]", "Press"),
    ("Paris slams NATO-exit pitch", "Minister hits Melenchon, Le Pen on NATO exit [Press]", "Press"),
    ("Australia: AI welfare chart row", "Machine-made welfare chart sparks outrage [Press]", "Press"),
    ("Palestine, Iraq talk ties", "Officials discuss enhancing relations [Press]", "Press"),
    ("Sumatra M5.5 quake, no tsunami", "5.5 quake off Sumatra on 2 Dec; no tsunami [Press]", "Press"),
]

NUMBERS = [
    ("44", "stories on this page"),
    ("10", "regions covered"),
    ("13", "stories drawn as scenes"),
    ("3", "asteroids pass Earth today"),
    ("5.3", "Moon distances - closest rock"),
    ("10 / 21", "killed in Kyiv / across Ukraine"),
    ("3,798", "killed in Lebanon, Mar-Jun"),
    ("125,000", "documents stolen in Canada breach"),
    ("363", "votes pass India's seat bill"),
    ("38-12", "Schumer beats Van Hollen"),
    ("48/120", "seats in Eisenkot's bloc"),
    ("46C", "forecast in Birdsville"),
    ("85bn", "gallons of rain in Ventura Co."),
    ("24", "crew aboard the Soufia 1"),
    ("41", "elephants dead in Botswana"),
]

DATE_CHECK = [
    ("Buffett dies at 96", "1 Dec - Berkshire statement"),
    ("Michael Caine dies at 93", "1 Dec - family statement"),
    ("Alaska M7.5 quake", "29 Nov - USGS"),
    ("Myanmar bus crash, 24 dead", "29 Nov - AP"),
    ("Mexico M6.8 quake", "30 Nov"),
    ("'Slopaganda' Word of the Year", "announced 30 Nov - OUP"),
    ("Spain's right wins 184/350", "30 Nov"),
    ("F1 Abu Dhabi GP finale", "6 Dec - not yet run"),
    ("Asteroid 2026 WZ4, 0.51 LD", "4 Dec - not yet"),
]

TIMELINE = [
    ("02:08", "Asteroid 2008 LG2 passes Earth (128 Moon dist.)"),
    ("03:01", "Asteroid 2013 XB10 passes (58 Moon dist.)"),
    ("07:44", "Asteroid 2007 YH passes (162 Moon dist.)"),
    ("09:01", "Asteroid 2018 VB1 passes (189 Moon dist.)"),
    ("12:43", "Asteroid 2026 WK1 closest: 5.3 Moon dist."),
    ("13:19", "Asteroid 2012 XM145 passes (25 Moon dist.)"),
    ("17:17", "Asteroid 2026 WY4 closest: 3.8 Moon dist."),
    ("22:44", "Asteroid 2026 WA5 closest: 6.1 Moon dist."),
]

TICKER = [
    "KIM ENDS BEIJING VISIT - TRAIN ROLLS HOME",
    "UN: WAR CRIMES IN LEBANON - BOTH SIDES",
    "KYIV HIT AGAIN - 10 DEAD IN CAPITAL",
]

# map pins: (lon, lat, number, dx, dy) - dx/dy nudge the label in px
PINS = [
    (116, 40, 1, 0, 0), (31, 50, 2, 0, 0), (6, 46, 3, 0, 0),
    (151, -34, 5, 0, 0), (-118, 34, 6, 0, 0),
    (77, 29, 7, 0, 0), (-75, 45, 8, 0, 0), (-77, 39, 9, 16, 8),
    (35, 32, 10, 0, 0), (60, 18, 11, 10, 14),
    (-74, 41, 12, 16, -10), (73, 19, 13, 24, 10),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76),
     (-80, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 26), (-85, 29), (-90, 21), (-95, 19), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-158, 58)],
    [(-80, 10), (-75, 5), (-70, 0), (-60, -5), (-50, -5), (-40, -10),
     (-35, -20), (-40, -30), (-50, -35), (-60, -40), (-65, -50), (-70, -55),
     (-75, -45), (-75, -30), (-80, -20), (-80, -10)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 15), (45, 10), (50, 5), (40, -5), (35, -15), (30, -25), (20, -35),
     (15, -30), (10, -20), (5, -5), (0, 5), (-10, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
     (15, 70), (5, 60), (5, 58), (-5, 50)],
    [(30, 62), (40, 68), (60, 70), (80, 73), (100, 77), (120, 76),
     (140, 72), (160, 70), (178, 66), (170, 60), (162, 55), (158, 50),
     (142, 45), (140, 40), (130, 35), (127, 35), (122, 30), (120, 25),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
     (80, 15), (75, 10), (72, 20), (65, 25), (60, 25), (55, 26), (50, 29),
     (48, 30), (42, 35), (35, 36), (30, 36), (28, 40)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (150, -25),
     (146, -19), (142, -15), (140, -17), (135, -15), (130, -12), (125, -14),
     (120, -20)],
]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 238), outline=INK,
                width=1)
    d.text((x + 5, y + 3), "WHERE IT HAPPENED - 13 SCENES PINNED",
           font=F(SANS_B, 10), fill=NAVY)

    def px(lon, lat):
        mx = x + 6 + (lon + 180) / 360.0 * (w - 12)
        my = y + 18 + (75 - lat) / 130.0 * (h - 24)
        return mx, my

    for cont in CONTINENTS:
        d.polygon([px(lo, la) for lo, la in cont], fill=(196, 188, 160),
                  outline=(120, 112, 92))
    for lon, lat, n, dx, dy in PINS:
        cx, cy = px(lon, lat)
        lx, ly = cx + dx, cy + dy
        if dx or dy:
            d.line([cx, cy, lx, ly], fill=RED, width=1)
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=RED)
        d.ellipse([lx - 8, ly - 8, lx + 8, ly + 8], fill=RED,
                  outline=WHITE, width=1)
        tw = d.textlength(str(n), font=f_pin)
        d.text((lx - tw / 2, ly - 6), str(n), font=f_pin, fill=WHITE)
    # space note
    d.text((x + w - 66, y + h - 16), "04 SPACE",
           font=F(SANS_B, 9), fill=NAVY)


def draw_sidebar(d, x, y, w, h, title, rows, row_h, num_w=86):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=1, fill=WHITE)
    d.rectangle([x, y, x + w, y + 18], fill=INK)
    d.text((x + 5, y + 3), title, font=F(SANS_B, 11), fill=WHITE)
    cy = y + 22
    for big, small in rows:
        d.text((x + 6, cy), big, font=F(SANS_B, 13), fill=RED)
        d.text((x + 6 + num_w, cy + 1), small, font=f_body_s, fill=INK)
        cy += row_h
        if cy > y + h - 4:
            break
    return cy


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((10, 2), "THE WORLD IN ONE PAGE", font=f_mast, fill=INK)
    d.text((W - 10 - d.textlength("THURSDAY 3 DECEMBER 2026", font=f_mast_sub),
            10), "THURSDAY 3 DECEMBER 2026", font=f_mast_sub, fill=RED)
    d.text((W - 10 - d.textlength("One day. One picture. Every story checked.",
                                  font=f_src), 30),
           "One day. One picture. Every story checked.", font=f_src,
           fill=GREY)
    d.rectangle([8, 56, W - 8, 59], fill=INK)
    # counts banner
    d.rectangle([8, 60, W - 8, 82], fill=NAVY)
    banner = ("44 STORIES  •  10 REGIONS  •  13 DRAWN SCENES  •  9 FIELDS  •  "
              "ALL SOURCES NAMED")
    d.text(((W - d.textlength(banner, font=f_banner)) / 2, 65), banner,
           font=f_banner, fill=WHITE)
    # ticker
    d.rectangle([8, 84, W - 8, 106], fill=(255, 255, 255), outline=INK,
                width=1)
    tick = "   ///   ".join(TICKER)
    d.text((10, 89), trunc(d, tick, f_tick, W - 20), font=f_tick, fill=RED)

    # ---- scene grid ----
    # rows: (y, h, [(x, w, scene_idx), ...])
    rows = [
        (112, 130, [(8, 332, 0), (348, 328, 1)]),
        (250, 130, [(8, 332, 2), (348, 328, 3)]),
        (388, 112, [(8, 216, 4), (232, 216, 5), (456, 220, 6)]),
        (508, 104, [(8, 216, 7), (232, 216, 8), (456, 220, 9)]),
        (620, 104, [(8, 216, 10), (232, 216, 11), (456, 220, 12)]),
    ]
    for y, h, cells in rows:
        for x, w, idx in cells:
            num, region, tag, head, body, src, art = SCENES[idx]
            scene_box(img, d, x, y, w, h, num, region, tag, head, body, src,
                      art)

    # ---- text stories: 3 columns ----
    ty0 = 732
    d.rectangle([8, ty0 - 6, 676, ty0 - 4], fill=INK)
    d.text((8, ty0), "THE REST OF THE DAY - 31 MORE STORIES",
           font=F(SANS_B, 11), fill=INK)
    col_x = [8, 232, 456]
    col_w = [216, 216, 220]
    cols = [TEXT_STORIES[i::3] for i in range(3)]
    for ci, stories in enumerate(cols):
        cy = ty0 + 18
        for j, (head, body, src) in enumerate(stories):
            n = ci + 1 + j * 3
            hl = trunc(d, "%d. %s" % (n + 13, head), F(SANS_B, 10),
                       col_w[ci] - 4)
            d.text((col_x[ci], cy), hl, font=F(SANS_B, 10), fill=INK)
            cy += 11
            bl = trunc(d, body, F(SANS, 8), col_w[ci] - 4)
            d.text((col_x[ci], cy), bl, font=F(SANS, 8), fill=(50, 50, 50))
            cy += 11

    # ---- right rail ----
    rx, rw = 684, 332
    draw_map(d, rx, 112, rw, 180)
    # numbers sidebar
    ny = 300
    d.rectangle([rx, ny, rx + rw, ny + 18], fill=INK)
    d.text((rx + 5, ny + 3), "THE DAY IN NUMBERS", font=F(SANS_B, 11),
           fill=WHITE)
    cy = ny + 22
    for big, small in NUMBERS:
        d.text((rx + 6, cy), big, font=F(SANS_B, 13), fill=RED)
        d.text((rx + 96, cy + 1), small, font=f_body_s, fill=INK)
        cy += 17
    # date check
    dy = cy + 6
    d.rectangle([rx, dy, rx + rw, dy + 18], fill=RED)
    d.text((rx + 5, dy + 3), "DATE CHECK - LEFT OUT ON PURPOSE",
           font=F(SANS_B, 11), fill=WHITE)
    cy = dy + 22
    for name, why in DATE_CHECK:
        d.text((rx + 6, cy), "x", font=F(SANS_B, 10), fill=RED)
        d.text((rx + 18, cy), trunc(d, name + " - " + why, f_body_s,
                                    rw - 24), font=f_body_s, fill=INK)
        cy += 15
    # timeline
    ty = cy + 6
    d.rectangle([rx, ty, rx + rw, ty + 18], fill=NAVY)
    d.text((rx + 5, ty + 3), "THE DAY IN UTC - ROCKS OVERHEAD",
           font=F(SANS_B, 11), fill=WHITE)
    cy = ty + 22
    for t, what in TIMELINE:
        d.text((rx + 6, cy), t, font=F(SANS_B, 10), fill=RED)
        d.text((rx + 52, cy), trunc(d, what, f_body_s, rw - 58), font=f_body_s,
               fill=INK)
        cy += 16
    d.text((rx + 6, cy + 2), "Kim due home in Pyongyang today; Kyiv air "
           "defences active again late Thursday.", font=f_src, fill=GREY)
    # by region
    ry = cy + 22
    d.rectangle([rx, ry, rx + rw, ry + 18], fill=INK)
    d.text((rx + 5, ry + 3), "BY REGION - 44 STORIES", font=F(SANS_B, 11),
           fill=WHITE)
    cy = ry + 21
    regions = [("Middle East", 10), ("Europe", 9), ("North America", 8),
               ("South Asia", 6), ("Oceania", 3), ("East Asia", 2),
               ("South America", 2), ("Space / Global", 2),
               ("Southeast Asia", 1), ("Africa", 1)]
    for i, (name, cnt) in enumerate(regions):
        cx = rx + 6 + (i % 2) * 166
        cyy = cy + (i // 2) * 14
        d.text((cx, cyy), "%d  %s" % (cnt, name), font=f_body_s, fill=INK)

    # footer
    d.rectangle([8, 1006, W - 8, 1008], fill=INK)
    d.text((8, 1010), "Sources on every story. Status: OFFICIAL / REPORTED / "
           "CLAIM. Full source list: SOURCES.md", font=f_src, fill=GREY)
    d.text((W - 8 - d.textlength("Drawn 3 Dec 2026 - make.fun news-image-20261203",
                                 font=f_src), 1010),
           "Drawn 3 Dec 2026 - make.fun news-image-20261203", font=f_src,
           fill=GREY)

    img = img.quantize(colors=160, method=Image.Quantize.MEDIANCUT)
    img.save(out, optimize=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
