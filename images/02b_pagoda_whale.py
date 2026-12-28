import cv2
import numpy as np

from _water import *

s = Sheet(BLUE)
GY = 1960
hx = np.linspace(-200, 4040, 60)
s.fill(
    np.vstack([np.stack([hx, GY + 60 * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
    YELLOW, SAME, 11, 0,
)
s.ellipse(2150, 2150, 900, 46, 0, BROWN, 0)
# --- the whale: one big calm shape in the sky
WX, WY = 0, 105
T = scale_and_move(1, WX, WY)
# tail
body = [
    (450, 500), (660, 470), (720, 570), (880, 690), (1200, 725), (1600, 690), (2100, 650), (2600, 660),
    (3000, 740), (3260, 900), (3360, 1100), (3330, 1290), (3180, 1440), (2850, 1540), (2350, 1570),
    (1850, 1500), (1400, 1340), (1020, 1130), (740, 930), (560, 740), (470, 620),
]
s.fill(body, PINK, T, 12, 3)
bm = s.mask(smooth(T(body), True, 3))
s.clip = bm
bel = [
    (1000, 1130), (1500, 1260), (2000, 1320), (2500, 1290), (2900, 1210), (3150, 1190), (3500, 1190),
    (3500, 1800), (900, 1800),
]
s.fill(bel, CREAM, T, 9, 3)
for k in range(1, 8):
    u = k / 8.0
    s.line(
        [
            (1050 + 150 * u, 1130 + 130 * u), (1560, 1262 + u * 230), (2050, 1322 + u * 245),
            (2520, 1294 + u * 270), (2900 - 60 * u, 1215 + u * 300), (3120 - 160 * u, 1205 + u * 260),
        ],
        5.5,
        T,
    )
s.tone(
    [
        (600, 400), (680, 480), (740, 570), (900, 675), (1200, 700), (1500, 690), (2100, 640), (2700, 650),
        (3000, 730), (2600, 730), (2000, 740), (1300, 800), (960, 770), (760, 640), (640, 520),
    ],
    LIGHT_PINK,
    T,
)
s.clip = None
s.stroke(smooth(T(body), True, 3), 12, True)
s.fill(
    [
        (560, 600), (470, 560), (330, 560), (190, 470), (110, 330), (230, 330), (380, 350), (500, 430),
        (545, 500), (590, 420), (700, 300), (830, 250), (960, 260), (890, 390), (780, 500), (670, 560),
    ],
    PINK, T, 12, 3,
)
s.line([(230, 390), (380, 450), (500, 530)], 6, T)
s.line([(860, 310), (720, 420), (620, 520)], 6, T)
s.line([(3352, 1165), (3200, 1185), (3020, 1190), (2900, 1150), (2840, 1080)], 10, T)
a = np.radians(np.linspace(10, 170, 24))
q = np.stack([2790 + 92 * np.cos(a), 985 + 52 * np.sin(a)], 1)
s.line(q, 10, T, n=0)
for v in (28, 60, 90, 120, 152):
    v = np.radians(v)
    p = np.array([2790 + 92 * np.cos(v), 985 + 52 * np.sin(v)])
    s.line([p, p + [np.cos(v) * 30, 34]], 6, T, n=0)
s.line([(2690, 890), (2790, 850), (2890, 885)], 7, T)
s.ellipse(2700, 1120, 86, 50, 0, LIGHT_PINK, 0, T)
for x, y, r in [(1500, 900, 40), (1700, 840, 24), (1330, 980, 26), (3150, 880, 26), (3220, 960, 18)]:
    s.ellipse(x, y, r, r * 0.8, 0, LIGHT_PINK, 7, T)
# flipper
s.fill(
    [
        (2330, 1240), (2480, 1300), (2470, 1430), (2330, 1620), (2120, 1770), (1960, 1810), (1990, 1690),
        (2100, 1500), (2200, 1320),
    ],
    PINK, T, 12, 3,
)
s.line([(2300, 1380), (2200, 1540), (2080, 1680)], 6, T)
s.line([(2370, 1410), (2280, 1550), (2170, 1670)], 6, T)


# --- pagoda, four storeys
def pagoda(cx, base, k):
    f = lambda p, c, w=10, n=0: s.fill(np.array(p, float) * k + [cx, base], c, SAME, w, n)
    l = lambda p, w=5, n=0: s.line(np.array(p, float) * k + [cx, base], w, n=n)
    f([(-430, 10), (-430, -50), (430, -50), (430, 60), (300, 75), (0, 80), (-300, 75)], YELLOW)
    f([(-460, -50), (-460, -88), (460, -88), (460, -50)], RED)
    y = -88
    w = 300
    h = 210
    for i in range(4):
        f([(-w, y), (-w, y - h), (w, y - h), (w, y)], CREAM)
        for x in (-w + 18, w - 18):
            f([(x - 18, y), (x - 18, y - h), (x + 18, y - h), (x + 18, y)], RED, 8)
        d = w * 0.30
        if i == 0:
            f(
                [
                    (-d, y), (-d, y - h * 0.55), (-d * 0.6, y - h * 0.82), (0, y - h * 0.90),
                    (d * 0.6, y - h * 0.82), (d, y - h * 0.55), (d, y),
                ],
                NAVY,
                9,
            )
        else:
            for x in (-w * 0.45, w * 0.45):
                s.ellipse(cx + x * k, base + (y - h * 0.42) * k, h * 0.25 * k, h * 0.25 * k, 0, NAVY, 8)
                l([(x - h * 0.25, y - h * 0.42), (x + h * 0.25, y - h * 0.42)], 4)
                l([(x, y - h * 0.17), (x, y - h * 0.67)], 4)
        yr = y - h
        e = w * 1.62
        g = [DARK_GREEN, DARK_GREEN, DARK_GREEN, DARK_GREEN][i]
        roof = [
            (-e, yr - 46), (-e * 0.92, yr + 16), (-e * 0.5, yr + 34), (0, yr + 38), (e * 0.5, yr + 34),
            (e * 0.92, yr + 16), (e, yr - 46), (e * 0.82, yr - 34), (w * 0.92, yr - 62),
            (w * 0.74, yr - 118), (-w * 0.74, yr - 118), (-w * 0.92, yr - 62), (-e * 0.82, yr - 34),
        ]
        f(roof, GREEN, 10, 1)
        for u in np.linspace(-0.8, 0.8, 9):
            l([(u * w * 0.8, yr - 108), (u * w * 1.0, yr - 50), (u * e * 0.92, yr + 16)], 4, 2)
        l(
            [(-e * 0.94, yr - 6), (-e * 0.5, yr + 12), (0, yr + 16), (e * 0.5, yr + 12), (e * 0.94, yr - 6)],
            8,
            2,
        )
        for sg in (-1, 1):
            s.ellipse(cx + sg * e * 0.97 * k, base + (yr + 34) * k, 15 * k, 20 * k, 0, YELLOW, 7)
        f([(-w * 0.80, yr - 112), (-w * 0.80, yr - 140), (w * 0.80, yr - 140), (w * 0.80, yr - 112)], RED, 8)
        y = yr - 140
        w *= 0.76
        h *= 0.86
    f([(-16, y), (-12, y - 190), (12, y - 190), (16, y)], YELLOW, 8)
    for j, r in enumerate((44, 34, 25)):
        s.ellipse(cx, base + (y - 40 - j * 48) * k, r * k, 13 * k, 0, YELLOW, 7)
    s.ellipse(cx, base + (y - 196) * k, 22 * k, 22 * k, 0, RED, 8)


pagoda(1690, 840, 0.51)
# --- the spout, and the princess under her umbrella
sx, sy = 2960, 850
for sg, dx, dy in ((-1, 250, 400), (1, 250, 400), (-1, 120, 470), (1, 120, 470)):
    c = [
        (sx, sy + 6), (sx + sg * 10, sy - dy * 0.6), (sx + sg * dx * 0.35, sy - dy),
        (sx + sg * dx * 0.85, sy - dy * 0.95), (sx + sg * dx, sy - dy * 0.62),
    ]
    s.tube(c, [26, 26, 30, 30, 20], LIGHT_BLUE, None, lw=9, chunk=8)
s.tube(
    [(sx, sy + 10), (sx, sy - 150), (sx, sy - 300)], [34, 34, 30], LIGHT_BLUE, None, lw=9, chunk=60, cap=False
)
s.line([(sx - 8, sy - 20), (sx - 6, sy - 280)], 6, c=CREAM)
for x, y, r_ in [
    (-250, -170, 22), (-275, -100, 15), (262, -180, 24), (235, -95, 16), (-125, -195, 18), (130, -215, 20),
]:
    x += sx
    y += sy
    s.fill(
        [
            (x, y - r_ * 1.7), (x + r_, y), (x + r_ * 0.7, y + r_), (x, y + r_ * 1.2),
            (x - r_ * 0.7, y + r_), (x - r_, y),
        ],
        LIGHT_BLUE, SAME, 7, 2,
    )
P_ = princess()
MP = place(0.33, 2360, 797, 3, 560, 2370)
s.ellipse(2350, 792, 135, 13, 3, BROWN, 0)
h = apply(MP, [(712, 1580)])[0]
tp = h + [36, -275]
b0 = h + [-8, 50]
s.fill([b0 - [9, 0], b0 + [9, 0], tp + [9, 0], tp - [9, 0]], YELLOW, SAME, 8, 0)
paste(s, P_, MP)
s.ellipse(h[0] + 3, h[1], 9, 13, 0, CREAM, 5)
ux, uy = tp
dome = [
    (ux - 250, uy + 70), (ux - 225, uy - 30), (ux - 120, uy - 110), (ux, uy - 135), (ux + 120, uy - 110),
    (ux + 225, uy - 30), (ux + 250, uy + 70),
]
top = smooth(dome, False, 3)
sc = []
for k in range(5):
    x1 = ux + 250 - 100 * k
    a_ = np.linspace(0, np.pi, 14)
    sc += [(x1 - 50 + 50 * np.cos(v), uy + 70 - 34 * np.sin(v)) for v in a_]
q = np.vstack([top, sc])
s.fill(q, RED, SAME, 10, 0)
um = s.mask(q)
s.clip = um
for k in (1, 3):
    s.tone([(ux, uy - 140), (ux - 250 + 100 * k, uy + 80), (ux - 150 + 100 * k, uy + 80)], YELLOW, SAME, 0)
for k in range(1, 5):
    s.line([(ux, uy - 135), (ux + (-250 + 100 * k) * 0.75, uy - 60), (ux - 250 + 100 * k, uy + 72)], 5)
s.clip = None
s.stroke(q, 10, True)
s.line([(ux, uy - 132), (ux, uy - 175)], 8)
# --- the anchor, just in case
ax, ay = 3420, 2130
s.ellipse(ax, ay + 20, 190, 20, 0, BROWN, 0)
ch, _ = resample(smooth([(3080, 1590), (3130, 1800), (3300, 1900), (ax + 18, ay - 330)], False, 3), 46.0)
for i, p in enumerate(ch):
    d = ch[min(i + 1, len(ch) - 1)] - ch[max(i - 1, 0)]
    an = np.degrees(np.arctan2(d[1], d[0]))
    if i % 2:
        s.ellipse(*p, 30, 8, an, YELLOW, 6)
    else:
        s.ellipse(*p, 32, 17, an, YELLOW, 7)
        s.ellipse(*p, 17, 5, an, BLUE, 4)
R_ = place(1.0, ax, ay, 8)
A = lambda p: apply(R_, p)
s.fill([(-17, -270), (17, -270), (20, 0), (-20, 0)], ORANGE, A, 10, 0)
s.fill([(-105, -222), (105, -222), (105, -190), (-105, -190)], ORANGE, A, 10, 1)
s.fill(
    [
        (-190, -120), (-215, -40), (-150, -55), (-110, -5), (0, 22), (110, -5), (150, -55), (215, -40),
        (190, -120), (125, -105), (135, -85), (80, -42), (0, -28), (-80, -42), (-135, -85), (-125, -105),
    ],
    ORANGE, A, 10, 1,
)
s.ellipse(0, -300, 32, 32, 0, ORANGE, 10, A)
s.ellipse(0, -300, 13, 13, 0, BLUE, 7, A)
# --- what is left of the sea, and somebody thirsty
pts = [
    (610, 2235), (760, 2205), (960, 2200), (1130, 2225), (1180, 2262), (1080, 2300), (860, 2312),
    (670, 2295), (590, 2265),
]
pts = [(x - 70, y + 8) for x, y in pts]
rf = np.random.default_rng(4)
p, _ = resample(np.vstack([smooth(pts, True, 3), smooth(pts, True, 3)[:1]]), 6.0)
un = np.zeros((H, W), np.uint8)
i = 0
while i < len(p):
    r_ = 20 + 18 * rf.random()
    cv2.ellipse(
        un, (int(p[i, 0] * 16), int(p[i, 1] * 16)), (int(r_ * 1.2 * 16), int(r_ * 0.62 * 16)), 0, 0, 360,
        255, -1, cv2.LINE_AA, 4,
    )
    i += max(4, int(r_ * 1.5 / 6))
un = un / np.float32(255)
s.ink(un, CREAM)
outline(s, un, 10)
s.ink(s.mask(smooth(pts, True, 3)), BLUE)
for x, y, w in [(1040, 2255, 70), (760, 2280, 60), (960, 2285, 50)]:
    s.line([(x - w, y), (x - w * 0.3, y - 8), (x + w * 0.3, y + 5), (x + w, y - 3)], 4.5, c=CREAM)
D = dragon()
MD = place(0.46, 500, 2205, 0, 1290, 2240)
s.ellipse(280, 2205, 130, 12, 0, BROWN, 0)
paste(s, D, MD)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.7, SHIFTS[q_][1] * 0.7)
print_sheet(s, "02b_pagoda_whale", seed=5)
