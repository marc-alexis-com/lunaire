import numpy as np

from _finale import *

s = Sheet(PURPLE)
GY = 1840
ground(s, GY, YELLOW)
A = dict(shade=DARK_GREEN, belly=YELLOW, rings=52, scales=56, lw=11, ringw=4.5)
# bride
bx, by, br = 1520, 850, 300
shadow(s, 1500, 2130, 520, 34)
shadow(s, 800, 2098, 330, 24)
shadow(s, 450, 2140, 260, 20)
# the veil: a dragon lying over the moon's head, down the back, and along the ground
sp = [
    (1800, 350), (1660, 355), (1480, 385), (1270, 470), (1120, 680), (1075, 960), (1080, 1300),
    (1050, 1640), (970, 1930), (790, 2040), (640, 1960), (590, 1780), (596, 1660),
]
pp, _ = resample(smooth(np.array(sp, float), False, 4), 62.0)
d = np.gradient(pp, axis=0)
d /= np.hypot(d[:, 0], d[:, 1])[:, None]
nn = np.stack([-d[:, 1], d[:, 0]], 1)
rad = np.interp(np.linspace(0, 1, len(pp)), np.linspace(0, 1, 9), [100, 118, 128, 132, 130, 122, 100, 66, 30])
for i in range(3, len(pp) - 6):  # lace edge
    x, y = pp[i] + nn[i] * (rad[i] + 12)
    s.ellipse(x, y, 40, 40, 0, CREAM, 8)
    s.ellipse(*(pp[i] + nn[i] * (rad[i] + 26)), 9, 9, 0, PURPLE if y < GY - 20 else YELLOW, 4)
s.tube(sp, [100, 118, 128, 132, 130, 122, 100, 66, 30], GREEN, **A)
_r = np.radians(-14)
HT = lambda p: (np.asarray(p, float) - [190, 240]) * 0.58 @ np.array(
    [[np.cos(_r), np.sin(_r)], [-np.sin(_r), np.cos(_r)]]
) + [1790, 352]
dhead(s, HT, 1.15)
# gown
hem = [(1190, 2090), (1310, 2125), (1430, 2140), (1560, 2140), (1690, 2125), (1830, 2080)]
s.fill(
    [
        (1440, 1120), (1600, 1120), (1640, 1290), (1610, 1420), (1700, 1640), (1800, 1880), (1870, 2085),
        (1700, 2140), (1510, 2155), (1320, 2140), (1130, 2085), (1210, 1880), (1320, 1640), (1420, 1420),
        (1395, 1290),
    ],
    CREAM, SAME, 12, 2,
)
s.tone(
    [
        (1440, 1120), (1480, 1120), (1450, 1290), (1480, 1420), (1400, 1700), (1330, 2140), (1130, 2085),
        (1210, 1880), (1320, 1640), (1420, 1420), (1395, 1290),
    ],
    PALE, SAME, 2,
)
for y, hw, n in [(1660, 196, 6), (1880, 290, 8), (2095, 372, 10)]:
    for i in range(n):
        x = 1508 + hw * (2 * (i + 0.5) / n - 1)
        dy = 26 * (1 - ((x - 1508) / hw) ** 2)
        s.ellipse(x, y + dy, hw / n * 1.12, 40, 0, CREAM, 8)
        s.ellipse(x, y + dy + 10, 9, 9, 0, PINK, 0)
s.fill([(1405, 1400), (1625, 1400), (1628, 1450), (1402, 1450)], PINK, SAME, 9, 1)
# moon
s.ellipse(bx, by, br, br, 0, CREAM, 12)
for x, y, a, b in [
    (-180, -120, 46, 36), (190, -150, 34, 28), (-215, 60, 22, 32), (100, 215, 46, 26), (228, 70, 24, 34),
]:
    s.ellipse(bx + x, by + y, a, b, 20, PALE, 6)
sleeping_face(s, bx + 10, by + 10, br * 0.95, 1.1, mouth="smile")
for a, c, r in [
    (-150, PINK, 64), (-128, CREAM, 56), (-108, RED, 66), (-86, CREAM, 58), (-64, PINK, 66),
    (-43, RED, 54),
]:
    t = np.radians(a)
    blossom(s, bx + (br + 2) * np.cos(t), by + (br + 2) * np.sin(t), r * 1.25, a * 0.1, c)
# necklace of pearls, arm, bouquet of eyes
for i in range(7):
    t = np.pi * (i + 0.5) / 7
    s.ellipse(1520 + 92 * np.cos(t), 1160 + 44 * np.sin(t), 17, 17, 0, LIGHT_PINK, 6)
bq = np.array([1830, 1400.0])
for ex, ey in [(-120, -150), (0, -190), (120, -150), (-60, -90), (70, -90)]:
    s.line([bq + [0, 60], bq + [ex * 0.4, -20], bq + [ex, ey]], 9, c=DARK_GREEN)
s.fill(
    bq + np.array([(-150, -90), (0, -50), (150, -90), (40, 60), (60, 190), (0, 170), (-60, 190), (-40, 60)]),
    PINK, SAME, 10, 1,
)
for ex, ey, r, c in [
    (-130, -150, 62, BLUE), (130, -150, 62, GREEN), (0, -215, 68, ORANGE), (-62, -85, 62, GREEN),
    (68, -85, 64, BLUE),
]:
    eyeball(s, *(bq + [ex, ey]), r, 0.25, -0.08, c, lw=9)
limb(s, [(1590, 1240), (1650, 1420), (1730, 1480), (1815, 1470)], [44, 40, 34, 32], CREAM)
s.ellipse(1838, 1466, 44, 38, 0, CREAM, 10)
for y in (-8, 10):
    s.line([(1846, 1466 + y), (1878, 1466 + y)], 4)
# groom: a teapot in a top hat, the ring already on his spout
gx, gy, k = 2690, 1230, 1.55
shadow(s, 2700, 2130, 300, 24)
for x in (2590, 2800):
    limb(s, [(x, 1420), (x + 4, 1700), (x, 2070)], [46, 40, 36], NAVY)
for x in (2590, 2800):
    shoe(s, x - 4, 2126, -1, 1.25, BLACK)
GT = TT(k, gx, gy)
pot(s, GT, 1.4)
f = lambda p, c, n=1, w=10: s.fill(p, c, GT, w, n)
f([(-150, -168), (-120, -190), (120, -190), (150, -168), (110, -150), (-110, -150)], BLACK, 2)
f([(-88, -385), (88, -385), (96, -182), (-96, -182)], NAVY, 0)
f([(-90, -232), (90, -232), (95, -186), (-95, -186)], RED, 0)
f([(-4, 150), (-90, 105), (-100, 190)], RED)
f([(4, 150), (90, 105), (100, 190)], RED)
s.ellipse(0, 149, 20, 22, 0, RED, 9, GT)
rg = GT([(-306, -104)])[0]
arc_line(s, *rg, 74, 30, 0, 360, 20, rot=-48)
arc_line(s, *rg, 74, 30, 0, 360, 12, c=YELLOW, rot=-48)
g_ = rg + [-52, -72]
q = np.array([(-30, -34), (30, -34), (50, -6), (0, 48), (-50, -6)])
s.fill(q + g_, LIGHT_BLUE, SAME, 8, 0)
s.line([g_ + [-50, -6], g_ + [50, -6]], 4, n=0)
# cake with its rider
cx = 3420
shadow(s, cx, 2130, 250, 22)
for y, hw, h, c in [(2125, 220, 190, LIGHT_PINK), (1935, 160, 160, CREAM), (1775, 104, 140, LIGHT_PINK)]:
    s.fill([(cx - hw, y - h), (cx + hw, y - h), (cx + hw, y), (cx - hw, y)], c, SAME, 10, 0)
    n = int(hw / 32)
    for i in range(n):
        x = cx - hw + (i + 0.5) * 2 * hw / n
        s.fill(
            [
                (x - hw / n, y - h), (x + hw / n, y - h), (x + hw / n * 0.8, y - h + 46),
                (x, y - h + 66 + (i % 2) * 22), (x - hw / n * 0.8, y - h + 46),
            ],
            PINK if c != LIGHT_PINK else CREAM,
            SAME, 7, 2,
        )
    s.line([(cx - hw, y - h), (cx + hw, y - h)], 6, n=0)
paste(s, knight(), place(0.27, cx, 1637, 0, 3560, 2205), kw=3)
paste(s, princess(), place(0.62, 470, 2135, 0, 560, 2360))
soft()
print_sheet(s, "20a_moon_wedding", seed=3)
