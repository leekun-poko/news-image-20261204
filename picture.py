"""Draw the one-image summary of Friday 4 December 2026 world news.

Layout, top to bottom: a navy masthead naming the day, a strip of
the day's big numbers, a region band with story counts, three large
scene cards for the lead stories (each with an article paragraph, a
WHY IT MATTERS line and a verification badge), ten smaller scene
cards in story order, then a bottom section with the remaining 23
stories as sourced briefs beside a world map whose pins emphasise
stories 1-13, and the checked-and-excluded box.

The map land comes from land_data.RINGS (Natural Earth 110m,
simplified and packed by the build script); everything else is
drawn with Pillow primitives in this file.
"""
from PIL import Image, ImageDraw, ImageFont

from day_data import BADGES, BIG_NUMBERS, EXCLUDED, PINS, REGIONS, STORIES, WHY
from land_data import RINGS

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 32, 46)
MUTED = (96, 104, 112)
NAVY = (16, 36, 62)
GOLD = (201, 154, 39)
CARD = (255, 254, 249)
LINE = (203, 196, 178)
SEA = (206, 226, 238)
LAND = (238, 231, 199)

REGION_COLORS = dict(REGIONS)
BY_NUM = {s[0]: s for s in STORIES}

FONT_DIR = "/usr/share/fonts/truetype/liberation/"


def bold(size):
    return ImageFont.truetype(FONT_DIR + "LiberationSans-Bold.ttf", size)


def serif(size):
    return ImageFont.truetype(FONT_DIR + "LiberationSerif-Bold.ttf", size)


def regular(size):
    return ImageFont.truetype(FONT_DIR + "LiberationSans-Regular.ttf", size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, font, fill, width, leading, max_lines=None):
    lines = wrap(draw, text, font, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "…", font=font) > width:
            last = last[:-1]
        lines[-1] = last + "…"
    y = xy[1]
    for line in lines:
        draw.text((xy[0], y), line, font=font, fill=fill)
        y += leading
    return y


def pin(draw, cx, cy, r, color, label=None, ring=None):
    if ring:
        draw.ellipse((cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2), fill=ring)
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)
    if label is not None:
        f = bold(max(7, int(r * 1.15)))
        tw = draw.textlength(str(label), font=f)
        draw.text((cx - tw / 2, cy - r * 0.72), str(label), font=f, fill=(255, 255, 255))


def project(lon, lat, box):
    x0, y0, x1, y1 = box
    return (x0 + (lon + 180) / 360 * (x1 - x0),
            y0 + (80 - lat) / 150 * (y1 - y0))


def _decode_rings():
    rings = []
    for packed in RINGS:
        pts = []
        for i in range(0, len(packed), 4):
            gx = int(packed[i:i + 2], 36)
            gy = int(packed[i + 2:i + 4], 36)
            pts.append((gx / 2 - 180.0, 85.0 - gy / 2))
        rings.append(pts)
    return rings


DECODED_RINGS = _decode_rings()


def draw_land(draw, box, lonlat_box=(-180, 82, 180, -58)):
    lo0, la1, lo1, la0 = lonlat_box
    x0, y0, x1, y1 = box

    def proj(lon, lat):
        return (x0 + (lon - lo0) / (lo1 - lo0) * (x1 - x0),
                y0 + (la1 - lat) / (la1 - la0) * (y1 - y0))

    for ring in DECODED_RINGS:
        pts = [proj(lon, lat) for lon, lat in ring
               if lo0 - 2 <= lon <= lo1 + 2 and la0 - 2 <= lat <= la1 + 2]
        if len(pts) >= 3:
            draw.polygon(pts, fill=LAND, outline=(170, 160, 132))
    return proj


# ------------------------------------------------------------------
# Scene painters.  Each takes (draw, x, y, w, h) and paints a scene
# specific to its story inside the box.
# ------------------------------------------------------------------

def scene_kyiv(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(58, 66, 84))
    bx, bw = x + w * 0.16, w * 0.62
    by = y + h * 0.30
    draw.rectangle((bx, by, bx + bw, y + h * 0.92), fill=(112, 122, 140))
    for r in range(3):
        for c in range(6):
            wx = bx + 8 + c * (bw - 14) / 6
            wy = by + 7 + r * (h * 0.18)
            draw.rectangle((wx, wy, wx + (bw - 14) / 6 - 5, wy + h * 0.13),
                           fill=(240, 205, 110) if (r + c) % 3 else (70, 80, 98))
    for i in range(3):  # smoke wisps
        sx = bx + bw * (0.25 + 0.2 * i)
        draw.ellipse((sx, y + h * (0.06 + 0.05 * i), sx + w * 0.13, y + h * (0.24 + 0.05 * i)),
                     fill=(150, 152, 158))
    dx, dy = bx + bw * 0.62, by + h * 0.20  # one shattered window
    draw.rectangle((dx, dy, dx + (bw - 14) / 6 - 5, dy + h * 0.13), fill=(40, 44, 54))
    draw.line((dx, dy, dx + (bw - 14) / 6 - 5, dy + h * 0.13), fill=(190, 196, 205), width=1)
    draw.line((dx + (bw - 14) / 6 - 5, dy, dx, dy + h * 0.13), fill=(190, 196, 205), width=1)
    draw.rectangle((x, y + h * 0.93, x + w, y + h), fill=(44, 48, 58))
    px = x + w * 0.845  # Ukrainian flag
    draw.line((px, y + h * 0.16, px, y + h * 0.78), fill=(230, 230, 230), width=2)
    draw.rectangle((px + 2, y + h * 0.16, px + w * 0.115, y + h * 0.30), fill=(38, 92, 171))
    draw.rectangle((px + 2, y + h * 0.30, px + w * 0.115, y + h * 0.44), fill=(247, 209, 22))
    for i in range(7):  # candles of mourning along the front
        cx = x + w * (0.10 + 0.115 * i)
        cy = y + h * 0.90
        draw.rectangle((cx - 2, cy - h * 0.10, cx + 2, cy), fill=(245, 242, 235))
        draw.ellipse((cx - 2.5, cy - h * 0.20, cx + 2.5, cy - h * 0.10), fill=(255, 166, 48))


def scene_sudan(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(243, 205, 130))
    draw.ellipse((x + w * 0.78, y + h * 0.08, x + w * 0.95, y + h * 0.38), fill=(255, 176, 66))
    draw.rectangle((x, y + h * 0.78, x + w, y + h), fill=(214, 164, 96))
    for i, fx in enumerate((0.14, 0.36, 0.58)):  # grain sacks
        sx, sy = x + w * fx, y + h * 0.50
        draw.rounded_rectangle((sx, sy, sx + w * 0.17, y + h * 0.80), 6, fill=(196, 154, 92))
        draw.polygon(((sx + 3, sy), (sx + w * 0.17 - 3, sy), (sx + w * 0.085, sy - h * 0.09)),
                     fill=(176, 134, 76))
        draw.line((sx + 3, sy + h * 0.14, sx + w * 0.17 - 3, sy + h * 0.14), fill=(160, 120, 66), width=2)
    draw.ellipse((x + w * 0.76, y + h * 0.70, x + w * 0.94, y + h * 0.82), fill=(150, 96, 52))
    draw.ellipse((x + w * 0.785, y + h * 0.715, x + w * 0.915, y + h * 0.775), fill=(232, 196, 130))
    for fx in (0.045, 0.085):  # two figures carrying a sack between them
        hx = x + w * fx
        draw.ellipse((hx - 3, y + h * 0.56, hx + 3, y + h * 0.65), fill=(70, 52, 34))
        draw.line((hx, y + h * 0.65, hx, y + h * 0.80), fill=(70, 52, 34), width=3)
    draw.rounded_rectangle((x + w * 0.055, y + h * 0.60, x + w * 0.115, y + h * 0.70), 3, fill=(176, 134, 76))
    bx, by = x + w * 0.80, y + h * 0.52  # UN-blue flag
    draw.line((bx, by - h * 0.18, bx, y + h * 0.82), fill=(90, 70, 40), width=2)
    draw.rectangle((bx + 2, by - h * 0.18, bx + w * 0.15, by + h * 0.06), fill=(91, 155, 213))
    draw.ellipse((bx + w * 0.045, by - h * 0.13, bx + w * 0.105, by + h * 0.01), outline=(255, 255, 255), width=2)


def scene_elnino(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(39, 106, 160))
    for i in range(3):  # heat shimmer above the water
        hx = x + w * (0.30 + 0.14 * i)
        draw.arc((hx, y + h * 0.30, hx + w * 0.09, y + h * 0.48), 270, 90, fill=(255, 170, 80), width=2)
        draw.arc((hx + w * 0.03, y + h * 0.30, hx + w * 0.12, y + h * 0.48), 90, 270, fill=(255, 170, 80), width=2)
    for r in range(3):
        for c in range(7):
            cx = x + (c + (r % 2) * 0.5) * w / 6.5
            cy = y + h * (0.52 + 0.15 * r)
            draw.arc((cx - w * 0.07, cy - h * 0.10, cx + w * 0.07, cy + h * 0.10),
                     180, 360, fill=(160, 205, 235), width=2)
    tx = x + w * 0.76  # thermometer
    draw.rounded_rectangle((tx, y + h * 0.10, tx + w * 0.055, y + h * 0.72), 6, fill=(245, 245, 245))
    draw.rectangle((tx + 2, y + h * 0.16, tx + w * 0.055 - 2, y + h * 0.66), fill=(226, 62, 44))
    draw.ellipse((tx - w * 0.028, y + h * 0.62, tx + w * 0.083, y + h * 0.86), fill=(226, 62, 44))
    f = bold(int(h * 0.30))
    draw.text((x + w * 0.06, y + h * 0.12), "+3°", font=f, fill=(255, 214, 120))


def scene_riyadh(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(30, 42, 68))
    for i, bh in enumerate((0.34, 0.5, 0.42, 0.58, 0.38, 0.47)):
        bx = x + w * (0.04 + 0.155 * i)
        draw.rectangle((bx, y + h * (1 - bh), bx + w * 0.12, y + h), fill=(16, 24, 40))
        for wy in range(3):
            draw.rectangle((bx + 4, y + h * (1 - bh) + 5 + wy * h * 0.11,
                            bx + 8, y + h * (1 - bh) + 9 + wy * h * 0.11), fill=(250, 214, 110))
    mx, my = x + w * 0.70, y + h * 0.30  # interception burst
    for dx, dy in ((-14, 0), (14, 0), (0, -12), (0, 12), (-10, -9), (10, -9), (-10, 9), (10, 9)):
        draw.line((mx, my, mx + dx * w / 190, my + dy * h / 90), fill=(255, 190, 70), width=2)
    draw.ellipse((mx - 5, my - 5, mx + 5, my + 5), fill=(255, 226, 140))
    pts = [(x + w * 0.30, y + h * 0.86), (x + w * 0.48, y + h * 0.55), (x + w * 0.66, y + h * 0.34)]
    draw.line(pts, fill=(255, 120, 90), width=2)
    draw.polygon(((x + w * 0.28, y + h * 0.92), (x + w * 0.34, y + h * 0.80), (x + w * 0.40, y + h * 0.90)),
                 fill=(255, 120, 90))


def scene_parliament(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(233, 226, 205))
    cx = x + w / 2
    draw.polygon(((cx - w * 0.30, y + h * 0.34), (cx + w * 0.30, y + h * 0.34), (cx, y + h * 0.12)),
                 fill=(178, 148, 92))
    draw.arc((cx - w * 0.10, y + h * 0.02, cx + w * 0.10, y + h * 0.30), 180, 360, fill=(150, 122, 70), width=3)
    for i in range(6):
        px = x + w * (0.14 + 0.144 * i)
        draw.rectangle((px, y + h * 0.36, px + w * 0.055, y + h * 0.80), fill=(206, 188, 148))
    draw.rectangle((x + w * 0.08, y + h * 0.80, x + w * 0.92, y + h * 0.88), fill=(178, 148, 92))
    draw.rectangle((cx - w * 0.055, y + h * 0.13, cx + w * 0.055, y + h * 0.235), fill=(240, 130, 40))
    draw.rectangle((cx - w * 0.055, y + h * 0.235, cx + w * 0.055, y + h * 0.34), fill=(24, 140, 74))


def scene_train(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(196, 220, 240))
    sx, sy = x + w * 0.30, y + h * 0.06  # destination board
    draw.rectangle((sx, sy, sx + w * 0.52, sy + h * 0.24), fill=(20, 32, 46))
    draw.text((sx + 8, sy + h * 0.045), "TO PYONGYANG →", font=bold(int(h * 0.15)), fill=(255, 214, 90))
    draw.line((sx + w * 0.10, sy + h * 0.24, sx + w * 0.10, y + h * 0.42), fill=(90, 90, 90), width=2)
    draw.line((sx + w * 0.42, sy + h * 0.24, sx + w * 0.42, y + h * 0.42), fill=(90, 90, 90), width=2)
    ty = y + h * 0.46
    draw.rectangle((x + w * 0.05, ty, x + w * 0.30, ty + h * 0.30), fill=(38, 92, 66))
    for i in range(3):
        cx = x + w * (0.33 + 0.21 * i)
        draw.rectangle((cx, ty + h * 0.03, cx + w * 0.19, ty + h * 0.30), fill=(52, 110, 82))
        for k in range(3):
            draw.rectangle((cx + 6 + k * w * 0.055, ty + h * 0.09, cx + w * 0.045 + k * w * 0.055, ty + h * 0.19),
                           fill=(225, 240, 248))
    draw.rectangle((x + w * 0.065, ty + h * 0.07, x + w * 0.115, ty + h * 0.19), fill=(216, 40, 40))
    draw.line((x, y + h * 0.82, x + w, y + h * 0.82), fill=(90, 90, 90), width=3)
    for i in range(9):
        draw.line((x + w * (0.05 + 0.11 * i), y + h * 0.82, x + w * (0.03 + 0.11 * i), y + h * 0.90),
                  fill=(120, 100, 80), width=2)


def scene_tents(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(120, 138, 156))
    for i in range(14):  # rain
        rx = x + w * (0.04 + 0.068 * i)
        draw.line((rx, y + h * 0.05, rx - w * 0.02, y + h * 0.30), fill=(200, 220, 238), width=2)
    for i, fx in enumerate((0.06, 0.38, 0.68)):
        tx, ty = x + w * fx, y + h * 0.52
        tw = w * 0.27
        draw.polygon(((tx, y + h * 0.86), (tx + tw / 2, ty), (tx + tw, y + h * 0.86)),
                     fill=(232, 228, 218) if i != 1 else (198, 205, 214))
        draw.polygon(((tx + tw * 0.38, y + h * 0.86), (tx + tw / 2, ty + h * 0.16), (tx + tw * 0.62, y + h * 0.86)),
                     fill=(90, 96, 104))
    draw.rectangle((x, y + h * 0.86, x + w, y + h), fill=(86, 108, 128))
    for i in range(4):
        draw.ellipse((x + w * (0.08 + 0.24 * i), y + h * 0.885, x + w * (0.24 + 0.24 * i), y + h * 0.95),
                     fill=(140, 175, 205))


def scene_launcher(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(206, 219, 233))
    gy = y + h * 0.80
    draw.rectangle((x, gy, x + w, y + h), fill=(148, 156, 140))
    tx, ty = x + w * 0.14, gy - h * 0.16  # launcher truck
    draw.rectangle((tx, ty, tx + w * 0.52, ty + h * 0.16), fill=(84, 96, 74))
    draw.rectangle((tx + w * 0.44, ty - h * 0.10, tx + w * 0.54, ty + h * 0.02), fill=(70, 82, 62))
    for i in range(3):
        wx = tx + w * (0.08 + 0.19 * i)
        draw.ellipse((wx, gy - h * 0.07, wx + w * 0.10, gy + h * 0.05), fill=(30, 32, 30))
    for i in range(3):  # missile tubes, angled up
        ox = tx + w * (0.06 + 0.13 * i)
        draw.line((ox, ty - h * 0.02, ox + w * 0.15, ty - h * 0.44), fill=(60, 68, 56), width=int(h * 0.09))
        draw.polygon(((ox + w * 0.15, ty - h * 0.44), (ox + w * 0.185, ty - h * 0.36), (ox + w * 0.125, ty - h * 0.33)),
                     fill=(178, 52, 40))
    fx = x + w * 0.80  # Ukrainian flag
    draw.line((fx, y + h * 0.14, fx, gy), fill=(80, 80, 80), width=2)
    draw.rectangle((fx + 2, y + h * 0.14, fx + w * 0.13, y + h * 0.26), fill=(38, 92, 171))
    draw.rectangle((fx + 2, y + h * 0.26, fx + w * 0.13, y + h * 0.38), fill=(247, 209, 22))
    draw.polygon(((x + w * 0.60, y + h * 0.20), (x + w * 0.68, y + h * 0.26), (x + w * 0.60, y + h * 0.32)),
                 fill=(178, 52, 40))


def scene_bitcoin(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(24, 28, 38))
    pts = [(x + w * 0.05, y + h * 0.22), (x + w * 0.28, y + h * 0.34), (x + w * 0.48, y + h * 0.30),
           (x + w * 0.68, y + h * 0.55), (x + w * 0.88, y + h * 0.78)]
    draw.line(pts, fill=(240, 84, 60), width=3)
    draw.polygon(((x + w * 0.88, y + h * 0.78), (x + w * 0.815, y + h * 0.75), (x + w * 0.86, y + h * 0.66)),
                 fill=(240, 84, 60))
    cx, cy, r = x + w * 0.24, y + h * 0.68, h * 0.24
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(247, 147, 26))
    f = bold(int(r * 1.15))
    tw = draw.textlength("B", font=f)
    draw.text((cx - tw / 2, cy - r * 0.58), "B", font=f, fill=(255, 255, 255))
    draw.text((x + w * 0.52, y + h * 0.10), "2Y LOW", font=bold(int(h * 0.17)), fill=(240, 120, 100))


def scene_music(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(88, 44, 128))
    cx, cy, r = x + w * 0.24, y + h * 0.52, h * 0.30
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255), width=3)
    draw.polygon(((cx - r * 0.35, cy - r * 0.5), (cx - r * 0.35, cy + r * 0.5), (cx + r * 0.55, cy)),
                 fill=(255, 255, 255))
    for i, (nx, ny) in enumerate(((0.58, 0.30), (0.74, 0.52), (0.64, 0.72))):
        ex, ey = x + w * nx, y + h * ny
        draw.ellipse((ex - 6, ey - 4, ex + 6, ey + 5), fill=(255, 205, 80))
        draw.line((ex + 6, ey - 3, ex + 6, ey - h * 0.20), fill=(255, 205, 80), width=2)
        draw.line((ex + 6, ey - h * 0.20, ex + 15, ey - h * 0.16), fill=(255, 205, 80), width=2)
    draw.text((x + w * 0.50, y + h * 0.72), "19.5bn", font=bold(int(h * 0.20)), fill=(255, 235, 170))


def scene_chess(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(238, 232, 216))
    bx, by, bw, bh = x + w * 0.06, y + h * 0.14, w * 0.50, h * 0.72
    cell_w, cell_h = bw / 4, bh / 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2:
                draw.rectangle((bx + c * cell_w, by + r * cell_h, bx + (c + 1) * cell_w,
                                by + (r + 1) * cell_h), fill=(120, 88, 56))
    draw.rectangle((bx, by, bx + bw, by + bh), outline=(90, 70, 44), width=2)
    kx, ky = x + w * 0.68, y + h * 0.80  # king
    draw.rectangle((kx - 3, ky - h * 0.52, kx + 3, ky - h * 0.40), fill=(30, 30, 34))
    draw.line((kx - 7, ky - h * 0.46, kx + 7, ky - h * 0.46), fill=(30, 30, 34), width=3)
    draw.polygon(((kx - w * 0.07, ky), (kx + w * 0.07, ky), (kx + w * 0.035, ky - h * 0.40),
                  (kx - w * 0.035, ky - h * 0.40)), fill=(30, 30, 34))
    qx = x + w * 0.86  # queen
    draw.polygon(((qx - w * 0.06, ky), (qx + w * 0.06, ky), (qx + w * 0.03, ky - h * 0.34),
                  (qx - w * 0.03, ky - h * 0.34)), fill=(240, 238, 230))
    for dx in (-0.03, 0.0, 0.03):
        draw.ellipse((qx + w * dx - 3, ky - h * 0.44, qx + w * dx + 3, ky - h * 0.36), fill=(240, 238, 230))


def scene_lab(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(224, 234, 244))
    bx, by, bw = x + w * 0.08, y + h * 0.22, w * 0.44
    draw.rectangle((bx, by, bx + bw, y + h * 0.88), fill=(120, 148, 178))
    for r in range(3):
        for c in range(3):
            draw.rectangle((bx + 6 + c * bw / 3.4, by + 6 + r * h * 0.20,
                            bx + bw / 3.4 - 2 + c * bw / 3.4, by + h * 0.16 + r * h * 0.20),
                           fill=(210, 232, 248))
    hx, hy = x + w * 0.70, y + h * 0.46  # robot head
    draw.rounded_rectangle((hx - w * 0.11, hy - h * 0.24, hx + w * 0.11, hy + h * 0.20), 8,
                           fill=(245, 247, 250), outline=(90, 110, 130), width=2)
    draw.ellipse((hx - w * 0.055, hy - h * 0.10, hx - w * 0.015, hy - h * 0.01), fill=(30, 110, 180))
    draw.ellipse((hx + w * 0.015, hy - h * 0.10, hx + w * 0.055, hy - h * 0.01), fill=(30, 110, 180))
    draw.line((hx, hy - h * 0.24, hx, hy - h * 0.36), fill=(90, 110, 130), width=2)
    draw.ellipse((hx - 3, hy - h * 0.42, hx + 3, hy - h * 0.35), fill=(226, 62, 44))
    draw.line((hx - w * 0.06, hy + h * 0.10, hx + w * 0.06, hy + h * 0.10), fill=(90, 110, 130), width=2)
    draw.rectangle((x + w * 0.60, y + h * 0.80, x + w * 0.92, y + h * 0.88), fill=(240, 130, 40))
    draw.rectangle((x + w * 0.60, y + h * 0.88, x + w * 0.92, y + h * 0.96), fill=(24, 140, 74))


def scene_vatican(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=(232, 224, 206))
    cx = x + w * 0.34
    draw.rectangle((cx - w * 0.20, y + h * 0.52, cx + w * 0.20, y + h * 0.90), fill=(196, 182, 152))
    draw.pieslice((cx - w * 0.17, y + h * 0.10, cx + w * 0.17, y + h * 0.62), 180, 360, fill=(168, 152, 122))
    draw.rectangle((cx - 2, y + h * 0.04, cx + 2, y + h * 0.16), fill=(120, 104, 76))
    draw.line((cx - 6, y + h * 0.08, cx + 6, y + h * 0.08), fill=(120, 104, 76), width=2)
    for i in range(4):
        px = cx - w * 0.16 + i * w * 0.085
        draw.rectangle((px, y + h * 0.56, px + w * 0.035, y + h * 0.86), fill=(226, 216, 192))
    sx, sy = x + w * 0.62, y + h * 0.30  # report document with seal
    draw.rectangle((sx, sy, sx + w * 0.30, sy + h * 0.52), fill=(252, 250, 244), outline=(150, 140, 118))
    for i in range(4):
        draw.line((sx + 8, sy + 10 + i * h * 0.10, sx + w * 0.30 - 8, sy + 10 + i * h * 0.10),
                  fill=(170, 164, 150), width=2)
    draw.ellipse((sx + w * 0.17, sy + h * 0.34, sx + w * 0.27, sy + h * 0.50), fill=(178, 52, 40))


SCENES = {
    1: scene_kyiv, 2: scene_sudan, 3: scene_elnino, 4: scene_riyadh,
    5: scene_parliament, 6: scene_train, 7: scene_tents, 8: scene_launcher,
    9: scene_bitcoin, 10: scene_music, 11: scene_chess, 12: scene_lab,
    13: scene_vatican,
}

SCENE_TAGS = {
    1: "KYIV", 2: "SUDAN", 3: "THE PACIFIC", 4: "RIYADH", 5: "NEW DELHI",
    6: "DAWN RETURN", 7: "GAZA", 8: "BERLIN → KYIV", 9: "MARKETS",
    10: "STREAMING", 11: "GENEVA", 12: "INDIA", 13: "THE VATICAN",
}

BADGE_COLORS = {
    "CONFIRMED": (22, 138, 90), "OFFICIAL": (16, 36, 62),
    "REPORTED": (176, 110, 20), "DATA": (13, 148, 136),
}


# ------------------------------------------------------------------
# Layout
# ------------------------------------------------------------------

def badge_pill(draw, x, y, text):
    f = bold(9)
    tw = draw.textlength(text, font=f)
    draw.rounded_rectangle((x, y, x + tw + 12, y + 15), 4, fill=BADGE_COLORS[text])
    draw.text((x + 6, y + 2), text, font=f, fill=(255, 255, 255))
    return x + tw + 12


def number_disc(draw, cx, cy, r, num, color):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=color)
    f = bold(int(r * 1.05))
    tw = draw.textlength(str(num), font=f)
    draw.text((cx - tw / 2, cy - r * 0.55), str(num), font=f, fill=(255, 255, 255))


def scene_block(draw, num, x, y, w, h):
    SCENES[num](draw, x, y, w, h)
    color = REGION_COLORS[BY_NUM[num][1]]
    number_disc(draw, x + 15, y + 15, 12, num, color)
    tag = SCENE_TAGS[num]
    f = bold(9)
    tw = draw.textlength(tag, font=f)
    draw.rectangle((x + w - tw - 14, y + h - 17, x + w, y + h), fill=(16, 36, 62))
    draw.text((x + w - tw - 7, y + h - 14), tag, font=f, fill=(255, 226, 150))


def header(draw):
    # The masthead of the first version, restored as it was: a navy
    # title band with the serif title, the date at the right, and a
    # gold band under it; the body of the page stays on white.
    draw.rectangle((0, 0, W, 66), fill=NAVY)
    draw.text((18, 12), "THE WORLD IN ONE DAY", font=serif(38), fill=(255, 255, 255))
    draw.text((1010, 10), "FRIDAY", font=bold(17), fill=GOLD, anchor="ra")
    draw.text((1010, 30), "4 DECEMBER 2026", font=bold(21), fill=(255, 255, 255), anchor="ra")
    draw.rectangle((0, 66, W, 88), fill=GOLD)
    draw.text((18, 71), "World news reported on Friday 4 December 2026 - 36 stories, 6 regions, every story sourced",
              font=bold(14), fill=NAVY)


def numbers_strip(draw):
    y0, y1 = 88, 130
    draw.rectangle((0, y0, W, y1), fill=(255, 254, 249))
    draw.line((0, y1, W, y1), fill=LINE, width=2)
    draw.text((14, y0 + 14), "THE DAY\nIN NUMBERS", font=bold(10), fill=NAVY)
    cell_w = (W - 110) / 6
    for i, (num, cap) in enumerate(BIG_NUMBERS):
        x = 104 + i * cell_w
        if i:
            draw.line((x - 8, y0 + 7, x - 8, y1 - 7), fill=LINE)
        draw.text((x, y0 + 4), num, font=bold(23), fill=NAVY)
        draw_wrapped(draw, (x, y0 + 30), cap, regular(8), MUTED, cell_w - 14, 10, max_lines=1)


def region_band(draw):
    y0, y1 = 130, 153
    counts = {}
    for s in STORIES:
        counts[s[1]] = counts.get(s[1], 0) + 1
    total = sum(counts.values())
    x = 0
    for name, color in REGIONS:
        wseg = (counts[name] / total) * W
        draw.rectangle((x, y0, x + wseg, y1), fill=color)
        label = "%s %d" % (name, counts[name])
        f = bold(10)
        if draw.textlength(label, font=f) < wseg - 8:
            draw.text((x + (wseg - draw.textlength(label, font=f)) / 2, y0 + 6),
                      label, font=f, fill=(255, 255, 255))
        x += wseg


def lead_card(draw, num, x, y, w, h):
    s = BY_NUM[num]
    _, region, head, detail, src = s
    draw.rectangle((x, y, x + w, y + h), fill=CARD, outline=LINE, width=1)
    scene_block(draw, num, x + 1, y + 1, w - 2, 100)
    cy = y + 108
    draw.text((x + 10, cy), region, font=bold(10), fill=REGION_COLORS[region])
    badge_pill(draw, x + w - 10 - (draw.textlength(BADGES[num], font=bold(9)) + 12), cy - 2, BADGES[num])
    cy += 16
    cy = draw_wrapped(draw, (x + 10, cy), head, bold(16), INK, w - 20, 20, max_lines=2)
    cy += 3
    cy = draw_wrapped(draw, (x + 10, cy), detail, regular(11), (52, 60, 70), w - 20, 14, max_lines=5)
    cy += 4
    wy = draw_wrapped(draw, (x + 10, cy), "WHY IT MATTERS  " + WHY[num], bold(10), NAVY, w - 20, 13, max_lines=2)
    draw.text((x + 10, y + h - 16), src.upper(), font=regular(9), fill=MUTED)


def small_card(draw, num, x, y, w, h):
    s = BY_NUM[num]
    _, region, head, detail, src = s
    draw.rectangle((x, y, x + w, y + h), fill=CARD, outline=LINE, width=1)
    scene_block(draw, num, x + 1, y + 1, w - 2, 50)
    cy = y + 55
    cy = draw_wrapped(draw, (x + 7, cy), head, bold(11), INK, w - 14, 13, max_lines=2)
    cy += 2
    cy = draw_wrapped(draw, (x + 7, cy), detail, regular(9), (52, 60, 70), w - 14, 12, max_lines=4)
    badge_pill(draw, x + 7, y + h - 19, BADGES[num])
    sf = regular(8)
    draw.text((x + w - 7 - draw.textlength(src.upper(), font=sf), y + h - 17),
              src.upper(), font=sf, fill=MUTED)


def briefs(draw, x, y, w):
    draw.text((x, y), "ALSO ON FRIDAY 4 DECEMBER — 23 MORE SOURCED BRIEFS",
              font=bold(12), fill=NAVY)
    draw.line((x, y + 18, x + w, y + 18), fill=GOLD, width=2)
    items = [s for s in STORIES if s[0] >= 14]
    col_w = w / 2
    for idx, s in enumerate(items):
        num, region, head, detail, src = s
        col, row = divmod(idx, 12)
        bx = x + col * col_w
        by = y + 24 + row * 16
        color = REGION_COLORS[region]
        draw.rectangle((bx, by + 2, bx + 3, by + 12), fill=color)
        label = "%d  %s" % (num, head)
        f = bold(9)
        maxw = col_w - 12
        while label and draw.textlength(label, font=f) > maxw:
            label = label[:-1]
        draw.text((bx + 7, by), label, font=f, fill=INK)


# Display-only nudges (pixels) so the dense Europe / Middle East
# cluster stays legible on the small map; the underlying lon/lat in
# day_data.PINS was re-checked story by story against each place.
PIN_NUDGE = {
    1: (7, -5), 8: (-8, -7), 11: (-10, 2), 13: (-5, 10), 14: (-12, -10),
    15: (-3, -14), 16: (5, -12), 17: (-15, 3), 19: (11, -9), 36: (13, 5),
    30: (17, 11), 20: (-9, 11), 21: (11, -7), 22: (17, 3), 4: (15, -3),
    35: (9, 9), 25: (13, -9), 5: (17, -11), 12: (-2, 5),
}


def world_map(draw, x, y, w, h):
    draw.rectangle((x, y, x + w, y + h), fill=SEA, outline=LINE)
    draw.text((x + 8, y + 5), "WHERE IT HAPPENED", font=bold(11), fill=NAVY)
    draw.text((x + w - 8 - draw.textlength("PINS 1–13 ENLARGED", font=bold(8)), y + 7),
              "PINS 1–13 ENLARGED", font=bold(8), fill=MUTED)
    box = (x + 6, y + 22, x + w - 6, y + h - 6)
    proj = draw_land(draw, box)
    # Brief pins first, scene pins on top, so no brief dot can ever
    # cover a numbered disc in the dense cluster.
    for num in list(range(14, 37)) + list(range(1, 14)):
        lon, lat = PINS[num]
        px, py = proj(lon, lat)
        dx, dy = PIN_NUDGE.get(num, (0, 0))
        px, py = px + dx, py + dy
        color = REGION_COLORS[BY_NUM[num][1]]
        if num <= 13:
            pin(draw, px, py, 8, color, num, ring=GOLD)
        else:
            draw.ellipse((px - 3, py - 3, px + 3, py + 3), fill=color)


def excluded_box(draw, x, y, w):
    draw.text((x, y), "DATE CHECK — CHECKED AND LEFT OUT", font=bold(10), fill=(150, 40, 34))
    cy = y + 15
    for name, why in EXCLUDED:
        line = "• " + name + " — " + why
        f = bold(8)
        while line and draw.textlength(line, font=f) > w:
            line = line[:-1]
        draw.text((x, cy), line, font=f, fill=(90, 60, 50))
        cy += 13


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    header(draw)
    numbers_strip(draw)
    region_band(draw)
    # Lead cards: stories 1-3
    cw = (W - 24 - 16) / 3
    for i, num in enumerate((1, 2, 3)):
        lead_card(draw, num, 12 + i * (cw + 8), 159, cw, 284)
    # Small scene cards: stories 4-13, five per row
    sw = (W - 20 - 24) / 5
    for i, num in enumerate(range(4, 14)):
        row, col = divmod(i, 5)
        small_card(draw, num, 10 + col * (sw + 6), 451 + row * 158, sw, 150)
    # Bottom: briefs left, map right, excluded under the map
    briefs(draw, 12, 767, 620)
    world_map(draw, 644, 767, 368, 176)
    excluded_box(draw, 644, 949, 368)
    draw.text((12, 1000),
              "Every story above happened, or was first reported, on Friday 4 December 2026 (some time zone). Scenes are editorial illustrations, not photographs.",
              font=regular(8), fill=MUTED)
    return img


if __name__ == "__main__":
    build().save("entry.png")
    print("saved entry.png")
