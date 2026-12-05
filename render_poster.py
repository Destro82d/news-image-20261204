#!/usr/bin/env python3
"""Render 'The World in One Day' news poster for Friday 4 December 2026.

Draws a 1024x1024 poster.png next to this script using PIL only.
Layout discipline: legibility first -- large serif headlines, short
detail text, generous padding, simple flat scenes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (251, 247, 238)
INK = (22, 19, 14)
RED = (179, 35, 27)
TEAL = (14, 107, 122)
NAVY = (20, 33, 61)
GREY = (105, 100, 92)
CELL_BG = (255, 255, 255)
CELL_BORDER = (216, 208, 190)
AMBER = (232, 163, 23)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
NOTO_IT = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, int(size))


def tw(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if tw(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, path, size, max_w, min_size=7):
    while size > min_size and tw(draw, text, font(path, size)) > max_w:
        size -= 0.5
    return font(path, size)


def center(draw, cx, y, text, fnt, fill):
    w = tw(draw, text, fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w


BADGE_STYLE = {
    "OFFICIAL": (NAVY, (255, 255, 255), None),
    "CONFIRMED": (TEAL, (255, 255, 255), None),
    "REPORTED": (AMBER, INK, None),
    "CLAIM": ((255, 255, 255), RED, RED),
    "FORECAST": ((255, 255, 255), TEAL, TEAL),
}


def badge(draw, x_right, y, label, size=8):
    fnt = font(SANS_B, size)
    w = tw(draw, label, fnt) + 10
    h = size + 5
    bg, fg, outline = BADGE_STYLE[label]
    draw.rounded_rectangle([x_right - w, y, x_right, y + h], radius=h / 2,
                           fill=bg, outline=outline, width=1 if outline else 0)
    draw.text((x_right - w / 2 - tw(draw, label, fnt) / 2, y + 2),
              label, font=fnt, fill=fg)
    return w


# ---------------------------------------------------------------- scenes
def scene(draw, idx, x, y, w, h):
    """Simple flat illustration inside box (x, y, w, h). No words."""
    def R(x0, y0, x1, y1, **kw):
        draw.rectangle([x + x0 * w, y + y0 * h, x + x1 * w, y + y1 * h], **kw)

    def P(pts, **kw):
        draw.polygon([(x + px * w, y + py * h) for px, py in pts], **kw)

    def L(pts, **kw):
        draw.line([(x + px * w, y + py * h) for px, py in pts], **kw)

    def E(x0, y0, x1, y1, **kw):
        draw.ellipse([x + x0 * w, y + y0 * h, x + x1 * w, y + y1 * h], **kw)

    if idx == 1:  # office towers, falling arrow, chip
        R(0, 0, 1, 1, fill=(214, 226, 238))
        for bx, bw_, bh, col in [(0.06, 0.20, 0.85, (70, 90, 120)),
                                 (0.30, 0.24, 1.0, (40, 58, 92)),
                                 (0.58, 0.20, 0.70, (95, 112, 140))]:
            R(bx, 1 - bh, bx + bw_, 1, fill=col)
            for wy in range(3):
                for wx in range(3):
                    R(bx + 0.03 + wx * 0.055, 1 - bh + 0.08 + wy * 0.16,
                      bx + 0.065 + wx * 0.055, 1 - bh + 0.16 + wy * 0.16,
                      fill=(240, 220, 140))
        L([(0.08, 0.18), (0.38, 0.38), (0.55, 0.34), (0.82, 0.78)],
          fill=RED, width=5)
        P([(0.82, 0.78), (0.72, 0.74), (0.80, 0.63)], fill=RED)
        R(0.80, 0.62, 0.96, 0.96, fill=TEAL)
        R(0.85, 0.72, 0.91, 0.86, fill=(255, 255, 255))
    elif idx == 2:  # night skyline, searchlights, drones, flag
        R(0, 0, 1, 1, fill=(18, 24, 48))
        E(0.82, 0.08, 0.92, 0.30, fill=(238, 232, 200))
        P([(0.18, 1.0), (0.30, 0.10), (0.42, 1.0)], fill=(120, 130, 170))
        P([(0.78, 1.0), (0.58, 0.12), (0.92, 1.0)], fill=(105, 118, 160))
        for bx, bh in [(0.02, 0.45), (0.20, 0.62), (0.42, 0.50),
                       (0.60, 0.68), (0.80, 0.42)]:
            R(bx, 1 - bh, bx + 0.16, 1, fill=(8, 10, 22))
        for dx, dy in [(0.30, 0.22), (0.62, 0.16)]:
            E(dx - 0.035, dy - 0.05, dx + 0.035, dy + 0.05, fill=(0, 0, 0))
            L([(dx - 0.07, dy - 0.07), (dx + 0.07, dy - 0.07)], fill=(0, 0, 0), width=2)
        L([(0.48, 0.30), (0.48, 0.95)], fill=(220, 220, 220), width=2)
        R(0.48, 0.48, 0.60, 0.58, fill=(240, 200, 40))
        R(0.48, 0.58, 0.60, 0.66, fill=(60, 110, 190))
    elif idx == 3:  # highland town, smoke, mountains
        R(0, 0, 1, 1, fill=(210, 232, 220))
        P([(0, 0.55), (0.25, 0.12), (0.50, 0.55)], fill=(70, 140, 95))
        P([(0.38, 0.55), (0.66, 0.08), (0.95, 0.55)], fill=(52, 120, 80))
        R(0, 0.55, 1, 1, fill=(150, 120, 85))
        for hx in (0.08, 0.34, 0.60, 0.82):
            R(hx, 0.72, hx + 0.14, 0.98, fill=(238, 230, 210))
            P([(hx - 0.02, 0.72), (hx + 0.07, 0.60), (hx + 0.16, 0.72)],
              fill=(160, 60, 45))
        for sx in (0.38, 0.70):
            for i in range(4):
                E(sx - 0.03 - i * 0.008, 0.52 - i * 0.11,
                  sx + 0.03 + i * 0.008, 0.66 - i * 0.11, fill=(120, 120, 120))
    elif idx == 4:  # tanker in strait, mines
        R(0, 0, 1, 0.55, fill=(235, 220, 190))
        R(0, 0.55, 1, 1, fill=(40, 130, 160))
        P([(0, 0.55), (0, 0.25), (0.22, 0.55)], fill=(190, 150, 100))
        P([(1, 0.55), (1, 0.22), (0.78, 0.55)], fill=(190, 150, 100))
        P([(0.30, 0.55), (0.36, 0.66), (0.64, 0.66), (0.70, 0.55)], fill=(30, 30, 40))
        R(0.38, 0.44, 0.62, 0.55, fill=(180, 60, 45))
        R(0.60, 0.34, 0.66, 0.55, fill=(240, 240, 235))
        for mx in (0.22, 0.50, 0.80):
            E(mx - 0.035, 0.78, mx + 0.035, 0.92, fill=(25, 35, 45))
            for ang in range(0, 360, 60):
                import math
                dx = 0.055 * math.cos(math.radians(ang))
                dy = 0.09 * math.sin(math.radians(ang))
                L([(mx, 0.85), (mx + dx, 0.85 + dy)], fill=(25, 35, 45), width=2)
    elif idx == 5:  # tunnel, burning truck, bus
        R(0, 0, 1, 1, fill=(120, 160, 105))
        P([(0.10, 1), (0.16, 0.15), (0.55, 0.15), (0.60, 1)], fill=(95, 140, 85))
        draw.pieslice([x + 0.20 * w, y + 0.30 * h, x + 0.52 * w, y + 1.05 * h],
                      180, 360, fill=(25, 22, 20))
        R(0.20, 0.62, 0.52, 1, fill=(25, 22, 20))
        R(0.26, 0.72, 0.42, 0.90, fill=(200, 90, 40))
        R(0.42, 0.78, 0.50, 0.90, fill=(160, 60, 35))
        P([(0.28, 0.72), (0.33, 0.52), (0.38, 0.72)], fill=(240, 140, 30))
        P([(0.32, 0.72), (0.36, 0.58), (0.40, 0.72)], fill=(250, 200, 60))
        for i in range(3):
            E(0.30 + i * 0.01, 0.34 - i * 0.10, 0.40 + i * 0.01,
              0.48 - i * 0.10, fill=(110, 110, 110))
        R(0.62, 0.66, 0.94, 0.92, fill=(240, 190, 60))
        for wx in range(4):
            R(0.65 + wx * 0.07, 0.70, 0.70 + wx * 0.07, 0.80, fill=(60, 80, 100))
    elif idx == 6:  # bank, ascending bars
        R(0, 0, 1, 1, fill=(238, 232, 210))
        P([(0.08, 0.30), (0.34, 0.12), (0.60, 0.30)], fill=(120, 110, 95))
        R(0.08, 0.30, 0.60, 0.38, fill=(150, 140, 120))
        for cx in (0.12, 0.24, 0.36, 0.48):
            R(cx, 0.38, cx + 0.06, 0.88, fill=(250, 248, 240))
        R(0.06, 0.88, 0.62, 0.96, fill=(120, 110, 95))
        for i, bh in enumerate((0.25, 0.42, 0.60)):
            bx = 0.68 + i * 0.10
            R(bx, 0.95 - bh, bx + 0.07, 0.95, fill=TEAL if i < 2 else RED)
        L([(0.68, 0.62), (0.95, 0.24)], fill=RED, width=4)
        P([(0.95, 0.24), (0.87, 0.26), (0.93, 0.34)], fill=RED)
    elif idx == 7:  # cracked gold coin, falling line
        R(0, 0, 1, 1, fill=(240, 234, 214))
        E(0.18, 0.12, 0.62, 0.92, fill=(232, 180, 45), outline=(170, 125, 25), width=3)
        L([(0.40, 0.14), (0.36, 0.38), (0.45, 0.55), (0.38, 0.90)],
          fill=(120, 85, 20), width=3)
        for i in range(6):
            L([(0.62 + i * 0.06, 0.30), (0.66 + i * 0.06, 0.30)],
              fill=(150, 150, 150), width=2)
        L([(0.08, 0.20), (0.45, 0.38), (0.68, 0.30), (0.94, 0.82)],
          fill=RED, width=5)
        P([(0.94, 0.82), (0.84, 0.78), (0.92, 0.66)], fill=RED)
    elif idx == 8:  # train on bridge at dawn, flags
        R(0, 0, 1, 0.62, fill=(245, 190, 130))
        R(0, 0.62, 1, 1, fill=(70, 130, 175))
        E(0.06, 0.38, 0.20, 0.66, fill=(250, 160, 70))
        L([(0, 0.60), (1, 0.60)], fill=(60, 60, 70), width=4)
        for tx in (0.15, 0.45, 0.75):
            L([(tx, 0.60), (tx + 0.15, 0.42)], fill=(60, 60, 70), width=2)
            L([(tx + 0.15, 0.60), (tx, 0.42)], fill=(60, 60, 70), width=2)
        R(0.22, 0.44, 0.55, 0.60, fill=(35, 60, 45))
        R(0.57, 0.48, 0.78, 0.60, fill=(50, 80, 60))
        for fx, col in [(0.86, RED), (0.93, (60, 110, 190))]:
            L([(fx, 0.28), (fx, 0.60)], fill=(40, 40, 40), width=2)
            R(fx, 0.28, fx + 0.06, 0.38, fill=col)
    elif idx == 9:  # launcher, missile arc, drone
        R(0, 0, 1, 1, fill=(205, 225, 240))
        R(0, 0.78, 1, 1, fill=(130, 150, 110))
        R(0.08, 0.62, 0.34, 0.80, fill=(70, 95, 60))
        L([(0.20, 0.62), (0.36, 0.40)], fill=(55, 75, 48), width=6)
        draw.arc([x + 0.30 * w, y + 0.05 * h, x + 0.85 * w, y + 0.75 * h],
                 200, 330, fill=RED, width=3)
        cx, cy = 0.78, 0.22
        for ang in range(0, 360, 45):
            import math
            L([(cx, cy), (cx + 0.07 * math.cos(math.radians(ang)),
                           cy + 0.12 * math.sin(math.radians(ang)))],
              fill=(240, 150, 30), width=3)
        E(cx - 0.04, cy - 0.06, cx + 0.04, cy + 0.06, fill=(30, 30, 30))
    elif idx == 10:  # fab building, wafer disc, shovel in dirt
        R(0, 0, 1, 0.58, fill=(215, 232, 245))
        R(0, 0.58, 1, 1, fill=(238, 214, 160))
        R(0.42, 0.10, 0.48, 0.28, fill=(170, 180, 195))
        R(0.10, 0.32, 0.50, 0.80, fill=(248, 248, 250),
          outline=(120, 130, 145), width=2)
        R(0.08, 0.26, 0.52, 0.34, fill=(90, 120, 150))
        for wy in range(2):
            for wx in range(3):
                R(0.14 + wx * 0.11, 0.42 + wy * 0.16,
                  0.21 + wx * 0.11, 0.52 + wy * 0.16, fill=(110, 165, 205))
        R(0.38, 0.62, 0.46, 0.80, fill=(40, 70, 95))
        E(0.62, 0.12, 0.93, 0.68, fill=(205, 218, 230),
          outline=(110, 125, 145), width=3)
        E(0.67, 0.20, 0.88, 0.60, fill=(225, 235, 245))
        for vx in (0.72, 0.775, 0.83):
            L([(vx, 0.20), (vx, 0.60)], fill=(150, 165, 185), width=1)
        for hy in (0.32, 0.42, 0.52):
            L([(0.66, hy), (0.89, hy)], fill=(150, 165, 185), width=1)
        P([(0.52, 0.94), (0.63, 0.78), (0.76, 0.94)], fill=(150, 105, 60))
        L([(0.60, 0.88), (0.66, 0.62)], fill=(120, 80, 25), width=5)
        P([(0.53, 0.94), (0.66, 0.94), (0.60, 0.79)], fill=(235, 185, 50),
          outline=(150, 110, 25), width=1)
        R(0.63, 0.56, 0.69, 0.64, fill=(120, 80, 25))
    elif idx == 11:  # blocked street, burning tyre, flags
        R(0, 0, 1, 1, fill=(225, 218, 205))
        R(0.55, 0.10, 0.95, 0.62, fill=(190, 175, 150))
        P([(0.60, 0.10), (0.75, 0.02), (0.90, 0.10)], fill=(160, 145, 120))
        for cx in (0.60, 0.70, 0.80, 0.88):
            R(cx, 0.22, cx + 0.04, 0.55, fill=(245, 240, 225))
        R(0.02, 0.18, 0.30, 0.62, fill=(170, 160, 145))
        R(0, 0.62, 1, 1, fill=(120, 115, 110))
        E(0.36, 0.66, 0.52, 0.95, fill=(25, 25, 25))
        E(0.41, 0.74, 0.47, 0.87, fill=(120, 115, 110))
        P([(0.38, 0.68), (0.44, 0.48), (0.50, 0.68)], fill=(240, 140, 30))
        P([(0.41, 0.68), (0.44, 0.56), (0.47, 0.68)], fill=(250, 205, 60))
        for fx in (0.10, 0.62):
            L([(fx, 0.45), (fx, 0.85)], fill=(60, 55, 45), width=2)
            P([(fx, 0.45), (fx + 0.09, 0.52), (fx, 0.59)], fill=(240, 200, 40))
    elif idx == 12:  # chessboard grid, king and queen, chess clock
        R(0, 0, 1, 1, fill=(235, 228, 210))
        R(0.03, 0.06, 0.64, 0.94, fill=(85, 62, 40))
        bx, by, sqw, sqh = 0.05, 0.10, 0.095, 0.20
        for r in range(4):
            for c in range(6):
                col = (242, 236, 220) if (r + c) % 2 == 0 else (125, 95, 62)
                R(bx + c * sqw, by + r * sqh, bx + (c + 1) * sqw,
                  by + (r + 1) * sqh, fill=col)
        P([(0.14, 0.59), (0.16, 0.35), (0.19, 0.47), (0.22, 0.35),
           (0.24, 0.59)], fill=(252, 252, 252), outline=(30, 28, 25), width=2)
        R(0.13, 0.59, 0.25, 0.67, fill=(252, 252, 252),
          outline=(30, 28, 25), width=2)
        L([(0.19, 0.23), (0.19, 0.35)], fill=(30, 28, 25), width=3)
        L([(0.165, 0.29), (0.215, 0.29)], fill=(30, 28, 25), width=3)
        P([(0.38, 0.59), (0.40, 0.33), (0.43, 0.45), (0.46, 0.33),
           (0.48, 0.59)], fill=(30, 28, 25))
        R(0.37, 0.59, 0.49, 0.67, fill=(30, 28, 25))
        for cx_ in (0.40, 0.43, 0.46):
            E(cx_ - 0.012, 0.27, cx_ + 0.012, 0.35, fill=(30, 28, 25))
        R(0.68, 0.18, 0.97, 0.78, fill=(55, 50, 45))
        R(0.70, 0.78, 0.95, 0.84, fill=(55, 50, 45))
        E(0.71, 0.30, 0.82, 0.66, fill=(252, 252, 252))
        E(0.84, 0.30, 0.95, 0.66, fill=(252, 252, 252))
        L([(0.765, 0.48), (0.765, 0.36)], fill=(30, 28, 25), width=2)
        L([(0.765, 0.48), (0.795, 0.54)], fill=(30, 28, 25), width=2)
        L([(0.895, 0.48), (0.87, 0.38)], fill=(30, 28, 25), width=2)
        L([(0.895, 0.48), (0.895, 0.58)], fill=(30, 28, 25), width=2)
    elif idx == 13:  # plane over capitol, leaflets
        R(0, 0, 1, 1, fill=(205, 228, 245))
        R(0.30, 0.55, 0.75, 0.95, fill=(240, 238, 230))
        draw.pieslice([x + 0.42 * w, y + 0.30 * h, x + 0.63 * w, y + 0.62 * h],
                      180, 360, fill=(90, 150, 170))
        L([(0.525, 0.30), (0.525, 0.18)], fill=(90, 150, 170), width=3)
        for cx in (0.36, 0.46, 0.56, 0.66):
            R(cx, 0.66, cx + 0.04, 0.90, fill=(210, 205, 190))
        E(0.06, 0.17, 0.30, 0.26, fill=(200, 60, 50))
        P([(0.14, 0.25), (0.22, 0.40), (0.27, 0.25)], fill=(170, 45, 38))
        P([(0.06, 0.17), (0.10, 0.10), (0.14, 0.17)], fill=(170, 45, 38))
        L([(0.305, 0.15), (0.305, 0.29)], fill=(90, 30, 25), width=3)
        for px, py in [(0.35, 0.35), (0.50, 0.45), (0.65, 0.38), (0.78, 0.50),
                       (0.28, 0.55), (0.58, 0.60)]:
            R(px, py, px + 0.045, py + 0.07, fill=(255, 255, 255),
              outline=(170, 170, 170))


FEATURES = [
    (1, "−6,000 JOBS", "NORTH AMERICA · ECONOMY", "CONFIRMED",
     "US sheds 6,000 jobs as AI shares slide",
     "Payrolls fell 6,000 vs +90,000 forecast; jobless rate 4.0%.",
     "Nasdaq −2.37%; Nvidia −7.81% on filing delay.",
     "Fri 4 Dec • BLS via Reuters • WSJ"),
    (2, "DAY OF MOURNING", "EUROPE · WAR", "CONFIRMED",
     "Kyiv mourns its dead, then sirens sound again",
     "Flags lowered Fri after Wed–Thu strikes killed at least 13.",
     "New attack Fri night: 2 killed, 17 hurt in later tally.",
     "Fri 4 Dec • Kyiv Independent • Reuters"),
    (3, "62 DEAD", "ASIA-PACIFIC · DISASTER", "CONFIRMED",
     "Papua riot toll rises to 62",
     "Police: 62 dead in Papua, 39 in Wamena; 69 injured.",
     "11,111 displaced after dormitory arson and false reports.",
     "Fri 4 Dec • National police via AP"),
    (4, "BRENT $91.63", "MIDDLE EAST · ENERGY", "CLAIM",
     "Iran claims tanker mines; oil falls anyway",
     "Tehran said 3 tankers hit mines; no ship named, unverified.",
     "Brent settled $91.63, −1.41%, on rising US stocks.",
     "Fri 4 Dec • Reuters • Market closes"),
    (5, "26 DEAD", "EAST ASIA · DISASTER", "CONFIRMED",
     "Tunnel truck fire kills 26 in Fujian",
     "Tyres caught fire 23:50 Fri in Jikeng Tunnel; bus trapped.",
     "22 died at the scene, 4 in hospital; driver detained.",
     "Fri 4 Dec • CCTV via Reuters • Xinhua"),
    (6, "REPO 6.00%", "SOUTH ASIA · ECONOMY", "OFFICIAL",
     "India jumbo hike: RBI lifts repo to 6.00%",
     "+50bp, twice the 25bp expected; inflation 6.1% in Oct.",
     "Sensex rebounded +0.52% to 83,797 after the shock.",
     "Fri 4 Dec • RBI • BusinessLine"),
    (7, "$48,026", "GLOBAL · CRYPTO", "CONFIRMED",
     "Bitcoin breaks $50,000, first time since 2024",
     "Fell to $48,026 by 17:30 ET Fri, −10.45% in 24h.",
     "Range $47,410–$53,725; AI selloff spread to crypto.",
     "Fri 4 Dec • Market recap • CoinDesk"),
    (8, "44 YEARS", "EAST ASIA · DIPLOMACY", "CONFIRMED",
     "Kim returns from first China state visit since 1982",
     "Crossed by train at dawn Fri after Tianjin tour Thu.",
     "Beijing talks Tue: 21-gun salute, ties to 'new stage'.",
     "Fri 4 Dec • KCNA via Reuters • Yonhap"),
    (9, "€1.79BN", "EUROPE · WAR", "OFFICIAL",
     "EU sends €1.79bn for Ukraine air defence",
     "Ninth defence payment; loan defence total €19.9bn.",
     "Funds SAMP/T missiles, Piorun launchers, drones.",
     "Fri 4 Dec • European Commission"),
    (10, "5TH FAB", "NORTH AMERICA · TECH", "OFFICIAL",
     "TSMC breaks ground on fifth Arizona fab",
     "Phoenix ceremony Fri with Trump; South Campus launched.",
     "TSMC: investment $265bn. White House says $365bn.",
     "Fri 4 Dec • TSMC • Reuters"),
    (11, "DAY 4", "MIDDLE EAST · PROTEST", "CONFIRMED",
     "Hezbollah 'Day of Rage' blocks Beirut a fourth day",
     "Roads and airport route shut; tear gas at the Serail.",
     "Army: 13 arrested Thu night, 5 soldiers wounded.",
     "Fri 4 Dec • Reuters • Lebanese Army"),
    (12, "5.5–3.5", "EUROPE · SPORT", "CONFIRMED",
     "Sindarov holds Gukesh, leads 5.5–3.5",
     "Game 9 drawn in 41 moves after Gukesh's Modern Defence gamble.",
     "Five games left; first to 7.5; Game 10 on Sun.",
     "Fri 4 Dec • Chess.com • FIDE"),
    (13, "LEAFLETS", "LATIN AMERICA · POLITICS", "CONFIRMED",
     "Pilot showers Havana with independence leaflets",
     "Canadian pilot circled the Capitol Fri; jet scrambled.",
     "Belly-landed in Florida with his dog; no serious injuries.",
     "Fri 4 Dec • Reuters • AP"),
]

PINS = [(1, 0.23, 0.32), (2, 0.57, 0.22), (3, 0.86, 0.62), (4, 0.635, 0.44),
        (5, 0.80, 0.47), (6, 0.69, 0.52), (7, 0.44, 0.10), (8, 0.835, 0.31),
        (9, 0.49, 0.20), (10, 0.14, 0.36), (11, 0.58, 0.40), (12, 0.47, 0.33),
        (13, 0.22, 0.49)]
PLACES = ["1 Washington", "2 Kyiv", "3 Wamena", "4 Hormuz", "5 Fujian",
          "6 Mumbai", "7 Global", "8 Pyongyang", "9 Brussels", "10 Phoenix",
          "11 Beirut", "12 Geneva", "13 Havana"]

# (number, bold lead-in, rest, badge or None, source)
BRIEFS = [
    (14, "London/Paris call", "Macron–Burnham transcript fake; envoys summoned", None, "Reuters"),
    (15, "Italy", "24-hour general strike shuts transport and schools", "OFFICIAL", "Embassy alert"),
    (16, "Gaza", "stabilisation force 'in 30–60 days' — Mladenov", "FORECAST", "AP"),
    (17, "Eisenkot", "rejects unity offer; mandate expires Sun", None, "AFP"),
    (18, "Iran", "hosts ECO summit to blunt US sanctions", None, "AP"),
    (19, "Tens of thousands", "answer Sadr's prayer call in Baghdad", None, "Reuters"),
    (20, "Second judge", "blocks 250-ft Arlington arch", None, "AP"),
    (21, "40 nations", "vow tougher shadow-fleet clampdown in Paris", None, "AP"),
    (22, "Brazil Supreme Court", "3–0 to uphold dosimetry law; vote to Dec 15", None, "Court reports"),
    (23, "Duterte", "testifies in impeachment trial; verdict tentatively Dec 17", None, "Asian Journal"),
    (24, "Seoul court", "cuts Yoon drone-case term 30 → 23 years", None, "Reuters"),
    (25, "Myanmar", "nationalists march against ICJ Rohingya ruling", None, "AFP"),
    (26, "Sydney", "hits 40°C; fire danger rated high", None, "Reuters"),
    (27, "WHO:", "12,550 Ebola cases, 6,209 deaths as of Dec 2", "OFFICIAL", "WHO"),
    (28, "Kospi −5.01%,", "Nikkei −2.70% in Asia AI rout", None, "Market closes"),
    (29, "FTSE 100", "record close 10,976.26; DAX +0.40%", None, "Market closes"),
    (30, "Gold", "$3,794.92 at 17:30 ET, +1.65% session", None, "Market recap"),
    (31, "OECD", "lifts 2026 world growth forecast to 3.2%", "OFFICIAL", "OECD"),
    (32, "OpenAI", "$50bn run-rate, ~20% below outlook", "REPORTED", "WSJ"),
    (33, "Nvidia", "to file 10-Q late amid board probe", None, "AP"),
    (34, "Quantum scare:", "'no demonstrated attack', NSA says", None, "CoinDesk"),
    (35, "IMO", "shipping carbon-price deal pushed to 2029", None, "Reuters"),
    (36, "WMO:", "strongest El Niño since 1950 into 2027", "REPORTED", "Reuters"),
    (37, "Ban-treaty states", "demand human control of nuclear AI", None, "AP"),
    (38, "South Africa", "357/8 beat Bangladesh 234 by 123 runs", None, "Cricbuzz"),
    (39, "Scheffler", "leads at −10; Woods 75, last of 20", None, "Golf reports"),
    (40, "Wembanyama", "40 as Spurs beat Mavericks 129–122", None, "AP"),
]

NUMBERS = [("−6,000", "US payrolls; +90,000 forecast"),
           ("62", "Papua riot dead"),
           ("26", "Fujian tunnel fire"),
           ("6.00%", "India repo rate"),
           ("$48,026", "Bitcoin, 17:30 ET"),
           ("5.5–3.5", "Sindarov leads Gukesh")]


def feature_cell(draw, feat, x, y, w, h, large):
    num, tag, kicker, bdg, headline, d1, d2, source = feat
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6,
                           fill=CELL_BG, outline=CELL_BORDER, width=1)
    pad = 8
    tx, tw_ = x + pad, w - 2 * pad
    # headline: shrink until it fits in at most 3 lines (never truncate)
    hsize = 23 if large else 18
    while hsize > 12:
        hf = font(SERIF_B, hsize)
        hlines = wrap(draw, headline, hf, tw_)
        if len(hlines) <= 3:
            break
        hsize -= 1
    lead = hsize + (2 if large else 1)
    # detail lines at default size; medium scenes keep a 64px floor
    dsize = 10.5 if large else 10
    df = font(SANS, dsize)
    dlines = wrap(draw, d1, df, tw_) + wrap(draw, d2, df, tw_)
    dlead = dsize + (1.5 if large else 1.0)
    kicker_step = 13 if large else 12
    head_gap = 2 if large else 1
    source_reserve = 15 if large else 14
    text_h = (3 + kicker_step + len(hlines) * lead + head_gap
              + len(dlines) * dlead + source_reserve)
    if large:
        scene_h = max(26, min(72, h - 2 - text_h))
    else:
        scene_h = max(64, min(78, h - 2 - text_h))
    scene(draw, num, x + 2, y + 2, w - 4, scene_h)
    # number badge
    r = 12 if large else 10
    cx, cy = x + 2 + r + 2, y + 2 + r + 2
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY)
    nf = font(SANS_B, 13 if large else 11)
    draw.text((cx - tw(draw, str(num), nf) / 2, cy - (8 if large else 7)),
              str(num), font=nf, fill=(255, 255, 255))
    # red tag banner on scene (bottom-left)
    tf = font(SANS_B, 11 if large else 9.5)
    tag_w = tw(draw, tag, tf) + 12
    tag_h = 17 if large else 15
    ty = y + 2 + scene_h - tag_h - 3
    draw.rectangle([x + 5, ty, x + 5 + tag_w, ty + tag_h], fill=RED)
    draw.text((x + 11, ty + 2), tag, font=tf, fill=(255, 255, 255))

    ty = y + 2 + scene_h + 3
    kf = fit_font(draw, kicker, SANS_B, 10 if large else 9.5, tw_ - 62)
    draw.text((tx, ty), kicker, font=kf, fill=TEAL)
    badge(draw, x + w - pad, ty - 1, bdg, size=7.5)
    ty += kicker_step
    for line in hlines:
        draw.text((tx, ty), line, font=hf, fill=INK)
        ty += lead
    ty += head_gap
    # detail: shrink only if it would cross the source line
    source_top = y + h - source_reserve
    while dsize > 8.5 and ty + len(dlines) * dlead > source_top:
        dsize -= 0.5
        df = font(SANS, dsize)
        dlines = wrap(draw, d1, df, tw_) + wrap(draw, d2, df, tw_)
        dlead = dsize + (1.5 if large else 1.0)
    for line in dlines:
        draw.text((tx, ty), line, font=df, fill=(45, 42, 36))
        ty += dlead
    sf = fit_font(draw, source, SANS, 9.5, tw_)
    draw.text((tx, source_top + 2), source, font=sf, fill=GREY)


CONTINENTS = [
    [(0.05, 0.18), (0.28, 0.10), (0.34, 0.26), (0.26, 0.42), (0.20, 0.48),
     (0.14, 0.38), (0.06, 0.30)],
    [(0.22, 0.52), (0.30, 0.55), (0.32, 0.70), (0.26, 0.88), (0.22, 0.78),
     (0.20, 0.62)],
    [(0.46, 0.16), (0.58, 0.14), (0.60, 0.28), (0.52, 0.34), (0.46, 0.30)],
    [(0.47, 0.38), (0.60, 0.38), (0.62, 0.55), (0.55, 0.75), (0.50, 0.62),
     (0.46, 0.50)],
    [(0.60, 0.14), (0.88, 0.12), (0.90, 0.30), (0.82, 0.48), (0.72, 0.55),
     (0.66, 0.42), (0.60, 0.30)],
    [(0.80, 0.62), (0.90, 0.62), (0.91, 0.74), (0.82, 0.76)],
]


def in_poly(px, py, poly):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def map_panel(draw, x, y, w, h):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6,
                           fill=CELL_BG, outline=CELL_BORDER, width=1)
    center(draw, x + w / 2, y + 5, "WHERE IT HAPPENED",
           font(SANS_B, 12), NAVY)
    mx, my, mw, mh = x + 6, y + 20, w - 12, 98
    draw.rectangle([mx, my, mx + mw, my + mh], fill=(226, 238, 244))
    step_x, step_y = mw / 44, mh / 29
    for gy in range(30):
        for gx in range(45):
            px, py = gx / 44, gy / 29
            if any(in_poly(px, py, c) for c in CONTINENTS):
                cx, cy = mx + gx * step_x, my + gy * step_y
                draw.ellipse([cx - 1.9, cy - 1.9, cx + 1.9, cy + 1.9],
                             fill=(120, 150, 130))
    pf = font(SANS_B, 8)
    for num, fx, fy in PINS:
        cx, cy = mx + fx * mw, my + fy * mh
        r = 7.5
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                     outline=(255, 255, 255), width=1)
        draw.text((cx - tw(draw, str(num), pf) / 2, cy - 5), str(num),
                  font=pf, fill=(255, 255, 255))
    ly = my + mh + 3
    lf = font(SANS, 9)
    col1, col2 = PLACES[:7], PLACES[7:]
    for i, place in enumerate(col1):
        draw.text((x + 10, ly + i * 9.0), place, font=lf, fill=INK)
    for i, place in enumerate(col2):
        draw.text((x + w / 2 + 4, ly + i * 9.0), place, font=lf, fill=INK)
    ff = fit_font(draw, "Pins match the picture numbers. Numbers 14–40: list below.",
                  SANS, 8.5, w - 16)
    center(draw, x + w / 2, y + h - 14,
           "Pins match the picture numbers. Numbers 14–40: list below.",
           ff, GREY)


def brief_block(draw, x, y, w):
    """Draw briefs 14-40 in three columns; returns bottom y."""
    cols = [BRIEFS[0:9], BRIEFS[9:18], BRIEFS[18:27]]
    col_w = (w - 16) / 3
    nf = font(SANS_B, 9.8)
    bf = font(SANS_B, 9.8)
    rf = font(SANS, 9.8)
    sf = font(NOTO_IT, 9.3)
    bottom = y
    for ci, col in enumerate(cols):
        cx = x + ci * (col_w + 8)
        cy = y
        for num, lead, rest, bdg, source in col:
            # build token stream: (text, font, color)
            tokens = [(f"{num} ", nf, RED), (lead + " ", bf, INK)]
            for word in rest.split():
                tokens.append((word + " ", rf, INK))
            if bdg:
                tokens.append(("@" + bdg + "@ ", rf, INK))
            tokens.append(("— ", rf, GREY))
            for word in source.split():
                tokens.append((word + " ", sf, GREY))
            # wrap tokens into lines
            lines, cur, cur_w = [], [], 0
            for tok in tokens:
                t, fnt, colr = tok
                if t.startswith("@"):
                    tww = tw(draw, t[1:-2], font(SANS_B, 7)) + 12
                else:
                    tww = tw(draw, t, fnt)
                if cur_w + tww > col_w and cur:
                    lines.append(cur)
                    cur, cur_w = [], 0
                cur.append(tok)
                cur_w += tww
            if cur:
                lines.append(cur)
            for line in lines:
                lx = cx
                for t, fnt, colr in line:
                    if t.startswith("@"):
                        label = t[1:-2]
                        bw_ = badge(draw, lx + tw(draw, label, font(SANS_B, 7)) + 10,
                                    cy, label, size=7)
                        lx += bw_ + 3
                    else:
                        draw.text((lx, cy), t, font=fnt, fill=colr)
                        lx += tw(draw, t, fnt)
                cy += 10.5
            cy += 2
        bottom = max(bottom, cy)
    return bottom


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 10

    # 1. top strip
    d.rectangle([0, 0, W, 22], fill=NAVY)
    d.text((M, 5), "THE WORLD IN ONE DAY", font=font(SANS_B, 11),
           fill=(255, 255, 255))
    right = ("40 STORIES · 10 REGIONS · 17 FIELDS · ALL HAPPENED OR FIRST "
             "REPORTED ON FRI 4 DEC 2026")
    rf = fit_font(d, right, SANS_B, 10, 720)
    d.text((W - M - tw(d, right, rf), 6), right, font=rf, fill=(255, 255, 255))

    # 2. date
    center(d, W / 2, 23, "Friday 4 December 2026", font(SERIF_B, 41), INK)
    # 3. standfirst
    center(d, W / 2, 66,
           "US jobs shock rattles AI stocks, Kyiv mourns under new fire, "
           "and Papua counts 62 dead", font(NOTO_IT, 15.5), RED)

    # 4. by the numbers
    y = 88
    d.line([(M, y), (W - M, y)], fill=INK, width=2)
    center(d, W / 2, y + 2, "BY THE NUMBERS", font(SANS_B, 9.5), TEAL)
    col_w = (W - 2 * M) / 6
    for i, (fig, cap) in enumerate(NUMBERS):
        cx = M + col_w * i + col_w / 2
        if i:
            d.line([(M + col_w * i, y + 12), (M + col_w * i, y + 44)],
                   fill=CELL_BORDER, width=1)
        ff = fit_font(d, fig, SERIF_B, 23, col_w - 8)
        center(d, cx, y + 12, fig, ff, NAVY)
        cf = fit_font(d, cap, SANS, 9.5, col_w - 6)
        center(d, cx, y + 35, cap, cf, GREY)
    d.line([(M, y + 46), (W - M, y + 46)], fill=INK, width=2)

    # 5. timeline
    y = 137
    d.rectangle([M, y, W - M, y + 20], fill=(10, 10, 10))
    tl = ("FRI IN UTC  ≈04:30 RBI lifts repo to 6.00%  ·  04:50 Papua toll "
          "reaches 62  ·  13:30 US payrolls −6,000  ·  15:50 Fujian tunnel "
          "fire  ·  ≈19:20 Kyiv explosions begin  ·  21:00 US close: Nasdaq "
          "−2.37%")
    tf = fit_font(d, tl, SANS_B, 10.5, W - 2 * M - 12)
    center(d, W / 2, y + 4, tl, tf, (255, 255, 255))

    # 6. features
    y1, h1 = 160, 198
    lw = 242
    for i in range(3):
        feature_cell(d, FEATURES[i], M + i * (lw + 6), y1, lw, h1, True)
    map_panel(d, M + 3 * (lw + 6), y1, W - M - (M + 3 * (lw + 6)), h1)
    mw_ = 196
    y2, h2 = y1 + h1 + 3, 198
    for i in range(5):
        feature_cell(d, FEATURES[3 + i], M + i * (mw_ + 6), y2, mw_, h2, False)
    y3 = y2 + h2 + 3
    for i in range(5):
        feature_cell(d, FEATURES[8 + i], M + i * (mw_ + 6), y3, mw_, h2, False)

    # 7. briefs
    yb = y3 + h2 + 4
    center(d, W / 2, yb,
           "ALSO ON FRIDAY 4 DECEMBER — 27 more stories, each with its source",
           font(SERIF_B, 15), INK)
    brief_block(d, M, yb + 18, W - 2 * M)

    # 8. date check
    yd = 948
    d.rounded_rectangle([M, yd, W - M, yd + 36], radius=5,
                        fill=(255, 252, 245), outline=RED, width=2)
    d.text((M + 8, yd + 3), "DATE CHECK", font=font(SANS_B, 10), fill=RED)
    dc = ("Every story above happened or was first reported on Fri 4 Dec "
          "2026 (any time zone). Left out as other days' news: Sarov "
          "explosion (Thu 3) · Nepal toll declaration (Thu 3) · Clipper "
          "flyby (Thu 3) · November +2.05°C data (Wed 2) · Trump pardons "
          "(Thu 3) · Gambia vote (Sat 5)")
    df = font(SANS, 9.8)
    ly = yd + 16
    for line in wrap(d, dc, df, W - 2 * M - 16):
        d.text((M + 8, ly), line, font=df, fill=INK)
        ly += 11.5

    # 9. bottom strip
    yb2 = 988
    d.rectangle([0, yb2, W, H], fill=NAVY)
    hs = ("HOW SURE:  OFFICIAL an authority's own record  ·  CONFIRMED 2+ "
          "outlets  ·  REPORTED one outlet or witnesses  ·  CLAIM one side, "
          "unverified  ·  ≈ approx. time  ·  all scenes drawn, not photos")
    hf = fit_font(d, hs, SANS, 10, W - 2 * M - 8)
    center(d, W / 2, yb2 + 5, hs, hf, (255, 255, 255))
    center(d, W / 2, yb2 + 21,
           "Sources named in each story. Claims stay claims: Hormuz mines "
           "are badged, never stated as fact.", font(NOTO_IT, 11.5),
           (220, 226, 240))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "poster.png")
    img.save(out, "PNG")
    print("wrote", out)


if __name__ == "__main__":
    main()
