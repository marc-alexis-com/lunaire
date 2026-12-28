import numpy as np

from _garden import *

s = Sheet(LIGHT_PINK)
ground(s, 1900, YELLOW, 50)
TX = 2560
kx, ky = 640, 2130  # the thief


def look(x, y):
    v = np.array([kx + 250 - x, 1650 - y], float)
    v /= np.hypot(*v)
    return v


# trunk with roots
shadow(s, TX + 40, 2110, 520, 34)
s.fill(
    [
        (TX - 170, 900), (TX - 150, 1300), (TX - 180, 1700), (TX - 260, 1960), (TX - 430, 2085),
        (TX - 400, 2120), (TX - 210, 2070), (TX - 120, 2130), (TX - 20, 2080), (TX + 110, 2140),
        (TX + 190, 2070), (TX + 390, 2125), (TX + 420, 2085), (TX + 250, 1950), (TX + 170, 1700),
        (TX + 150, 1300), (TX + 180, 900),
    ],
    ORANGE, SAME, 12, 2,
)
for q in [
    [(TX - 90, 1250), (TX - 70, 1550), (TX - 110, 1850)],
    [(TX + 20, 1300), (TX + 40, 1650), (TX + 10, 1980)],
    [(TX + 95, 1200), (TX + 85, 1500), (TX + 130, 1800)],
]:
    s.line(q, 7)
# hanging stalks then crown
low = [(1500, 1160), (1870, 1300), (3060, 1270), (3480, 1130)]
for x, y in low:
    s.line([(x + 14, y - 420), (x - 10, y - 260), (x, y - 120)], 12)
    s.line([(x + 14, y - 420), (x - 10, y - 260), (x, y - 120)], 6, c=GREEN)
scallop(
    s,
    [
        (1350, 700, 330, 230), (1640, 470, 360, 260), (2080, 330, 400, 250), (2580, 290, 440, 250),
        (3040, 370, 380, 250), (3420, 560, 340, 250), (3560, 770, 240, 190), (3180, 860, 360, 200),
        (2700, 900, 380, 200), (2180, 900, 400, 200), (1700, 830, 360, 210), (2500, 600, 900, 330),
    ],
    DARK_GREEN,
    12,
)
for x, y, w in [
    (1330, 560, 120), (1960, 240, 140), (2860, 200, 130), (3440, 440, 120), (2320, 960, 120),
    (3000, 930, 110), (1600, 900, 110), (2430, 480, 110), (3560, 800, 90),
]:
    for d in (-1, 0, 1):
        arc_line(s, x + d * w, y + abs(d) * 10, w * 0.5, w * 0.36, 195, 345, 6)


def fruit(x, y, r, c=YELLOW, kind="eye", top=True):
    if top:
        leaf(s, x + 4, y - r * 0.95, 62, r * 0.95, r * 0.30, lw=8)
        leaf(s, x - 4, y - r * 0.95, -58, r * 0.8, r * 0.28, lw=8)
    s.ellipse(x, y, r, r, 0, c, 11)
    if kind in ("eye", "back"):
        v = look(x, y) if kind == "eye" else np.array([0.95, -0.25])
        eye(s, x, y + r * 0.08, r * 0.74, v[0] * 1.0, v[1] * 1.4, BLUE, 10)
    elif kind == "shut":
        arc_line(s, x, y - r * 0.05, r * 0.6, r * 0.34, 10, 170, 9)
        for a in (25, 50, 75, 105, 130, 155):
            t = np.radians(a)
            p = np.array([x + r * 0.6 * np.cos(t), y - r * 0.05 + r * 0.34 * np.sin(t)])
            s.line([p, p + [np.cos(t) * r * 0.15, r * 0.19]], 5, n=0)
    else:
        for a, b, e in [(-0.5, -0.45, 0.15), (0.55, -0.35, 0.11), (0.1, -0.72, 0.12), (0.62, 0.45, 0.12)]:
            s.ellipse(x + a * r, y + b * r, e * r, e * r * 0.75, 20, PALE, 6)
        sleeping_face(s, x, y, r * 0.92, 0.95, mouth="smile")


for x, y, r in [(1990, 570, 150), (3130, 560, 155), (1530, 700, 115), (2830, 850, 105), (2290, 830, 112)]:
    fruit(x, y, r)
fruit(2560, 430, 190, CREAM, "moon")
for x, y in low:
    fruit(x, y, 140 if x != 1870 else 125, YELLOW, "shut" if x == 3480 else "eye")
# one fell, and sulks among the roots
shadow(s, 3160, 2185, 150, 16)
fruit(3150, 2075, 112, ORANGE if False else YELLOW, "eye", top=False)
leaf(s, 3154, 1970, 60, 105, 32, lw=8)
# --- knight stealing away on tiptoe
K = knight()
MK = place(0.62, kx, ky, 0, 3190, 2205)
for x, y in [(3350, 2208), (3730, 2210)]:
    p = apply(MK, [(x, y)])[0]
    shadow(s, p[0], p[1] + 2, 130, 15)
sh = apply(MK, [(3200, 1010)])[0]
tipp = np.array([1190, 1210])
st = apply(MK, [(2850, 1060)])[0]
v = (tipp - st) / np.hypot(*(tipp - st))
n_ = np.array([-v[1], v[0]]) * 11
a_ = st - v * 150
b_ = tipp + v * 40
s.fill([a_ - n_, a_ + n_, b_ + n_, b_ - n_], YELLOW, SAME, 9, 0)
paste(s, K, MK)
fx, fy, fr = 1192, 1500, 108
s.line([tipp, tipp + [6, 90], (fx, fy - fr)], 6)
fruit(fx, fy, fr, YELLOW, "back")
print_sheet(s, "07c_eye_tree", seed=23)
