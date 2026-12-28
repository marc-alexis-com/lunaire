import numpy as np

from _office import *

s = Sheet(RED)
GY = 1800
# the sun, just up
sx, sy, sr = 960, 1640, 640
for i, a in enumerate(np.radians(np.linspace(172, 368, 15))):
    if i == 12:
        continue
    L = 1.42 if i % 2 else 1.27
    e = np.array([np.cos(a), np.sin(a)])
    n = np.array([-e[1], e[0]])
    c = np.array([sx, sy])
    s.fill(
        [
            c + e * sr * 1.07 - n * 62,
            c + e * sr * (1.07 + L) / 2 - n * (48 if i % 2 else 30),
            c + e * sr * L,
            c + e * sr * (1.07 + L) / 2 + n * (20 if i % 2 else 30),
            c + e * sr * 1.07 + n * 62,
        ],
        [YELLOW, ORANGE][i % 2],
        SAME, 11, 2,
    )
s.ellipse(sx, sy, sr, sr, 0, YELLOW, 13)
sleeping_face(s, sx + 90, sy - 230, sr * 0.72, 1.6, one_open=True, mouth="flat")
horizon(s, GY, 0)
# the punch clock is a dragon
bx0, bx1, bt, bb = 2330, 2790, 1350, 2060
s.ellipse((bx0 + bx1) / 2, bb + 6, 330, 28, 0, BROWN, 0)
A = dict(shade=DARK_GREEN, belly=YELLOW, rings=60, scales=60, lw=11, ringw=5.0)
s.tube(
    [(2560, 1500), (2560, 1300), (2660, 1090), (2680, 860), (2540, 720), (2420, 750)],
    [125, 125, 118, 112, 108, 104],
    GREEN,
    side=1,
    **A
)
TH = at(2560, 560, 0.80, 0, -1)
mane(s, TH, 0.95)
dragon_head(s, TH, 1.05, tongue=False)
a_ = -14
CT_ = at(1960, 1010, 1.0, a_)
s.fill([(-200, -115), (200, -115), (200, 115), (-200, 115)], CREAM, CT_, 10, 0)
for y in (-38, 38):
    s.line([(-185, y), (120, y)], 3, CT_, n=0)
for x, y, k, c in [
    (-20, -76, "moon", RED), (60, -76, "star", BLUE), (-20, 0, "star", BLUE), (60, 0, "moon", RED),
    (-20, 76, "eye", RED),
]:
    p = CT_([(x, y)])[0]
    stamp(s, p[0], p[1], 29, k, c, a_)
f = lambda p, w=3.6: s.fill(p, CREAM, TH, w * 2.5, 2)
f([(515, 295), (560, 290), (588, 370), (572, 440), (548, 380)])
f([(650, 285), (712, 320), (714, 390), (660, 448), (684, 380), (676, 330)])
f([(478, 705), (520, 680), (490, 610), (535, 650), (545, 715), (515, 752)])
f([(612, 690), (648, 680), (630, 600), (664, 640), (668, 705), (630, 730)])
limb(s, [(1510, 1420), (1600, 1440), (1700, 1330), (1730, 1200), (1740, 1100)], 24, YELLOW, 10)
s.fill(
    [
        (1700, 1125), (1696, 1070), (1730, 1030), (1800, 1018), (1826, 1036), (1812, 1058), (1782, 1066),
        (1786, 1110), (1772, 1132),
    ],
    CREAM, SAME, 10, 2,
)
s.line([(1730, 1088), (1760, 1066), (1784, 1066)], 5)
for x, y, r_ in [(2080, 1330, 17), (2140, 1480, 17), (2050, 1610, 17), (2170, 1700, 17)]:
    s.ellipse(x, y, r_, r_, 0, CREAM, 7)
for x, y in [(2060, 1935), (2130, 1950), (2190, 1930), (2100, 1972), (2220, 1965)]:
    s.ellipse(x, y, 19, 8, 0, CREAM, 6)
box(s, bx0, bt, bx1, bb, BLUE)
box(s, bx0 - 40, bt - 40, bx1 + 40, bt + 40, ORANGE)
cx = (bx0 + bx1) / 2
s.ellipse(cx, 1620, 170, 170, 0, CREAM, 11)
for a in np.radians(np.arange(0, 360, 30)):
    e = np.array([np.cos(a), np.sin(a)])
    s.stroke(np.array([[cx, 1620] + e * 128, [cx, 1620] + e * 148]), 8)
s.line([(cx, 1620), (cx - 62, 1560)], 13, n=0)
s.line([(cx, 1620), (cx + 14, 1500)], 9, n=0)
s.ellipse(cx, 1620, 15, 15, 0, RED, 5)
box(s, cx - 120, 1880, cx + 120, 1960, YELLOW, 8)


# clouds on chairs
def chair(x, y, w, c):
    box(s, x - w * 0.46, y - w * 1.15, x - w * 0.34, y, c, 9)
    box(s, x + w * 0.34, y - w * 1.15, x + w * 0.46, y, c, 9)
    s.fill(
        [
            (x - w * 0.5, y - w * 1.2), (x + w * 0.5, y - w * 1.2), (x + w * 0.5, y - w * 0.85),
            (x - w * 0.5, y - w * 0.85),
        ],
        c, SAME, 10, 1,
    )


def seat(x, y, w, h, c):
    for d in (-0.42, 0.32):
        box(s, x + d * w, y, x + (d + 0.10) * w, y + h, c, 9)
    box(s, x - w * 0.55, y - 24, x + w * 0.55, y + 26, c, 10)


for x, c, ey, sh in [(3085, GREEN, True, RED), (3545, PURPLE, False, BLUE)]:
    y = 1750
    s.ellipse(x, 2036, 220, 18, 0, BROWN, 0)
    chair(x, y, 330, c)
    seat(x, y, 330, 280, c)
    cloud(s, x, y - 75, 128, -0.12, ey, False)
    for d in (-50, 50):
        limb(s, [(x + d, y - 20), (x + d, y + 60), (x + d - 6, y + 150)], 13, PALE, 8)
        shoe(s, x + d - 6, y + 170, 0.7, sh, -1, 8)
print_sheet(s, "09c_the_sun_clocks_in", seed=9)
