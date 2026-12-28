import cv2
import numpy as np

from lunaire import *

s = Sheet(RED)
GY = 1830
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)


# --- a cloud that watches
def eyecloud(cx, cy, sz, look=0):
    un = np.zeros((H, W), np.uint8)
    for x, y, r_ in [
        (-1.25, 0.12, 0.36), (-0.75, -0.22, 0.50), (0, -0.42, 0.66), (0.78, -0.18, 0.50),
        (1.28, 0.14, 0.34), (0, 0.12, 0.55), (-0.6, 0.18, 0.36), (0.65, 0.18, 0.36),
    ]:
        cv2.circle(
            un, (int((cx + x * sz) * 16), int((cy + y * sz) * 16)), int(r_ * sz * 16), 255, -1, cv2.LINE_AA, 4
        )
    for x0, x1, y_ in [(-0.9, -2.3, 0.40), (0.9, 2.5, 0.36)]:
        t = np.linspace(0, 1, 40)
        q = np.stack([cx + sz * (x0 + (x1 - x0) * t), cy + sz * (y_ + 0.05 * np.sin(t * 4))], 1)
        wv = (sz * 0.13 * (1 - t) ** 0.8)[:, None] * [[0, 1]]
        cv2.fillPoly(
            un, [np.round(np.vstack([q - wv, (q + wv)[::-1]]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4
        )
    s.ink(un.astype(np.float32) / 255, CREAM)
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
    for x, y, r_, fl in [(-1.22, 0.10, 0.22, 1), (1.25, 0.12, 0.21, -1)]:
        tt = np.linspace(0, 1, 44)
        an = 1.2 + tt * 8.2
        s.stroke(
            np.stack(
                [
                    cx + x * sz + fl * r_ * sz * (1 - 0.85 * tt) * np.cos(an),
                    cy + y * sz + r_ * sz * (1 - 0.85 * tt) * np.sin(an),
                ],
                1,
            ),
            7,
        )
    e = np.array(
        [
            (-0.62, -0.10), (-0.36, -0.38), (0, -0.50), (0.36, -0.38), (0.62, -0.10), (0.34, 0.10),
            (0, 0.17), (-0.34, 0.10),
        ]
    ) * sz + [cx, cy]
    s.fill(e, CREAM, SAME, 11, 3)
    s.ellipse(cx + look * sz, cy - 0.16 * sz, 0.27 * sz, 0.27 * sz, 0, BLUE, 9)
    s.ellipse(cx + look * sz, cy - 0.16 * sz, 0.13 * sz, 0.13 * sz, 0, BLACK, 0)
    s.ellipse(cx + look * sz - 0.08 * sz, cy - 0.25 * sz, 0.05 * sz, 0.05 * sz, 0, CREAM, 0)
    s.line(
        np.array([(-0.66, -0.22), (-0.34, -0.52), (0, -0.63), (0.34, -0.52), (0.66, -0.22)]) * sz + [cx, cy],
        8,
    )


eyecloud(1560, 560, 240, -0.12)
# --- the horse on endless legs
sc, ox, oy = 0.80, 540, -125
f = scale_and_move(sc, ox, oy)
MKx = np.float32([[sc, 0, ox], [0, sc, oy]])
K = knight()
cut = ((Y > 1690) & (X < 3330)) | ((Y > 1790))
cut &= ~((X > 3330) & (X < 3480) & (Y < 1800))
kill = ((X < 3060) & (Y > 1610)) | ((X >= 3060) & (X < 3342) & (Y > 1640)) | ((X >= 3332) & (Y > 1795))
K.color[kill] = NOTHING
K.lines[kill] = 0


def leg(top, wd, knees, foot, side):
    """thin leg, several knees too many, tiny hoof"""
    p = [top] + knees + [foot]
    q = smooth(np.array(p, float), False, 3)
    t = np.linspace(0, 1, len(q))
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    q, t = resample(q, 10.0)
    rr = wd * (0.30 + 0.70 * np.exp(-t * 9))
    ks = []
    for k_ in knees:
        i = int(np.argmin(np.hypot(*(q - np.array(k_)).T)))
        ks.append(i)
        rr = rr + wd * 0.17 * np.exp(-(((np.arange(len(q)) - i) * 10 / 26.0) ** 2))
    dd = np.gradient(q, axis=0)
    dd /= np.hypot(dd[:, 0], dd[:, 1])[:, None]
    nn = np.stack([-dd[:, 1], dd[:, 0]], 1)
    A, B = q + nn * rr[:, None], q - nn * rr[:, None]
    s.ink(s.mask(np.vstack([A, B[::-1]])), PALE)
    s.color[s.mask(np.vstack([q + nn * rr[:, None] * 0.1, A[::-1]])) > 0.5] = CREAM
    s.stroke(A, 10)
    s.stroke(B, 10)
    for i in ks:
        s.line([q[i] - [rr[i] * 0.6, 6], q[i] + [0, 9], q[i] + [rr[i] * 0.6, -6]], 4, n=1)
    x, y = foot
    s.fill(
        [
            (x - 24, y - 46), (x + 24, y - 46), (x + 42, y + 6), (x + 40, y + 16), (x - 52, y + 16),
            (x - 46, y - 4),
        ],
        LIGHT_BLUE, SAME, 9, 1,
    )


legs = [
    ((2728, 1600), 43, [(2585, 1290), (2628, 1640)], (2570, 2070)),
    ((2966, 1590), 37, [(2790, 1330), (2850, 1700)], (2800, 2150)),
    ((3392, 1850), 44, [(3278, 1540), (3205, 1760)], (3260, 2120)),
    ((3626, 1765), 44, [(3560, 1500), (3470, 1810)], (3530, 2170)),
]
SHD = [(2570, 2086, 120), (2800, 2166, 120), (3260, 2136, 130), (3530, 2186, 130)]
for x, y, w in SHD:
    s.ellipse(x + 20, y, w, 17, 0, BROWN, 0)
for tp, w, kn, ft in legs:
    leg(tuple(f([tp])[0] - [0, 26]), w * sc, kn, ft, 1)
s.fill(
    f([(2740, 1500), (2775, 1625), (2850, 1668), (2925, 1650), (2960, 1560), (2960, 1480)]), PALE, SAME, 10, 2
)
hq = f(
    [
        (2975, 1500), (3000, 1640), (3060, 1678), (3200, 1696), (3285, 1755), (3345, 1860), (3368, 2010),
        (3414, 2010), (3440, 1840), (3470, 1600),
    ]
)
s.fill(hq, PALE, SAME, 10, 2)
q_ = f([(3391, 2003)])[0]
s.ink(
    s.mask(
        np.array(
            [
                (q_[0] - 11, q_[1] - 26),
                (q_[0] + 11, q_[1] - 26),
                (q_[0] + 9, q_[1] + 16),
                (q_[0] - 9, q_[1] + 16),
            ]
        )
    ),
    PALE,
)
# the limp lance goes behind the horse's neck
hand = f([(2850, 925)])[0]
D = dragon()
D.fill([(1285, 1672), (1390, 1738), (1520, 1690), (1532, 1730), (1395, 1788), (1295, 1722)], RED, SAME, 9, 2)
D.ellipse(1392, 1800, 24, 24, 0, YELLOW, 8)
MD = place(0.52, 1610, 2160, 0, 1450, 2240)
s.ellipse(1590, 2172, 430, 26, 0, BROWN, 0)
paste(s, D, MD)
nz = apply(MD, [(1625, 1838)])[0]
s.tube(
    [
        tuple(hand),
        (2620, 700), (2470, 850), (2360, 960), (2270, 1130), (2360, 1260), (2480, 1170), (2420, 1040),
        (2270, 1060), (2160, 1210), (2200, 1400), (2150, 1560), (2000, 1600), (1900, 1720),
        tuple(nz + [60, -60]),
        tuple(nz + [4, 0]),
    ],
    [17] * 8,
    YELLOW,
    None,
    rings=0,
    lw=9,
    cap=False,
    chunk=8,
)
paste(s, K, MKx)
# --- teapot for a head
hx, hy = f([(3035, 715)])[0]


def pot(T):
    s.fill(
        [(-215, -40), (-262, -120), (-330, -150), (-352, -128), (-300, -70), (-250, 40), (-180, 90)],
        CREAM, T, 10, 2,
    )  # spout
    t = np.linspace(-1.5, 1.5, 16)
    s.tube(
        np.stack([122 + 186 * np.cos(t), -6 + 104 * np.sin(t)], 1),
        [17] * 4,
        CREAM,
        None,
        lw=9,
        T=T,
        cap=False,
        chunk=8,
    )
    s.fill(
        [
            (-150, -105), (-205, -30), (-205, 60), (-140, 125), (0, 145), (140, 125), (205, 60),
            (205, -30), (150, -105), (0, -125),
        ],
        CREAM, T, 11, 3,
    )
    s.fill([(-125, -112), (-100, -160), (0, -182), (100, -160), (125, -112), (0, -98)], BLUE, T, 10, 2)
    s.ellipse(0, -198, 24, 24, 0, CREAM, 9, T)
    s.line([(-170, 85), (-60, 112), (60, 112), (170, 85)], 5, T, c=BLUE)
    s.line([(-165, -70), (-50, -92), (60, -92), (165, -70)], 5, T, c=BLUE)
    # the same calm face as before, painted on the porcelain
    for x in (-85, 35):
        s.line([(x - 34, -8), (x - 10, 10), (x + 16, 8), (x + 36, -10)], 5.5, T)
        s.line([(x - 34, -42), (x, -56), (x + 34, -42)], 4.5, T)
    s.line([(-28, -4), (-44, 34), (-26, 42)], 4.5, T)
    s.fill([(-52, 66), (-22, 58), (8, 66), (-20, 80)], RED, T, 0, 1)
    s.ellipse(-112, 40, 24, 15, 0, LIGHT_PINK, 0, T)
    s.ellipse(72, 40, 24, 15, 0, LIGHT_PINK, 0, T)


rt = np.radians(-6)
PT = lambda p: np.asarray(p, float) @ np.array(
    [[np.cos(rt), np.sin(rt)], [-np.sin(rt), np.cos(rt)]]
) * 0.92 + [hx - 10, hy - 72]
pot(PT)
sp = PT([(-342, -140)])[0]
for d_ in (0, 1):
    s.line(
        [
            sp + [-10, -22 - 20 * d_],
            sp + [-60 - 30 * d_, -90],
            sp + [-10 - 40 * d_, -160],
            sp + [-70 - 30 * d_, -240],
        ],
        5.5,
        c=CREAM,
    )
# --- the princess with a moon for a head
P_ = princess(False)
MP = np.float32([[1.0, 0, 60], [0, 1.0, -165]])
s.ellipse(420, 2208, 420, 26, 0, BROWN, 0)
paste(s, P_, MP)
mx, my, mr = 640, 765, 300
s.ellipse(mx, my, mr, mr, 0, CREAM, 12)
for x, y, a, b in [
    (-150, -150, 52, 40), (150, -190, 34, 26), (205, 40, 30, 38), (-40, -235, 24, 17), (-215, 30, 22, 30),
    (90, 215, 46, 26),
]:
    s.ellipse(mx + x, my + y, a, b, 20, PALE, 6)
sleeping_face(s, mx, my + 6, mr * 0.95, 0.95, mouth="smile")
h = apply(MP, [(690, 1612)])[0]
g = apply(MD, [(1292, 1698)])[0]
s.line([h, h + [120, 240], (h + g) / 2 + [-30, 120], g + [-90, 20], g], 5.5)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.7, SHIFTS[q_][1] * 0.7)
print_sheet(s, "00b_teapot_and_moon", seed=7)
