import numpy as np

from _food import *

s = Sheet(RED)
GY = 1560
# lemon slice going down on the tea
lx, ly, lr = 2960, 1500, 760
s.ellipse(lx, ly, lr, lr, 0, YELLOW, 12)
s.ellipse(lx, ly, lr * 0.90, lr * 0.90, 0, CREAM, 8)
for i in range(10):
    a = np.radians(-90 + 36 * i + 18)
    w = np.radians(14.5)
    d = A([np.cos(a), np.sin(a)])
    q = [A([lx, ly]) + d * lr * 0.09] + [
        A([lx, ly]) + lr * 0.82 * A([np.cos(a + k * w), np.sin(a + k * w)]) for k in (-1, -0.5, 0, 0.5, 1)
    ]
    s.fill(q, YELLOW, SAME, 8, 2)
    for u, k in [(0.45, 0.0), (0.62, -0.4), (0.60, 0.45)]:
        b = a + k * w
        e = A([np.cos(b), np.sin(b)])
        s.line([A([lx, ly]) + e * lr * u, A([lx, ly]) + e * lr * (u + 0.09)], 5, n=1)
hx = np.linspace(-60, 3900, 400)
s.fill(
    np.vstack([np.stack([hx, GY - 16 * np.abs(np.sin(hx / 120))], 1), [(3900, 2500), (-60, 2500)]]),
    YELLOW, SAME, 11, 0,
)


def wave(x, y, w, c=ORANGE):
    s.fill(
        [
            (x - w, y), (x - w * 0.4, y - w * 0.07), (x + w * 0.3, y - w * 0.03), (x + w, y + w * 0.01),
            (x + w * 0.4, y + w * 0.07), (x - w * 0.3, y + w * 0.05),
        ],
        c, SAME, 0, 2,
    )


def curl(x, y, w):
    t = np.linspace(0, 1, 30)
    an = np.pi + t * 7.2
    s.line([(x - w * 2.2, y + w * 0.9), (x - w * 1.1, y + w * 0.75), (x - w, y)], 6)
    s.stroke(np.stack([x + w * (1 - 0.75 * t) * np.cos(an), y + w * (1 - 0.75 * t) * np.sin(an)], 1), 7)
    s.line([(x + w * 0.8, y + w * 0.6), (x + w * 1.6, y + w * 0.95), (x + w * 2.6, y + w * 0.8)], 6)


for x, y, w in [
    (2830, 1680, 420), (2800, 1780, 300), (2860, 1880, 190), (400, 1780, 260), (3500, 2150, 300),
    (700, 2250, 330), (2250, 2290, 240),
]:
    wave(x, y, w)
for x, y, w in [(200, 2250, 44), (2700, 2230, 48), (1980, 1800, 30)]:
    curl(x, y, w)
# the dragon serves the sugar
DK = dict(shade=DARK_GREEN, belly=YELLOW, rings=58, scales=60, lw=11, ringw=4.5)
wave(300, 1830, 330)
s.tube(
    [(330, 1830), (250, 1560), (170, 1250), (170, 900), (290, 560), (500, 380), (690, 380)],
    [150, 146, 142, 138, 134, 128, 118],
    GREEN,
    side=1,
    **DK
)
s.ink(
    s.mask(
        smooth(
            [(90, 1800), (180, 1772), (300, 1790), (430, 1770), (540, 1800), (540, 1960), (90, 1960)], True, 2
        )
    ),
    YELLOW,
)
s.line([(60, 1800), (180, 1772), (300, 1795), (430, 1770), (560, 1802)], 9)
wave(310, 1850, 260)
s.line(el(310, 1815, 300, 60, 160, 20, 30), 6, n=0)
H_ = headT(0.78, 690, 400, 4)
crest(s, H_)
dragon_head(s, H_, 1.05)


def lump(x, y, q, ro):
    a = np.radians(ro)
    f = lambda p: (A([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ A(p, float).T).T * q + [x, y]
    for c, p in [
        (CREAM, [(-1, -0.6), (0.5, -0.6), (0.5, 0.8), (-1, 0.8)]),
        (PALE, [(0.5, -0.6), (1.1, -1.1), (1.1, 0.3), (0.5, 0.8)]),
        (CREAM, [(-1, -0.6), (-0.4, -1.1), (1.1, -1.1), (0.5, -0.6)]),
    ]:
        s.fill(f(p), c, SAME, 9, 0)


lump(955, 1120, 62, -18)
lump(1010, 960, 0.01, 0) if False else None
for x in (905, 955, 1005):
    s.line([(x, 900), (x, 990)], 5)
s.tube(
    [(3560, 1900), (3520, 1720), (3590, 1560), (3700, 1590), (3680, 1690), (3620, 1680)],
    [62, 52, 38, 26, 16, 7],
    GREEN,
    side=-1,
    shade=DARK_GREEN,
    belly=YELLOW,
    rings=34,
    scales=36,
    lw=9,
    ringw=3.5,
)
s.ink(s.mask(smooth([(3440, 1870), (3560, 1850), (3690, 1870), (3690, 1980), (3440, 1980)], True, 2)), YELLOW)
s.line([(3420, 1872), (3500, 1850), (3570, 1866), (3640, 1850), (3720, 1874)], 8)
s.line(el(3565, 1885, 160, 36, 160, 20, 30), 6, n=0)
# the teacup boat
cx, cy, rx, ry = 1470, 1370, 640, 100
WL = 2010
wave(cx, WL + 30, 820)
s.tube(
    [
        (cx + rx - 60, cy + 75), (cx + rx + 120, cy + 60), (cx + rx + 200, cy + 200),
        (cx + rx + 110, cy + 370), (cx + rx - 120, cy + 440),
    ],
    [34] * 4,
    CREAM,
    None,
    lw=11,
    cap=False,
    chunk=8,
)
s.ellipse(cx, cy, rx, ry, 0, CREAM, 12)
s.ellipse(cx, cy + 12, rx - 40, ry - 24, 0, LIGHT_BLUE, 7)
K = knight()
K.color[1760:] = NOTHING
K.lines[1760:] = 0
MK = place(0.80, cx + 40, 1520, 0, 3180, 1640)
hd = apply(MK, [(2850, 925)])[0]
e = A([480, 1960.0])
v, n = bar(s, hd - (e - hd) * 0.02, e, 15, 15, YELLOW, 9)
paste(s, K, MK)
fr = el(cx, cy, rx, ry, 180, 0, 80)
bot = smooth(
    [
        (cx + rx, cy), (cx + rx - 20, cy + 260), (cx + rx - 150, cy + 520), (cx + rx - 260, WL),
        (cx - rx + 260, WL), (cx - rx + 150, cy + 520), (cx - rx + 20, cy + 260), (cx - rx, cy),
    ],
    False,
    3,
)
body = np.vstack([fr, bot])
bm = s.mask(body)
s.ink(bm, CREAM)
s.clip = bm
for dy, w in [(60, 15), (100, 6)]:
    s.line(el(cx, cy + dy, rx + 20, ry + 6, 182, -2, 60), w, c=BLUE, n=0)
for x, y, r_, ro in [(-300, 330, 110, 0.2), (40, 400, 130, 0.9), (330, 310, 95, 0.5)]:
    blossom(s, cx + x, cy + y, r_, ro, BLUE, YELLOW, 7)
for p in [
    [(-210, 370), (-140, 440), (-80, 430)],
    [(170, 420), (230, 400), (265, 350)],
    [(-400, 300), (-470, 250), (-520, 260)],
]:
    s.line([(cx + a, cy + b) for a, b in p], 9, c=BLUE)
s.clip = None
s.stroke(fr, 12)
s.stroke(bot, 12)
# waterline
wl = (
    [(cx - rx + 130, WL - 46)]
    + [
        (x, WL - 22 + (26 if i % 2 else -8))
        for i, x in enumerate(range(int(cx - rx + 220), int(cx + rx - 150), 90))
    ]
    + [(cx + rx - 130, WL - 46), (cx + rx - 160, WL + 50), (cx, WL + 80), (cx - rx + 160, WL + 50)]
)
s.ink(s.mask(smooth(wl, True, 2)), YELLOW)
s.line(wl[:-3], 9)
wave(cx, WL + 70, 560)
for r_ in (0, 1):
    s.line(el(cx, WL + 20 + 50 * r_, 560 + 140 * r_, 60 + 20 * r_, 150, 30, 30), 6, n=0)
# tea label over the rim
s.line([(cx + 250, cy + 88), (cx + 262, cy + 190), (cx + 240, cy + 260)], 5) if False else None
# teaspoon oar, bowl half in the tea
s.ellipse(e[0] - 50, e[1] + 60, 95, 150, 34, YELLOW, 11)
s.ellipse(e[0] - 46, e[1] + 52, 62, 112, 34, ORANGE, 6)
s.ink(
    s.mask(smooth([(230, 2040), (370, 2025), (540, 2040), (600, 2080), (540, 2180), (260, 2180)], True, 2)),
    YELLOW,
)
s.line(el(e[0] - 55, 2045, 190, 34, 200, -20, 30), 7, n=0)
s.line(el(e[0] - 55, 2070, 260, 50, 170, 10, 30), 6, n=0)
# sugar-lump raft with the princess
qx, qy, q = 2990, 1960, 200
wave(qx + 30, qy + 190, 430)
s.fill([(qx - q, qy), (qx + q, qy), (qx + q, qy + 190), (qx - q, qy + 190)], CREAM, SAME, 11, 0)
s.fill(
    [(qx + q, qy), (qx + q + 120, qy - 90), (qx + q + 120, qy + 100), (qx + q, qy + 190)], PALE, SAME, 11, 0
)
s.fill([(qx - q, qy), (qx - q + 120, qy - 90), (qx + q + 120, qy - 90), (qx + q, qy)], CREAM, SAME, 11, 0)
for x, y in [(-140, 60), (-60, 120), (30, 50), (120, 110), (90, 30), (-100, 150), (-10, 160)]:
    s.ellipse(qx + x, qy + y, 8, 6, 0, PALE, 4)
s.line(
    [
        (qx - q - 110, qy + 190), (qx - q, qy + 206), (qx, qy + 196), (qx + q, qy + 208),
        (qx + q + 130, qy + 116), (qx + q + 230, qy + 130),
    ],
    9,
)
P_ = princess()
MP = place(0.52, qx + 30, qy - 34, 0, 590, 2360)
paste(s, P_, MP)
# a line from her hand to the cup: she is being towed
h = apply(MP, [(690, 1612)])[0]
print_sheet(s, "01b_sea_of_tea", seed=9)
