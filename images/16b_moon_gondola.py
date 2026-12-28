import cv2
import numpy as np

from _travel import *

s = Sheet(NAVY)
stars(
    s,
    [
        (300, 260, 46), (700, 520, 9), (980, 210, 11), (1500, 430, 9), (2950, 300, 52), (2520, 190, 9),
        (3380, 560, 10), (3640, 240, 9), (3560, 900, 34), (3200, 1000, 9), (180, 820, 10), (1230, 760, 34),
        (2750, 620, 9), (2050, 140, 9), (500, 1000, 8), (3700, 1300, 10), (3130, 1330, 8), (880, 900, 8),
    ],
)
WY = 1890


# --- the Milky Way, foaming
def river(y0, c, seed, lo, hi, curls=True):
    rf = np.random.default_rng(seed)
    un = np.zeros((H, W), np.uint8)
    un[y0 + 20 :] = 255
    x = -40
    big = []
    while x < W + 100:
        r_ = lo + (hi - lo) * rf.random()
        cv2.ellipse(un, (int(x), int(y0 + 20)), (int(r_ * 1.25), int(r_ * 0.75)), 0, 0, 360, 255, -1)
        if r_ > lo + 0.55 * (hi - lo):
            big.append((x, y0 + 22, r_ * 0.5))
        x += r_ * 1.75
    s.ink(blur(un.astype(np.float32) / 255, 1.0), c)
    s.lines = np.maximum(
        s.lines,
        blur(
            (
                cv2.morphologyEx(
                    (un > 127).astype(np.uint8),
                    cv2.MORPH_GRADIENT,
                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (12, 12)),
                )
                > 0
            ).astype(np.float32),
            1.4,
        ),
    )
    for x_, y_, r_ in big:
        tt = np.linspace(0, 1, 40)
        an = -2.6 + tt * 7.8
        s.stroke(
            np.stack(
                [x_ + r_ * (1 - 0.8 * tt) * np.cos(an), y_ + r_ * 0.75 * (1 - 0.8 * tt) * np.sin(an)], 1
            ),
            7,
        )


river(WY - 70, LIGHT_BLUE, 3, 60, 110)
# --- dragon bathing: humps behind the front wave
A = dict(shade=DARK_GREEN, belly=None, scales=60, lw=11, ringw=4.5)
DD = scale_and_move(1, -120, 0)
s.tube(
    [(3010, 2100), (3030, 1800), (3160, 1660), (3290, 1800), (3310, 2100)], [88] * 6, GREEN, side=1, T=DD, **A
)
s.tube(
    [(2790, 2100), (2800, 1880), (2860, 1800), (2920, 1880), (2930, 2100)], [46] * 6, GREEN, side=1, T=DD, **A
)
s.tube(
    [(3420, 2100), (3440, 1760), (3500, 1560), (3560, 1500)], [100, 104, 100, 96], GREEN, side=1, T=DD, **A
)
HT = scale_and_move(0.50, 3300, 1230)
for q in [
    [(150, 300), (60, 220), (-40, 240), (-120, 160), (20, 120), (170, 190)],
    [(150, 420), (40, 400), (-50, 470), (-130, 440), (0, 340), (130, 330)],
    [(190, 160), (130, 60), (30, 20), (-20, -60), (120, -40), (240, 70)],
]:
    s.fill(q, YELLOW, HT, 10, 2)
dragon_head(s, HT, 0.85)
# --- crescent gondola
cx = 1960
tl, tr = np.array([1010, 930.0]), np.array([2910, 930.0])


def arc(a, b, dep):  # arc from a to b sagging by dep
    h_ = np.hypot(*(b - a)) / 2
    R_ = (h_ * h_ + dep * dep) / (2 * dep)
    m = (a + b) / 2
    c = m + [0, dep - R_]
    th = np.arcsin(min(1, h_ / R_))
    if dep > h_:
        th = np.pi - th
    t = np.linspace(-th, th, 200)
    return np.stack([c[0] + R_ * np.sin(t), c[1] + R_ * np.cos(t)], 1)


o, i = arc(tl, tr, 1100), arc(tl, tr, 560)
IB = 930 + 560
poly = np.vstack([o, i[::-1]])
s.fill(poly, YELLOW, SAME, 0, 0)
s.ink(s.mask(np.vstack([o, arc(tl, tr, 990)[::-1]])), ORANGE)
s.stroke(poly, 12, True)
for u, v, a, b in [
    (1240, 1440, 54, 40), (1390, 1620, 34, 26), (2620, 1500, 56, 42), (2480, 1690, 30, 22),
    (1130, 1210, 26, 34), (2790, 1260, 28, 38), (2150, 1640, 30, 22), (2360, 1560, 22, 16),
]:
    s.ellipse(u, v, a, b, -20, ORANGE, 6)
sleeping_face(s, cx - 215, IB + 200, 220, 1.05, mouth="smile")
# --- tow rope, the knight on water skis
K = knight()
sc = 0.43
KX, KY = 560, 1880
MK = mir(sc, KX, KY, 3560, 2200)
hand = apply(MK, [(2850, 925)])[0]
hook = np.array([1035, 1060.0])
paste(s, princess(True), place(0.66, cx - 60, IB + 2, 0, 560, 2360))
MP = place(0.66, cx - 60, IB + 2, 0, 560, 2360)
h = apply(MP, [(705, 1600)])[0]
# --- front wave
river(WY + 95, CREAM, 8, 80, 150)
sk = [
    (KX - 150, KY - 2), (KX + 420, KY - 2), (KX + 560, KY - 20), (KX + 650, KY - 100), (KX + 674, KY - 84),
    (KX + 590, KY + 18), (KX + 440, KY + 36), (KX - 150, KY + 34),
]
for dx, dy in [(60, -34), (0, 30)]:
    s.fill(np.array(sk) + [dx - 60, dy + 20], RED, SAME, 10, 2)
paste(s, K, mir(sc, KX, KY + 18, 3560, 2200))
s.line([hand + [0, 18], (hand + hook) / 2 + [0, 70], hook], 13)
s.line([hand + [0, 18], (hand + hook) / 2 + [0, 70], hook], 6.5, c=CREAM)
s.fill([(1010, 1040), (1070, 1050), (1062, 1086), (1004, 1074)], RED, SAME, 8, 1)
# --- the oar
a = h + np.array([26, -540])
b = h + np.array([0, 950])
v = (b - a) / np.hypot(*(b - a))
n = np.array([-v[1], v[0]])
s.fill([a - n * 13, a + n * 13, b + n * 13, b - n * 13], BROWN, SAME, 10, 0)
s.ellipse(*a, 24, 24, 0, YELLOW, 9)
s.fill(
    [
        b - v * 60 - n * 16,
        b - v * 60 + n * 16,
        b + v * 40 + n * 62,
        b + v * 210 + n * 66,
        b + v * 250,
        b + v * 210 - n * 66,
        b + v * 40 - n * 62,
    ],
    RED, SAME, 11, 2,
)
s.line([b, b + v * 200], 5, n=0)
s.fill(
    [
        (h[0] - 22, h[1] - 16),
        (h[0] + 16, h[1] - 24),
        (h[0] + 30, h[1] - 2),
        (h[0] + 20, h[1] + 20),
        (h[0] - 18, h[1] + 18),
    ],
    CREAM, SAME, 7, 2,
)
for q in (-4, 8):
    s.line([(h[0] - 6, h[1] + q), (h[0] + 24, h[1] + q - 3)], 3, n=0)
# foam round the oar, ripples
bl = b + v * 150
for q, w in [((bl[0] - 110, 2150), 70), ((bl[0] + 10, 2175), 86), ((bl[0] + 130, 2150), 66)]:
    s.ellipse(*q, w, w * 0.5, 0, CREAM, 10)
s.fill(
    [(bl[0] - 170, 2160), (bl[0] + 190, 2160), (bl[0] + 220, 2230), (bl[0] - 200, 2230)], CREAM, SAME, 0, 1
)
for x, y, w in [
    (330, 2200, 190), (900, 2300, 240), (1500, 2180, 170), (2100, 2310, 260), (2850, 2230, 190),
    (3450, 2310, 220), (3600, 2150, 120), (250, 2350, 110),
]:
    s.line([(x - w, y), (x - w * 0.4, y - 16), (x + w * 0.3, y + 12), (x + w, y - 6)], 7, c=LIGHT_BLUE)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.6, SHIFTS[q_][1] * 0.6)
print_sheet(s, "16b_moon_gondola", seed=5)
