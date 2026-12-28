import numpy as np

from _housework import *

s = Sheet(LIGHT_BLUE)
GY = 1930
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
KM = place(0.86, 40, 2130, 0, 2557, 2228)
tail = apply(KM, [(3772, 965)])[0]
s.ellipse(840, 2130, 420, 26, 0, BROWN, 0)


# line: from the horse's tail to somewhere off the picture
def ln(x):
    X_ = [tail[0], 1330, 2560, 3200, 3900]
    Y_ = [tail[1], 560, 500, 560, 420]
    return np.interp(x, X_, Y_) + np.interp(
        x, [1330, 1945, 2560, 2880, 3200, 3550, 3900], [0, 46, 0, 24, 0, 22, 0]
    )


x = np.linspace(tail[0] - 10, 3900, 200)
L = np.stack([x, ln(x)], 1)
# the night, washed
N = [(x_, ln(x_) + 4) for x_ in np.linspace(1330, 2560, 14)]
hem = [
    (2590, 1000), (2570, 1500), (2600, 1690), (2480, 1660), (2390, 1730), (2270, 1680), (2160, 1750),
    (2030, 1690), (1900, 1760), (1770, 1690), (1650, 1740), (1530, 1670), (1420, 1720), (1300, 1670),
    (1325, 1400), (1300, 1000),
]
q = smooth(np.array(N + hem), True, 1)
s.ink(s.mask(q), NAVY)
m = s.mask(q)
s.stroke(q, 13, True)
old = s.clip
s.clip = m
for a in [
    [(1330, 560), (1420, 900), (1400, 1300), (1440, 1760)],
    [(2560, 500), (2500, 900), (2510, 1300), (2460, 1760)],
    [(1945, 600), (1900, 700), (1915, 800)],
    [(2160, 1760), (2130, 1500), (2150, 1350)],
    [(1650, 1760), (1680, 1560), (1660, 1420)],
]:
    s.line(a, 8, c=BLUE)
s.clip = old
moon(s, 2100, 960, 215)
r = np.random.default_rng(4)
for x_, y_, z in [
    (1500, 760, 46), (1680, 1080, 70), (1560, 1400, 52), (1880, 1420, 44), (2300, 1340, 64),
    (2420, 760, 50), (1760, 760, 30), (2440, 1080, 28), (2080, 1540, 34), (1480, 1130, 26),
    (2350, 1560, 28), (1740, 1600, 30),
]:
    star(s, x_, y_, z, YELLOW if z > 40 else CREAM, 7, r.uniform(-20, 20), 0.48)
# stars that drip off, into a tub
s.ellipse(1960, 2225, 420, 26, 0, BROWN, 0)
s.ellipse(1960, 2010, 380, 62, 0, LIGHT_BLUE, 11)
s.ellipse(1960, 2016, 345, 46, 0, NAVY, 8)
for x_, y_, z in [(1800, 1880, 44), (2080, 1850, 34)]:
    star(s, x_, y_, z, YELLOW, 7, 12, 0.48)
for x_, y_, z in [(1700, 1820, 20), (1930, 1850, 24), (2210, 1800, 20), (1995, 1930, 18)]:
    s.fill(
        [(x_, y_ - z * 2.2), (x_ + z, y_), (x_ + z * 0.7, y_ + z), (x_ - z * 0.7, y_ + z), (x_ - z, y_)],
        NAVY, SAME, 7, 2,
    )
star(s, 1850, 2005, 46, YELLOW, 7, 20, 0.48)
star(s, 2110, 2010, 40, YELLOW, 7, -15, 0.48)
t = np.linspace(0, np.pi, 40)
f = np.stack([1960 + 380 * np.cos(t), 2010 + 62 * np.sin(t)], 1)
s.fill(np.vstack([f, [(1640, 2200), (1760, 2232), (2160, 2232), (2280, 2200)]]), PINK, SAME, 11, 0)
g = lambda k: np.stack([1960 + (380 - 60 * k) * np.cos(t), 2010 + 190 * k + (62 - 30 * k) * np.sin(t)], 1)
for k in (0.35, 0.75):
    s.stroke(g(k), 7)


# crescent moon and a cloud pegged further on
def pend(x_):
    return x_, ln(x_)


cx, cy = 2900, 760
a = np.radians(np.linspace(-62, 242, 60))
o = np.stack([cx + 200 * np.cos(a), cy + 200 * np.sin(a)], 1)
i = np.radians(np.linspace(222, -42, 50))
n = np.stack([cx + 0 + 150 * np.cos(i), cy - 88 + 150 * np.sin(i)], 1)
s.fill(np.vstack([o, n]), YELLOW, SAME, 11, 0)
arc_line(s, cx - 60, cy + 112, 26, 16, 12, 168, 7)
arc_line(s, cx + 60, cy + 112, 26, 16, 12, 168, 7)
arc_line(s, cx, cy + 148, 24, 12, 20, 160, 6)
puff(s, 3470, ln(3470) + 130, 190)
s.stroke(L, 11)


def peg(x_, c=YELLOW):
    y_ = ln(x_)
    s.fill(
        [
            (x_ - 20, y_ - 58), (x_ + 20, y_ - 58), (x_ + 24, y_ + 62), (x_ + 6, y_ + 62), (x_, y_ + 18),
            (x_ - 6, y_ + 62), (x_ - 24, y_ + 62),
        ],
        c, SAME, 9, 0,
    )
    s.line([(x_ - 22, y_ - 14), (x_ + 22, y_ - 14)], 6, n=0)


for x_, c in [
    (1360, ORANGE), (1740, ORANGE), (2150, ORANGE), (2530, ORANGE), (2806, PINK), (2994, PINK),
    (3380, ORANGE), (3560, ORANGE),
]:
    peg(x_, c)
paste(s, knight(), KM)
s.ellipse(tail[0] - 14, tail[1] + 6, 26, 20, 30, CREAM, 8)
# the princess, back to the sun, a star in her hand
PM = np.float32([[-0.86, 0, 3560], [0, 0.86, 2200 - 0.86 * 2390]])
s.ellipse(3180, 2196, 400, 26, 0, BROWN, 0)
paste(s, princess(), PM)
h = apply(PM, [(768, 1562)])[0]
star(s, h[0] - 52, h[1] - 30, 74, YELLOW, 9, -10, 0.48)
# basket
bx, by = 2620, 2215
s.ellipse(bx, by + 4, 210, 20, 0, BROWN, 0)
for x_, y_, z, c in [
    (-90, -190, 62, YELLOW), (60, -200, 70, CREAM), (-10, -240, 64, YELLOW), (110, -170, 50, YELLOW),
]:
    star(s, bx + x_, by + y_, z, c, 8, x_, 0.48)
s.fill([(bx - 190, by - 170), (bx + 190, by - 170), (bx + 150, by), (bx - 150, by)], ORANGE, SAME, 11, 1)
for k in (1, 2):
    s.line([(bx - 168 + 12 * k, by - 170 + 56 * k), (bx + 168 - 12 * k, by - 170 + 56 * k)], 6, n=0)
for k in range(-3, 4):
    s.line([(bx + k * 40, by - 158), (bx + k * 33, by - 14)], 5, n=0)
print_sheet(s, "10b_drying_the_night")
