import cv2
import numpy as np

from lunaire import *

s = Sheet(RED)
DX = 225
HNX = scale_and_move(1, DX, 0)
# --- the Earth, asleep, seen from the moon; it dribbles its ocean
ex, ey, er = 2010 + DX, 640, 455
s.ellipse(ex, ey, er, er, 0, BLUE, 12)
em = s.mask(
    np.stack(
        [
            ex + (er - 3) * np.cos(np.linspace(0, 6.283, 300)),
            ey + (er - 3) * np.sin(np.linspace(0, 6.283, 300)),
        ],
        1,
    )
)
s.clip = em
for q in [
    [
        (1560, 420), (1640, 330), (1760, 300), (1830, 350), (1800, 430), (1720, 470), (1700, 560),
        (1620, 600), (1540, 560),
    ],
    [
        (2130, 190), (2300, 240), (2420, 400), (2480, 560), (2380, 560), (2300, 470), (2200, 440),
        (2150, 330), (2060, 260),
    ],
    [(2320, 760), (2420, 720), (2500, 800), (2440, 930), (2330, 950), (2280, 860)],
]:
    s.fill(q, GREEN, HNX, 8, 3)
s.clip = None
s.ellipse(ex, ey, er, er, 0, BLUE, 0) if False else None
s.stroke(
    np.stack([ex + er * np.cos(np.linspace(0, 6.283, 400)), ey + er * np.sin(np.linspace(0, 6.283, 400))], 1),
    12,
    True,
)
sleeping_face(s, ex, ey + 10, er * 0.95, 1.15, mouth="o")
# night cap
s.fill(
    [
        (1640, 395), (1720, 250), (1870, 130), (2060, 85), (2230, 110), (2380, 190), (2560, 260),
        (2690, 400), (2680, 520), (2600, 470), (2500, 410), (2390, 390), (2300, 330), (2010, 290),
        (1760, 370),
    ],
    CREAM, HNX, 11, 2,
)
for q in [
    [(1740, 235), (1840, 160), (1930, 300), (1800, 350)],
    [(1990, 95), (2110, 85), (2160, 300), (2040, 290)],
    [(2270, 130), (2390, 200), (2400, 385), (2320, 335)],
    [(2500, 220), (2590, 270), (2560, 440), (2490, 400)],
]:
    s.tone(q, PINK, HNX, 1)
s.fill(
    [
        (1600, 420), (1680, 340), (1850, 270), (2020, 245), (2200, 265), (2340, 325), (2370, 390),
        (2320, 410), (2180, 345), (2010, 325), (1850, 350), (1710, 420), (1640, 480),
    ],
    CREAM, HNX, 11, 2,
)
s.ellipse(2655 + DX, 535, 62, 60, 0, CREAM, 11)
arc_line(s, 2655 + DX, 535, 34, 32, 20, 300, 5)
# --- ground of the moon
hx = np.linspace(-200, 4040, 60)
hy = 1905 + 170 * ((hx - 1920) / 1920) ** 2
s.fill(np.vstack([np.stack([hx, hy], 1), [(4100, 2700), (-200, 2700)]]), YELLOW, SAME, 11, 0)
for x, y, r_ in [
    (3350, 2130, 150), (3010, 2310, 190), (3690, 2310, 120), (2760, 2020, 60), (160, 2250, 110),
    (3080, 2010, 60), (700, 2330, 170),
]:
    crater(s, x, y, r_)
# --- cave open on the cosmos
s.fill(
    [
        (-60, 240), (120, 170), (330, 240), (480, 300), (560, 420), (720, 520), (790, 690), (930, 840),
        (940, 1010), (1060, 1200), (1080, 1420), (1200, 1640), (1330, 1960), (1000, 2000), (-60, 2060),
        (-700, 2060), (-700, 240),
    ],
    LIGHT_PINK, SAME, 11, 1,
)
arch = smooth(
    [
        (150, 2100), (110, 1700), (130, 1240), (210, 900), (350, 680), (520, 660), (690, 800), (810, 1050),
        (890, 1350), (960, 1680), (1010, 2000), (600, 2150),
    ],
    True,
    3,
)
s.tone(
    [
        (60, 2100), (20, 1700), (40, 1200), (130, 820), (310, 580), (540, 560), (760, 740), (900, 1020),
        (980, 1340), (1060, 1660), (1110, 1980),
    ],
    PURPLE,
)
for l_, w in [
    ([(60, 1000), (150, 600), (300, 300)], 6),
    ([(480, 300), (640, 560), (820, 800)], 5.5),
    ([(720, 520), (880, 860), (1010, 1200), (1110, 1600)], 5.5),
    ([(330, 240), (470, 430)], 5),
]:
    s.line(l_, w)
am = s.mask(arch) * (Y < 1965)
s.ink(am, NAVY)
s.clip = smoothstep(0.4, 0.6, am)
s.ellipse(345, 1010, 72, 72, 0, YELLOW, 8)
s.line([(225, 1062), (265, 1072), (375, 1026), (470, 950), (478, 930)], 11)
s.line([(229, 1060), (265, 1067), (375, 1022), (468, 948)], 5.5, c=CREAM)
for x, y, r_ in [
    (300, 900, 8), (420, 800, 6), (250, 1200, 9), (700, 1150, 8), (820, 1300, 7), (330, 1420, 6),
    (520, 1330, 8), (790, 1550, 8), (200, 1600, 7), (640, 1500, 6), (900, 1720, 8), (430, 1650, 7),
]:
    s.ellipse(x, y, r_, r_, 0, CREAM, 0)
s.clip = None
ed = blur(
    (
        cv2.morphologyEx(
            (am > 0.5).astype(np.uint8),
            cv2.MORPH_GRADIENT,
            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)),
        )
        > 0
    ).astype(np.float32),
    1.4,
)
s.lines = np.maximum(s.lines, ed)
# --- the ocean runs from the sleeper's mouth
mx, my = ex + er * 0.02, ey + er * 0.45 + 10
sea = [
    (x_ + DX * 0.8, y_)
    for x_, y_ in [
        (1500, 2060), (1720, 2010), (1900, 1985), (2150, 1990), (2420, 2050), (2560, 2140), (2380, 2230),
        (2100, 2290), (1800, 2280), (1520, 2210), (1430, 2130),
    ]
]


def foam(pts, seed, lo=30, hi=62):
    rf = np.random.default_rng(seed)
    p, t = resample(np.vstack([smooth(pts, True, 3), smooth(pts, True, 3)[:1]]), 6.0)
    un = np.zeros((H, W), np.uint8)
    i = 0
    big = []
    while i < len(p):
        r_ = lo + (hi - lo) * rf.random()
        cv2.ellipse(
            un, (int(p[i, 0] * 16), int(p[i, 1] * 16)), (int(r_ * 1.2 * 16), int(r_ * 0.62 * 16)), 0, 0,
            360, 255, -1, cv2.LINE_AA, 4,
        )
        if r_ > hi * 0.8 and p[i, 1] > 2100:
            big.append((p[i, 0], p[i, 1] + r_ * 0.1, r_ * 0.42))
        i += max(4, int(r_ * 1.5 / 6))
    um = un.astype(np.float32) / 255
    s.ink(um, CREAM)
    s.lines = np.maximum(
        s.lines,
        blur(
            (
                cv2.morphologyEx(
                    (un > 127).astype(np.uint8),
                    cv2.MORPH_GRADIENT,
                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)),
                )
                > 0
            ).astype(np.float32),
            1.4,
        ),
    )
    s.ink(s.mask(smooth(pts, True, 3)), BLUE)
    for x_, y_, r_ in big:
        tt = np.linspace(0, 1, 40)
        an = -2.6 + tt * 7.8
        s.stroke(
            np.stack(
                [x_ + r_ * (1 - 0.8 * tt) * np.cos(an), y_ + r_ * 0.75 * (1 - 0.8 * tt) * np.sin(an)], 1
            ),
            6,
        )


foam(sea, 4)
L_ = [
    (mx - 22, my + 16), (mx - 40, my + 200), (mx - 10, my + 520), (mx - 60, my + 850),
    (mx - 120, my + 1120), (mx - 210, 2075),
]
R_ = [
    (mx + 26, my + 16), (mx + 48, my + 180), (mx + 80, my + 520), (mx + 60, my + 850),
    (mx + 110, my + 1130), (mx + 210, 2075),
]
A_, B_ = smooth(L_, False, 3), smooth(R_, False, 3)
s.ink(s.mask(np.vstack([A_, B_[::-1]])), BLUE)
s.stroke(A_[:-6], 11)
s.stroke(B_[:-6], 11)
for u, w, c in [(0.25, 5, CREAM), (0.5, 4, None), (0.75, 5, LIGHT_BLUE)]:
    q = np.array(L_) * (1 - u) + np.array(R_) * u
    s.line(q[(1 if u != 0.5 else 0) :], w, c=c)
for x, y, w in [
    (x_ + DX * 0.8, y_, w_)
    for x_, y_, w_ in [
        (1700, 2120, 120), (2250, 2110, 130), (1950, 2200, 150), (2150, 2170, 80), (1640, 2190, 70),
    ]
]:
    s.line([(x - w, y), (x - w * 0.4, y - 12), (x + w * 0.3, y + 8), (x + w, y - 4)], 4.5, c=CREAM)
# --- everybody floats: shadows stay on the ground
D, Pp, K = dragon(), princess(), knight()


def shadow(x, y, rx):
    (
        s.fill(
            np.stack(
                [
                    x + rx * np.cos(np.linspace(0, 6.283, 80)),
                    y + rx * 0.13 * np.sin(np.linspace(0, 6.283, 80)),
                ],
                1,
            ),
            DARK_GREEN, SAME, 0, 0,
        )
        if False
        else s.ellipse(x, y, rx, rx * 0.13, 0, BROWN, 0)
    )


shadow(1130, 2225, 330)
shadow(3150, 2215, 330)
shadow(330, 2290, 190)


# the train drifts upward
def lift_train(o):
    u = np.clip((470 - X) / 470, 0, 1) * smoothstep(1500, 1900, Y)
    # inverse map: the further left, the higher the cloth
    dy = 620 * np.clip((430 - X) / 430, 0, 1) ** 1.5
    mx_, my_ = X, Y + dy * smoothstep(1250, 1700, Y + dy)
    n = Sheet(NOTHING)
    cc = np.full((H, W), NOTHING, np.uint8)
    best = np.zeros((H, W), np.float32)
    for c in np.unique(o.color):
        if c == NOTHING:
            continue
        v = blur(cv2.remap((o.color == c).astype(np.float32), mx_, my_, cv2.INTER_LINEAR), 0.8)
        u_ = (v > best) & (v > 0.4)
        best[u_] = v[u_]
        cc[u_] = c
    n.color = cc
    n.lines = cv2.remap(o.lines, mx_, my_, cv2.INTER_LINEAR)
    return n


Pp = lift_train(Pp)
MD = place(0.76, 1250, 1262, 6, 1400, 1500)
MK = place(0.80, 3160, 1130, 14, 3250, 1400)
MP = place(0.80, 560, 1560, -5, 600, 1700)
# lance follows both
a = apply(MD, [(1628, 1844)])[0]
b = apply(MK, [(2850, 925)])[0]
v = (b - a) / np.hypot(*(b - a))
n_ = np.array([-v[1], v[0]]) * 9
paste(s, D, MD)
s.fill([a - n_, a + n_, b + n_, b - n_], YELLOW, SAME, 9, 0)
paste(s, K, MK)
paste(s, Pp, MP)
h = apply(MP, [(686, 1615)])[0]
g = apply(MD, [(1390, 2000)])[0]
s.line([h, h + [60, 130], (h + g) / 2 + [-40, 240], g + [-120, 60], g], 4.5)
print_sheet(s, "00a_sleeping_earth")
