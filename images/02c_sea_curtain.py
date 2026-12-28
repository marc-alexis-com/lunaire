import cv2
import numpy as np

from _water import *

s = Sheet(RED)
GY = 1890
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
RY = 520


# --- shower pipe and head, behind
def pipe(p, r=22):
    s.tube(p, [r, r], YELLOW, None, lw=10, cap=False, chunk=8)


pipe([(3960, 250), (3300, 250), (2880, 250), (2770, 260), (2760, 340)])
s.fill([(2715, 330), (2805, 330), (2900, 425), (2620, 425)], YELLOW, SAME, 11, 1)
s.ellipse(2760, 425, 150, 26, 0, ORANGE, 10)
for x0, x1 in [(-125, -560), (-85, -370), (-28, -90), (28, 90), (85, 400), (125, 580)]:
    for a, b in ((0.02, 0.20), (0.28, 0.44), (0.52, 0.66), (0.74, 0.86)):
        a += 0.03 * (x0 % 3)
        b += 0.03 * (x0 % 3)
        p = lambda t: (2760 + x0 + (x1 - x0) * t, 460 + 1000 * t)
        s.line([p(a), p(b)], 12, c=LIGHT_BLUE, n=1)
# --- the koi in its bath
tx, ty = 2920, 1600
s.ellipse(tx + 10, 2170, 760, 44, 0, BROWN, 0)
s.ellipse(tx, ty, 700, 86, 0, PALE, 12)
s.ellipse(tx, ty + 6, 640, 62, 0, BLUE, 9)
F = Sheet(NOTHING)
fan(F, (3075, 1010), (3085, 1420), (3420, 880), (3480, 1400), RED, 0.12, 7, tipc=ORANGE)
koibody(
    F,
    [(2700, 925), (2860, 960), (2960, 1110), (2970, 1330), (2930, 1560), (2900, 1800)],
    [215, 232, 240, 238, 225, 200],
    spots=[(0.42, 0.45, 150, 130, 2), (0.60, -0.55, 120, 100, 5), (0.80, 0.5, 120, 110, 8)],
    scales=58,
)
F.lines[(X - 2785) ** 2 + (Y - 1090) ** 2 < 62**2] = 0
MHd = place(0.58, 2600, 925, -4, 900, 1230)
koihead(F, lambda p: apply(MHd, p), lw=0.95, asleep=True)
fan(F, (2715, 1095), (2850, 1290), (2440, 1290), (2650, 1500), RED, 0.12, 5, tipc=ORANGE)
F.color[Y > ty + 22] = NOTHING
F.lines[Y > ty + 22] = 0
paste(s, F, place(1.0, 0, 0))
# shower cap
cap = [
    (2470, 800), (2480, 690), (2570, 590), (2710, 560), (2840, 620), (2900, 730), (2890, 830), (2790, 760),
    (2680, 740), (2570, 750),
]
s.fill(cap, LIGHT_PINK, SAME, 11, 3)
s.clip = s.mask(smooth(cap, True, 3))
for x, y in [(2560, 690), (2680, 630), (2800, 690), (2690, 720), (2590, 610), (2870, 760), (2760, 590)]:
    s.ellipse(x, y, 24, 24, 0, CREAM, 0)
s.clip = None
s.stroke(smooth(cap, True, 3), 11, True)
for x, y in [
    (2462, 800), (2520, 768), (2585, 748), (2655, 738), (2725, 744), (2792, 768), (2850, 802), (2898, 845),
]:
    s.ellipse(x, y, 40, 30, 0, PINK, 8)
# foam in the tub, then its front
for x, y, r in [
    (2350, 1590, 70), (2450, 1560, 85), (2560, 1590, 80), (2680, 1610, 72), (2790, 1620, 66),
    (2900, 1625, 62), (3010, 1618, 70), (3120, 1600, 80), (3230, 1565, 88), (3340, 1580, 76),
    (3440, 1600, 60), (2290, 1610, 48),
]:
    s.ellipse(x, y, r, r * 0.86, 0, CREAM, 9)
    arc_line(s, x, y, r * 0.55, r * 0.5, 190, 280, 5)
tub = [
    (2220, 1600), (2245, 1830), (2330, 2010), (2480, 2090), (2920, 2110), (3360, 2090), (3510, 2010),
    (3595, 1830), (3620, 1600),
]
q = np.vstack(
    [smooth(tub, False, 3), [(tx + 700 * np.cos(v), ty + 86 * np.sin(v)) for v in np.linspace(0, np.pi, 60)]]
)
for x in (2470, 3370):
    s.fill(
        [(x - 60, 2060), (x + 60, 2060), (x + 50, 2120), (x + 80, 2165), (x - 80, 2165), (x - 50, 2120)],
        YELLOW, SAME, 10, 2,
    )
s.fill(q, CREAM, SAME, 12, 0)
s.clip = s.mask(q)
s.tone([(3300, 1500), (3700, 1500), (3700, 2200), (2700, 2200), (3100, 2080), (3330, 1950)], PALE)
s.clip = None
s.stroke(q, 12, True)
a = np.linspace(0, np.pi, 60)
s.tube(np.stack([tx + 704 * np.cos(a), ty + 88 * np.sin(a)], 1), [24, 24], CREAM, None, lw=10, chunk=8)
# --- the sea, hung on rings
rod = [(150, RY - 20), (3960, RY - 20), (3960, RY + 20), (150, RY + 20)]
# knight on the rod is pasted later; curtain right edge is drawn aside by the princess
xt = np.linspace(260, 1790, 18)
top = []
for i in range(17):
    a, b = xt[i], xt[i + 1]
    top += [(a + (b - a) * v, RY + 78 + 46 * np.sin(np.pi * v)) for v in np.linspace(0, 1, 9)[:-1]]
top.append((xt[-1], RY + 78))
HX, HY = 1762, 1552
R = smooth(
    [
        (1790, RY + 78), (1850, 850), (1900, 1200), (1890, 1400), (HX + 30, HY - 30), (HX - 20, HY),
        (HX + 30, HY + 45), (1850, 1750), (1880, 1950), (1860, 2115),
    ],
    False,
    3,
)
bot = smooth(
    [
        (1860, 2115), (1700, 2150), (1500, 2120), (1300, 2105), (1080, 2160), (860, 2110), (640, 2160),
        (430, 2110), (200, 2150),
    ],
    False,
    3,
)
Lf = smooth([(200, 2150), (235, 1700), (215, 1200), (260, RY + 78)], False, 3)
cur = np.vstack([top, R, bot, Lf])
s.ellipse(950, 2180, 820, 40, 0, BROWN, 0)
s.ink(s.mask(cur), BLUE)
cm = s.mask(cur)
s.clip = cm
fr = np.linspace(0, 1, 18)


def fold(u, y0=0, y1=1):
    v = np.linspace(y0, y1, 40)
    x_t = 260 + 1560 * u
    xm = np.interp(v, [0, 0.35, 0.58, 0.75, 1], [1, 1.0, 0.985, 0.955, 0.96])
    x = (
        x_t
        + (200 + 1500 * u - x_t) * v
        + 26 * np.sin(v * 5 + u * 9) * (1 - u)
        - (1 - xm) * 0
        - np.interp(v, [0, 0.3, 0.55, 0.72, 1], [0, 0, 0.05, 0.09, 0.0]) * 900 * u**3
    )
    return np.stack([x, RY + 80 + v * 1560], 1)


for i in range(1, 17, 2):
    A, B = fold(fr[i]), fold(fr[i] + 0.026)
    s.color[s.mask(np.vstack([A, B[::-1]])) > 0.5] = NAVY
for i in range(1, 17):
    y1 = 1.0 if i % 2 else 0.30 + 0.4 * ((i * 7) % 5) / 5
    s.line(fold(fr[i], 0, y1), 7, n=0)
# waves drawn on the cloth
for x, y, w in [
    (420, 820, 90), (820, 760, 80), (1250, 860, 95), (1560, 740, 70), (380, 1240, 80), (960, 1130, 80),
    (1420, 1200, 75), (560, 1640, 90), (1010, 1580, 80), (320, 1900, 70), (1330, 1700, 70),
]:
    s.line(
        [(x - w, y + 6), (x - w * 0.5, y - 14), (x, y + 6), (x + w * 0.5, y - 14), (x + w, y + 6)],
        7,
        c=LIGHT_BLUE,
    )
s.clip = None


def fish(x, y, z, c, c2, fl=1):
    G = lambda p: np.asarray(p, float) * [z * fl, z] + [x, y]
    s.fill([(70, 0), (150, -70), (135, 0), (150, 70)], c2, G, 9, 1)
    s.fill([(-20, -50), (30, -100), (60, -35)], c2, G, 8, 1)
    s.fill([(-120, 0), (-70, -52), (10, -62), (90, -12), (90, 12), (10, 62), (-70, 52)], c, G, 10, 2)
    s.line([(-45, -48), (-25, 0), (-45, 48)], 5, G)
    s.ellipse(-78, -12, 13, 13, 0, CREAM, 5, G)
    s.ellipse(-80, -11, 6, 6, 0, BLACK, 0, G)
    for q in ((0, -22), (0, 18), (38, -2)):
        s.line([(q[0], q[1] - 14), (q[0] + 14, q[1]), (q[0], q[1] + 14)], 4, G)


fish(620, 1010, 1.15, ORANGE, YELLOW, -1)
fish(1130, 1390, 1.0, YELLOW, ORANGE, 1)
fish(400, 1480, 0.85, LIGHT_PINK, PINK, 1)
fish(1440, 960, 0.8, LIGHT_PINK, PINK, 1)
fish(800, 1850, 0.9, ORANGE, YELLOW, 1)


# foam: the hem and the header
def foamline(p, lo, hi, seed):
    g = np.random.default_rng(seed)
    p, _ = resample(np.array(p), 6.0)
    un = np.zeros((H, W), np.uint8)
    i = 0
    big = []
    while i < len(p):
        r_ = lo + (hi - lo) * g.random()
        cv2.circle(un, (int(p[i, 0] * 16), int(p[i, 1] * 16)), int(r_ * 16), 255, -1, cv2.LINE_AA, 4)
        big += [(*p[i], r_ * 0.55)] if r_ > (lo + hi) / 2 else []
        i += max(4, int(r_ * 1.35 / 6))
    un = un / np.float32(255)
    s.ink(un, CREAM)
    outline(s, un, 11)
    for x, y, r_ in big:
        tt = np.linspace(0, 1, 40)
        an = -2.6 + tt * 7.8
        s.stroke(np.stack([x + r_ * (1 - 0.8 * tt) * np.cos(an), y + r_ * (1 - 0.8 * tt) * np.sin(an)], 1), 6)


s.stroke(R, 11)
s.stroke(Lf, 11)
s.stroke(np.array(top), 11)
for a_ in [
    [(HX, HY - 14), (1700, 1440), (1640, 1240), (1620, 1000)],
    [(HX + 16, HY - 22), (1790, 1420), (1770, 1200), (1720, 900)],
    [(HX + 24, HY - 24), (1850, 1390), (1840, 1200)],
    [(HX + 20, HY + 22), (1790, 1700), (1800, 1950), (1790, 2080)],
]:
    s.line(a_, 7)
foamline(bot, 40, 66, 3)
s.fill(rod, YELLOW, SAME, 10, 0)
s.ellipse(150, RY, 46, 46, 0, ORANGE, 10)
for x in xt:
    s.ellipse(x, RY + 26, 20, 58, 0, YELLOW, 0)
    t = np.radians(np.linspace(0, 360, 50))
for x in xt:
    s.ellipse(x, RY + 26, 24, 60, 0, ORANGE, 8)
    s.ellipse(x, RY + 42, 11, 34, 0, BLUE if x < 1780 else BLUE, 6)
s.fill([(150, RY - 20), (3960, RY - 20), (3960, RY + 4), (150, RY + 4)], YELLOW, SAME, 0, 0)
s.line([(150, RY - 20), (3960, RY - 20)], 0.1)
s.stroke(np.array([(190, RY - 20), (3960, RY - 20.0)]), 10)
# --- the princess draws the sea aside
P_ = princess()
MP = place(0.92, 1562, 2290, 0, 560, 2380)
s.ellipse(1512, 2290, 420, 24, 0, BROWN, 0)
paste(s, P_, MP)
h = apply(MP, [(745, 1580)])[0]
s.fill(
    [(HX - 26, HY - 22), (HX + 16, HY - 30), (HX + 44, HY - 8), (HX + 20, HY + 14), (HX - 20, HY + 8)],
    BLUE, SAME, 8, 2,
)
s.line([(HX - 10, HY - 6), (HX + 30, HY - 10)], 4)
# --- the knight takes the rod for a road
K = knight()
MK = place(0.27, 700, RY - 22, 0, 3500, 2215)
paste(s, K, MK, kw=3)
a = apply(MK, [(2850, 925)])[0]
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.7, SHIFTS[q_][1] * 0.7)
print_sheet(s, "02c_sea_curtain", seed=9)
