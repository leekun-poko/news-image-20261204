"""Draw the one-image summary of Friday 4 December 2026 world news.

Layout, top to bottom: a navy masthead naming the day, a strip of
the day's big numbers, a region band with story counts, three large
scene cards for the lead stories, a world map with numbered pins
(plus a Europe / Middle East inset) beside six medium cards, then
every story as a compact sourced list item, and a footer with the
date-line strip and the checked-and-excluded box.

The map land comes from land_data.RINGS (Natural Earth 110m,
simplified and packed by the build script); everything else is
drawn with Pillow primitives in this file.
"""
from PIL import Image, ImageDraw, ImageFont

from day_data import BIG_NUMBERS, EXCLUDED, REGIONS, STORIES
from land_data import RINGS

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 32, 46)
MUTED = (96, 104, 112)
NAVY = (16, 36, 62)
GOLD = (201, 154, 39)
CARD = (255, 254, 249)
LINE = (203, 196, 178)

REGION_COLORS = {
    "EU": (37, 99, 235),
    "ME": (217, 119, 6),
    "AM": (5, 150, 105),
    "AP": (220, 38, 38),
    "AF": (124, 58, 237),
    "GL": (14, 116, 144),
}
REGION_LABELS = dict(REGIONS)
BY_NUM = {s[0]: s for s in STORIES}

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
_font_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(FONT_DIR + name, size)
    return _font_cache[key]


def serif(size):
    return font("LiberationSerif-Bold.ttf", size)


def bold(size):
    return font("LiberationSans-Bold.ttf", size)


def regular(size):
    return font("LiberationSans-Regular.ttf", size)


def italic(size):
    return font("LiberationSans-Italic.ttf", size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, fill, width, leading, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, fnt, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "...", font=fnt) > width:
            last = last[:-1]
        lines[-1] = last + "..."
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- scenes

def scene_kyiv(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(58, 66, 92))
    draw.rectangle((x0, y0, x1, y0 + 34), fill=(84, 74, 88))
    for bx, bw, bh in ((8, 52, 58), (70, 40, 44), (150, 58, 66), (222, 44, 50), (276, 40, 40)):
        draw.rectangle((x0 + bx, y1 - bh, x0 + bx + bw, y1), fill=(30, 34, 48))
        for wy in range(y1 - bh + 8, y1 - 8, 12):
            for wx in range(x0 + bx + 6, x0 + bx + bw - 8, 11):
                if (wx + wy) % 3:
                    draw.rectangle((wx, wy, wx + 4, wy + 5), fill=(240, 198, 92))
    draw.rectangle((x0 + 118, y1 - 46, x0 + 148, y1), fill=(196, 60, 44))
    for i in range(4):
        sx = x0 + 122 + i * 7
        sy = y1 - 52 - i * 11
        draw.ellipse((sx, sy, sx + 26 - i * 3, sy + 13), fill=(112, 112, 122))
    draw.polygon([(x0 + 250, y0 + 12), (x0 + 262, y0 + 30), (x0 + 238, y0 + 30)], fill=(226, 84, 60))
    draw.line((x0 + 250, y0 + 30, x0 + 214, y1 - 60), fill=(226, 140, 90), width=3)


def scene_elnino(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(24, 92, 140))
    for i in range(6):
        yy = y0 + 14 + i * 20
        draw.arc((x0 + 10, yy, x0 + 130, yy + 22), 0, 180, fill=(120, 190, 220), width=3)
        draw.arc((x0 + 170, yy, x0 + 300, yy + 22), 180, 360, fill=(120, 190, 220), width=3)
    draw.ellipse((x0 + 128, y0 + 22, x0 + 196, y0 + 90), fill=(240, 120, 50))
    draw.ellipse((x0 + 142, y0 + 36, x0 + 182, y0 + 76), fill=(248, 168, 74))
    draw.rectangle((x0 + 232, y0 + 18, x0 + 244, y1 - 16), outline=(255, 255, 255), width=3)
    draw.rectangle((x0 + 234, y1 - 58, x0 + 242, y1 - 18), fill=(232, 64, 44))
    draw.ellipse((x0 + 226, y1 - 34, x0 + 250, y1 - 10), fill=(232, 64, 44))
    draw.text((x0 + 256, y0 + 20), "+3C", font=bold(26), fill=(255, 255, 255))
    draw.text((x0 + 256, y0 + 52), "Pacific", font=bold(15), fill=(210, 232, 245))


def scene_gaza_rain(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(74, 88, 102))
    for i in range(26):
        rx = x0 + 8 + (i * 37) % (x1 - x0 - 16)
        ry = y0 + 6 + (i * 23) % 44
        draw.line((rx, ry, rx - 5, ry + 13), fill=(168, 205, 232), width=2)
    ground = y1 - 34
    for tx, tw, col in ((16, 74, (196, 178, 150)), (104, 64, (168, 158, 138)), (182, 78, (186, 170, 146)), (272, 52, (160, 150, 132))):
        draw.polygon([(x0 + tx, ground), (x0 + tx + tw // 2, ground - 30), (x0 + tx + tw, ground)], fill=col)
        draw.line((x0 + tx + tw // 2, ground - 30, x0 + tx + tw // 2, ground), fill=(90, 82, 70), width=2)
    draw.rectangle((x0, ground, x1, y1), fill=(52, 84, 110))
    for i in range(7):
        yy = ground + 6 + i * 4
        draw.arc((x0 + 12 + i * 44, yy, x0 + 44 + i * 44, yy + 8), 0, 180, fill=(140, 185, 215), width=2)


def scene_parliament(draw, box):
    x0, y0, x1, y1 = box
    h = y1 - y0
    base = y1 - 6
    draw.rectangle(box, fill=(238, 226, 198))
    draw.rectangle((x0 + 10, base - 4, x1 - 10, base), fill=(150, 118, 74))
    col_top = base - int(h * 0.52)
    for i in range(5):
        cx = x0 + 18 + i * 18
        draw.rectangle((cx, col_top + 8, cx + 7, base - 4), fill=(196, 164, 104))
    draw.rectangle((x0 + 10, col_top, x1 - 10, col_top + 8), fill=(150, 118, 74))
    mid = (x0 + x1) // 2
    draw.polygon([(x0 + 10, col_top), (mid, col_top - int(h * 0.22)), (x1 - 10, col_top)], fill=(172, 60, 44))
    dome_y = col_top - int(h * 0.22)
    draw.ellipse((mid - 8, dome_y - 10, mid + 8, dome_y + 4), fill=(240, 150, 60))
    draw.rectangle((x0 + 8, y0 + 5, x0 + 34, y0 + 17), fill=(240, 150, 60))
    draw.rectangle((x0 + 8, y0 + 17, x0 + 34, y0 + 24), fill=(250, 250, 250))
    draw.rectangle((x0 + 8, y0 + 24, x0 + 34, y0 + 36), fill=(60, 140, 70))


def scene_train(draw, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    draw.rectangle(box, fill=(40, 54, 84))
    draw.rectangle((x0, y1 - 26, x1, y1), fill=(226, 230, 236))
    draw.line((x0, y1 - 12, x1, y1 - 12), fill=(90, 96, 110), width=3)
    mid = x0 + w // 2
    draw.rectangle((x0 + 10, y1 - 62, mid, y1 - 26), fill=(38, 96, 62))
    draw.rectangle((mid, y1 - 56, x1 - 8, y1 - 26), fill=(52, 112, 76))
    for i in range(3):
        wx = x0 + 20 + i * 17
        draw.rectangle((wx, y1 - 54, wx + 10, y1 - 42), fill=(238, 226, 150))
    for i in range(2):
        wx = mid + 12 + i * 17
        draw.rectangle((wx, y1 - 48, wx + 10, y1 - 38), fill=(238, 226, 150))
    for i in range(5):
        cx = x0 + 18 + i * 22
        if cx + 12 < x1:
            draw.ellipse((cx, y1 - 30, cx + 12, y1 - 18), fill=(30, 30, 36))
    sx = x0 + w - 26
    draw.polygon([(sx, y0 + 8), (sx + 7, y0 + 22), (sx - 7, y0 + 22)], fill=(250, 250, 250))


def scene_missile(draw, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    draw.rectangle(box, fill=(32, 40, 66))
    for fx, fw, fh in ((0.06, 0.24, 0.62), (0.38, 0.2, 0.88), (0.64, 0.28, 0.5)):
        bx, bw = x0 + int(w * fx), int(w * fw)
        bh = int((y1 - y0) * fh)
        draw.rectangle((bx, y1 - bh, bx + bw, y1), fill=(18, 22, 38))
        for wy in range(y1 - bh + 6, y1 - 6, 11):
            draw.rectangle((bx + 5, wy, bx + 9, wy + 4), fill=(240, 198, 92))
    draw.arc((x0 + 8, y0 + 4, x0 + w - 10, y0 + 84), 300, 360, fill=(240, 170, 80), width=3)
    tipx, tipy = x0 + w - 22, y0 + 12
    draw.polygon([(tipx, tipy + 8), (tipx + 13, tipy), (tipx + 11, tipy + 15)], fill=(240, 120, 60))
    mx, my = x0 + w // 2 - 16, y0 + 20
    draw.ellipse((mx, my, mx + 22, my + 22), outline=(250, 220, 150), width=3)
    draw.ellipse((mx + 6, my + 6, mx + 16, my + 16), fill=(250, 220, 150))


def scene_chess(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(240, 234, 220))
    sq = 11
    for r in range(4):
        for c in range(4):
            if (r + c) % 2:
                draw.rectangle((x0 + 8 + c * sq, y0 + 10 + r * sq, x0 + 8 + (c + 1) * sq, y0 + 10 + (r + 1) * sq), fill=(120, 84, 50))
    draw.rectangle((x0 + 60, y0 + 16, x0 + 67, y0 + 50), fill=(30, 30, 36))
    draw.ellipse((x0 + 55, y0 + 8, x0 + 72, y0 + 20), fill=(30, 30, 36))
    draw.rectangle((x0 + 82, y0 + 24, x0 + 89, y0 + 50), fill=(245, 245, 245), outline=(30, 30, 36))
    draw.ellipse((x0 + 77, y0 + 16, x0 + 94, y0 + 28), fill=(245, 245, 245), outline=(30, 30, 36))
    draw.text((x0 + 58, y1 - 16), "1/2-1/2", font=bold(11), fill=INK)


SCENES = {1: scene_kyiv, 33: scene_elnino, 10: scene_gaza_rain,
          20: scene_parliament, 22: scene_train, 9: scene_missile, 35: scene_chess}


# ---------------------------------------------------------------- layout

def masthead(draw):
    draw.rectangle((0, 0, W, 66), fill=NAVY)
    draw.text((18, 12), "THE WORLD IN ONE DAY", font=serif(38), fill=(255, 255, 255))
    draw.text((1010, 10), "FRIDAY", font=bold(17), fill=GOLD, anchor="ra")
    draw.text((1010, 30), "4 DECEMBER 2026", font=bold(21), fill=(255, 255, 255), anchor="ra")
    draw.rectangle((0, 66, W, 88), fill=GOLD)
    draw.text((18, 71), "World news reported on Friday 4 December 2026 - 36 stories, 6 regions, every story sourced",
              font=bold(14), fill=NAVY)


def number_strip(draw):
    y0, y1 = 96, 150
    cell = (W - 24) // 6
    for i, (value, caption) in enumerate(BIG_NUMBERS):
        x = 12 + i * cell
        draw.rectangle((x, y0, x + cell - 6, y1), fill=CARD, outline=LINE)
        draw.text((x + 10, y0 + 4), value, font=serif(26), fill=NAVY)
        draw_wrapped(draw, (x + 10, y0 + 36), caption, regular(10), MUTED, cell - 22, 12, max_lines=1)


def region_band(draw):
    y0 = 158
    counts = {}
    for s in STORIES:
        counts[s[1]] = counts.get(s[1], 0) + 1
    x = 12
    draw.text((x, y0 + 3), "REGIONS:", font=bold(13), fill=INK)
    x += 74
    for key, label in REGIONS:
        text = "%s %d" % (label, counts[key])
        wdt = draw.textlength(text, font=bold(12)) + 18
        draw.rectangle((x, y0, x + wdt, y0 + 22), fill=REGION_COLORS[key])
        draw.text((x + 9, y0 + 4), text, font=bold(12), fill=(255, 255, 255))
        x += wdt + 8


def story_card(draw, box, num, scene_h):
    x0, y0, x1, y1 = box
    n, region, place, lon, lat, head, detail, src = BY_NUM[num]
    draw.rectangle(box, fill=CARD, outline=LINE)
    SCENES[num](draw, (x0 + 1, y0 + 1, x1 - 1, y0 + scene_h))
    draw.ellipse((x0 + 8, y0 + 8, x0 + 32, y0 + 32), fill=REGION_COLORS[region])
    draw.text((x0 + 20, y0 + 13), str(n), font=bold(13), fill=(255, 255, 255), anchor="ma")
    y = draw_wrapped(draw, (x0 + 10, y0 + scene_h + 7), head, bold(14), INK, x1 - x0 - 20, 17, max_lines=2)
    draw_wrapped(draw, (x0 + 10, y + 2), detail, regular(11), (52, 60, 70), x1 - x0 - 20, 13, max_lines=2)
    draw.text((x0 + 10, y1 - 15), place.upper() + "  ·  " + src, font=bold(10), fill=REGION_COLORS[region])


def decode_rings():
    rings = []
    for packed in RINGS:
        pts = []
        for i in range(0, len(packed), 4):
            gx = int(packed[i:i + 2], 36)
            gy = int(packed[i + 2:i + 4], 36)
            pts.append((gx / 2 - 180.0, 85.0 - gy / 2))
        rings.append(pts)
    return rings


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    px = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    py = y0 + (82.0 - lat) / 140.0 * (y1 - y0)
    return px, py


def draw_map(draw, rings):
    box = (12, 380, 606, 640)
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(196, 219, 233), outline=LINE)
    land = (238, 230, 205)
    edge = (170, 160, 132)
    for ring in rings:
        pts = [project(lon, lat, box) for lon, lat in ring]
        if len(pts) >= 3:
            draw.polygon(pts, fill=land, outline=edge)
    draw.text((x0 + 10, y0 + 6), "WHERE IT HAPPENED - pins carry the story numbers", font=bold(12), fill=NAVY)
    inset = (392, 512, 598, 632)
    draw.rectangle(inset, fill=(206, 226, 238), outline=NAVY, width=2)
    ix0, iy0, ix1, iy1 = inset

    def iproject(lon, lat):
        px = ix0 + (lon + 12.0) / 74.0 * (ix1 - ix0)
        py = iy0 + (68.0 - lat) / 56.0 * (iy1 - iy0)
        return px, py

    for ring in rings:
        pts = [iproject(lon, lat) for lon, lat in ring
               if -14 <= lon <= 64 and 10 <= lat <= 70]
        if len(pts) >= 3:
            draw.polygon(pts, fill=land, outline=edge)
    draw.rectangle((ix0 + 4, iy1 - 18, ix0 + 128, iy1 - 4), fill=(206, 226, 238))
    draw.text((ix0 + 7, iy1 - 16), "EUROPE + MIDDLE EAST", font=bold(10), fill=NAVY)
    for s in STORIES:
        n, region, place, lon, lat = s[0], s[1], s[2], s[3], s[4]
        px, py = project(lon, lat, box)
        r = 8
        draw.ellipse((px - r, py - r, px + r, py + r), fill=REGION_COLORS[region], outline=(255, 255, 255), width=1)
        draw.text((px, py - 6), str(n), font=bold(9), fill=(255, 255, 255), anchor="ma")
        if -12 <= lon <= 62 and 12 <= lat <= 68:
            qx, qy = iproject(lon, lat)
            r2 = 9
            draw.ellipse((qx - r2, qy - r2, qx + r2, qy + r2), fill=REGION_COLORS[region], outline=(255, 255, 255), width=1)
            draw.text((qx, qy - 6), str(n), font=bold(10), fill=(255, 255, 255), anchor="ma")
    return box


MEDIUM_SHORT = {
    20: "Parliament passed the delimitation and women's reservation bills, 177 votes to 65.",
    22: "Kim crossed the border by special train early on 4 Dec after a state visit to China.",
    9: "Four people were injured by debris after air defences intercepted a missile from Yemen.",
    35: "Champion Gukesh drew with Sindarov in Geneva, ending a two-game losing streak.",
}


def medium_cards(draw):
    x0, x1 = 618, 1012
    nums = [20, 22, 9, 35]
    y = 380
    for num in nums:
        box = (x0, y, x1, y + 61)
        n, region, place, lon, lat, head, detail, src = BY_NUM[num]
        draw.rectangle(box, fill=CARD, outline=LINE)
        SCENES[num](draw, (x0 + 1, y + 1, x0 + 118, y + 60))
        draw.ellipse((x0 + 5, y + 5, x0 + 25, y + 25), fill=REGION_COLORS[region])
        draw.text((x0 + 15, y + 9), str(n), font=bold(11), fill=(255, 255, 255), anchor="ma")
        yy = draw_wrapped(draw, (x0 + 126, y + 5), head, bold(12), INK, x1 - x0 - 134, 14, max_lines=2)
        draw_wrapped(draw, (x0 + 126, yy + 1), MEDIUM_SHORT[num], regular(10), MUTED, x1 - x0 - 134, 12, max_lines=2)
        y += 65


def story_list(draw):
    y0 = 648
    draw.text((12, y0), "ALL 36 STORIES - headline, what happened, source", font=bold(13), fill=NAVY)
    cols = [(12, 344), (356, 676), (688, 1012)]
    order = [s[0] for s in STORIES]
    per = 12
    for ci, (cx0, cx1) in enumerate(cols):
        y = y0 + 22
        for num in order[ci * per:(ci + 1) * per]:
            n, region, place, lon, lat, head, detail, src = BY_NUM[num]
            draw.ellipse((cx0, y + 1, cx0 + 15, y + 16), fill=REGION_COLORS[region])
            draw.text((cx0 + 7.5, y + 3), str(n), font=bold(8), fill=(255, 255, 255), anchor="ma")
            yy = draw_wrapped(draw, (cx0 + 20, y), head, bold(9), INK, cx1 - cx0 - 20, 11, max_lines=1)
            draw_wrapped(draw, (cx0 + 20, yy), detail + " (" + src + ")", regular(8), MUTED, cx1 - cx0 - 20, 10, max_lines=1)
            y += 21
    return y0 + 22 + per * 21


def footer(draw, top):
    y0 = top + 4
    draw.rectangle((12, y0, 1012, y0 + 38), fill=NAVY)
    draw.text((22, y0 + 4), "ONE DAY, EVERY TIME ZONE", font=bold(12), fill=GOLD)
    draw.text((22, y0 + 21),
              "4 Dec 2026 runs from Kiritimati (UTC+14) to Baker Island (UTC-12): dawn in Pyongyang, midday in Delhi, morning in Kyiv, small hours in New York.",
              font=regular(10), fill=(235, 240, 246))
    y1 = y0 + 44
    draw.rectangle((12, y1, 1012, 1018), fill=(238, 233, 220), outline=LINE)
    draw.text((22, y1 + 4), "CHECKED AND EXCLUDED - reported, but not counted as 4 December news:", font=bold(11), fill=INK)
    for i, item in enumerate(EXCLUDED):
        col_x = 22 if i < 2 else 520
        row_y = y1 + 21 + (i % 2) * 13
        draw.text((col_x, row_y), "- " + item, font=regular(10), fill=MUTED)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    number_strip(draw)
    region_band(draw)
    cards = [(12, 188, 344, 372), (356, 188, 676, 372), (688, 188, 1012, 372)]
    for box, num in zip(cards, (1, 33, 10)):
        story_card(draw, box, num, 96)
    rings = decode_rings()
    draw_map(draw, rings)
    medium_cards(draw)
    bottom = story_list(draw)
    footer(draw, bottom)
    return img


if __name__ == "__main__":
    build().save("entry.png")
