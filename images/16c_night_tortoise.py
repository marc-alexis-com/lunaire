import numpy as np

from _travel import *

s = Sheet(RED)
GY = 1960
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
cx, cy, a, b = 1880, 1640, 1010, 900
s.ellipse(cx + 40, 2200, 1330, 46, 0, BROWN, 0)


def leg(x, y, w, h, c, cd, dx=0):
    s.fill(
        [
            (x - w * 0.55, y - h), (x + w * 0.55, y - h), (x + w * 0.50 + dx * 0.5, y - h * 0.4),
            (x + w * 0.62 + dx, y - 30), (x + w * 0.60 + dx, y), (x - w * 0.55 + dx, y),
            (x - w * 0.56 + dx, y - 30), (x - w * 0.48 + dx * 0.5, y - h * 0.4),
        ],
        c, SAME, 12, 2,
    )
    s.tone(
        [
            (x - w * 0.55, y - h), (x - w * 0.22, y - h), (x - w * 0.20 + dx * 0.5, y - h * 0.4),
            (x - w * 0.28 + dx, y - 8), (x - w * 0.50 + dx, y - 10),
            (x - w * 0.44 + dx * 0.5, y - h * 0.4),
        ],
        cd,
    )
    for u in (-0.02, 0.24, 0.48):
        s.fill(np.vstack([circ(x + dx + u * w, y + 2, w * 0.12, w * 0.17, 180, 360, 24)]), CREAM, SAME, 8, 0)
    for v, u in [(0.52, 0.0), (0.38, 0.22), (0.30, -0.08), (0.62, 0.25)]:
        arc_line(s, x + u * w + dx * 0.5, y - h * v, w * 0.10, w * 0.07, 0, 180, 5)


leg(1420, 2130, 270, 560, DARK_GREEN, DARK_GREEN, 60)
leg(2560, 2130, 270, 560, DARK_GREEN, DARK_GREEN, -60)
# tail
s.fill(
    [(960, 1700), (800, 1760), (660, 1890), (620, 1960), (760, 1930), (900, 1880), (1010, 1830)],
    GREEN, SAME, 12, 2,
)
# neck and head
s.tube(
    [(2600, 1660), (2900, 1640), (3090, 1500), (3170, 1290), (3250, 1130)],
    [215, 190, 158, 140, 140], GREEN, DARK_GREEN,
    belly=YELLOW,
    rings=80,
    side=-1,
    lw=12,
    ringw=5,
    cap=False,
)
s.fill(
    [
        (3060, 1050), (3110, 900), (3260, 830), (3430, 850), (3560, 950), (3620, 1060), (3600, 1150),
        (3480, 1200), (3320, 1220), (3180, 1240), (3080, 1180),
    ],
    GREEN, SAME, 12, 3,
)
s.line([(3610, 1110), (3500, 1125), (3390, 1110), (3330, 1060)], 9)
s.ellipse(3575, 1010, 9, 13, 20, BLACK, 0)
ex, ey = 3370, 985
s.fill(
    [
        (ex - 82, ey), (ex - 40, ey - 52), (ex + 20, ey - 58), (ex + 84, ey - 4), (ex + 30, ey + 40),
        (ex - 40, ey + 38),
    ],
    CREAM, SAME, 10, 2,
)
s.ellipse(ex + 22, ey - 4, 34, 36, 0, BLACK, 0)
s.ellipse(ex + 34, ey - 16, 9, 9, 0, CREAM, 0)
s.fill(
    [
        (ex - 98, ey + 4), (ex - 50, ey - 72), (ex + 20, ey - 80), (ex + 98, ey - 6), (ex + 40, ey - 26),
        (ex - 40, ey - 22),
    ],
    DARK_GREEN, SAME, 8, 2,
)
s.ellipse(3290, 1095, 46, 28, 0, LIGHT_PINK, 0)
for x, y in [(3150, 1080), (3190, 1000), (3170, 1150)]:
    arc_line(s, x, y, 24, 16, 0, 180, 5)
s.fill(
    [(940, 1640), (2830, 1640), (2800, 1790), (2640, 1880), (1900, 1900), (1120, 1880), (970, 1790)],
    YELLOW, SAME, 12, 2,
)
for u in (1500, 1720, 1940, 2100):
    s.line([(u, 1700), (u + 14, 1800), (u, 1893)], 5)
leg(1180, 2190, 310, 470, GREEN, DARK_GREEN, -50)
leg(2300, 2190, 310, 470, GREEN, DARK_GREEN, 60)
# --- the shell is the night
dome = np.vstack([circ(cx, cy, a, b, 180, 360), [(cx + a, cy + 70), (cx - a, cy + 70)]])
s.fill(dome, NAVY, SAME, 0, 0)
s.clip = s.mask(dome)
stars(
    s,
    [
        (1230, 1350, 40), (1500, 1010, 36), (1740, 1480, 34), (2660, 1400, 38), (1100, 1560, 9),
        (1390, 1500, 10), (1330, 1140, 9), (1620, 1250, 11), (1760, 900, 9), (2500, 1020, 9),
        (2700, 1200, 10), (2580, 1580, 9), (1980, 1560, 10), (2360, 1530, 9), (1500, 1600, 8),
        (1180, 1480, 7), (2790, 1540, 9),
    ],
)
moonball(s, 2170, 1190, 270, YELLOW if False else CREAM, 12, 1.15, mouth="smile")
s.clip = None
s.stroke(np.vstack([circ(cx, cy, a, b, 180, 360)]), 13)
# scutes along the rim
q0 = np.linspace(cx - a - 70, cx + a + 70, 10)
for k in range(9):
    x0, x1 = q0[k], q0[k + 1]
    f = lambda x: cy - 10 + 26 * np.sin((x - q0[0]) / (q0[-1] - q0[0]) * np.pi)
    s.fill(
        [
            (x0, f(x0)), (x1, f(x1)), (x1 + 4, f(x1) + 92),
            ((x0 + x1) / 2, f((x0 + x1) / 2) + 140),
            (x0 - 4, f(x0) + 92),
        ],
        [PURPLE, LIGHT_PINK][k % 2],
        SAME, 11, 1,
    )
# --- the knight on top of the night
MK = place(0.34, 1960, cy - b + 14, 0, 3480, 2195)
paste(s, knight(), MK, kw=3)
h = apply(MK, [(2850, 925)])[0]
b_ = h + [-30, -250]
# --- a princess who missed the departure
px, py = 250, 2230
MP = place(0.42, px, py, 0, 560, 2360)
shadow(s, px + 30, py + 6, 250)
paste(s, princess(True), MP)
h = apply(MP, [(705, 1605)])[0]
bx, by = 545, 2222
s.stroke(np.array([h + [0, 0], (bx - 65, by - 235)]), 13)
s.stroke(np.array([h + [0, 0], (bx - 65, by - 235)]), 1)
s.fill(
    [(bx - 120, by - 240), (bx + 120, by - 240), (bx + 120, by - 20), (bx - 120, by - 20)], BLUE, SAME, 10, 0
)
for u in (-62, 62):
    s.fill(
        [(bx + u - 13, by - 238), (bx + u + 13, by - 238), (bx + u + 13, by - 22), (bx + u - 13, by - 22)],
        BROWN, SAME, 6, 0,
    )
    s.ellipse(bx + u * 1.35, by - 10, 21, 21, 0, CREAM, 8)
s.fill(
    [(bx - 32, by - 262), (bx + 32, by - 262), (bx + 32, by - 236), (bx - 32, by - 236)], BROWN, SAME, 7, 0
)
stars(s, [(bx, by - 130, 44)])
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.6, SHIFTS[q_][1] * 0.6)
print_sheet(s, "16c_night_tortoise", seed=9)
