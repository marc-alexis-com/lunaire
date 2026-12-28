import numpy as np

from lunaire import *

s = Sheet(RED)
GY = 1960
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
rng = np.random.default_rng(8)


def bird(x, y, sz, ang, c, c2, up=1.0, det=1.0, neck=1.0):
    """a crane seen from the side; local axis +x = where it flies, y down; mirrored so that the back stays on top"""
    a = np.radians(ang)
    fy = -1 if np.cos(a) < 0 else 1

    def T(p):
        p = np.asarray(p, float) * [1, fy] * sz / 100
        return np.stack(
            [x + p[:, 0] * np.cos(a) - p[:, 1] * np.sin(a), y + p[:, 0] * np.sin(a) + p[:, 1] * np.cos(a)], 1
        )

    lw = np.clip(sz / 13, 6, 11)
    u = up
    # far wing
    s.fill(
        [
            (28, -6), (38, -50 * u), (20, -100 * u), (-12, -138 * u), (-16, -104 * u), (-34, -104 * u),
            (-30, -76 * u), (-44, -70 * u), (-34, -44 * u), (-26, -8),
        ],
        c2, T, lw, 2,
    )
    # tail
    s.fill(
        [(-40, -8), (-78, -20), (-104, -14), (-94, -2), (-108, 8), (-84, 12), (-40, 12)],
        BLACK if det > 0.8 else c2,
        T, lw, 1,
    )
    # body + neck + head
    s.fill(
        [
            (-52, -2), (-20, -17), (24, -17), (52, -16), (82, -25), (104, -29), (116, -17), (104, -5),
            (84, -5), (60, 5), (34, 14), (-14, 17), (-46, 8),
        ],
        c,
        T,
        lw * 0.8,
        2,
    )
    s.fill([(108, -20), (142, -14), (108, -10)], YELLOW, T, lw * 0.8, 0)
    if det > 0.6:
        s.tone([(92, -30), (106, -30), (112, -19), (94, -19)], PINK if c != PINK else CREAM, T, 1)
    s.ellipse(103, -15, 1.9, 1.9, 0, BLACK, 0, T)
    # near wing
    w = [
        (30, -4), (26, -40 * u), (-6, -92 * u), (-58, -126 * u), (-54, -98 * u), (-78, -98 * u),
        (-66, -74 * u), (-84, -66 * u), (-62, -48 * u), (-66, -34 * u), (-34, -8), (0, 6),
    ]
    s.fill(w, c, T, lw, 2)
    if det > 0.8:
        s.tone(
            [
                (-14, -96 * u), (-58, -126 * u), (-54, -98 * u), (-78, -98 * u), (-66, -74 * u),
                (-84, -66 * u), (-62, -48 * u), (-44, -60 * u), (-34, -80 * u),
            ],
            BLACK, T, 1,
        )
    for q in [
        [(14, -14), (-10, -60 * u), (-38, -88 * u)],
        [(4, -8), (-24, -48 * u), (-52, -68 * u)],
        [(-6, -4), (-30, -30 * u), (-52, -42 * u)],
    ]:
        s.line(q, lw * 0.45, T, n=1)


# --- the train: strips of cloth that leave as birds
MP = place(1.0, 3150, 2210, 0, 560, 2370)
sh = lambda x, y, rx: s.ellipse(x, y, rx, rx * 0.075, 0, BROWN, 0)
sh(2900, 2215, 560)
O1, O2 = np.array([3010, 1560.0]), np.array([3050, 2150.0])
NS = 11
ends = [
    (1950, 330, -168), (1520, 560, -172), (2130, 640, -160), (1640, 860, 176), (1130, 930, -176),
    (2060, 1060, -170), (1500, 1190, -178), (1090, 1345, 178), (1900, 1440, -172), (1330, 1580, -174),
    (1800, 1790, -174),
]
order = range(NS)


def strip(i):
    u = i / (NS - 1)
    st = O1 * (1 - u) + O2 * u
    ex, ey, an = ends[i]
    e = np.array([ex, ey], float)
    av = np.array([np.cos(np.radians(an)), np.sin(np.radians(an))])
    L = np.hypot(*(e - st))
    P1 = st + [-760 + 160 * u, 300 * (1 - u) + 70]
    P2 = e - av * L * 0.42
    q = np.linspace(0, 1, 14)[:, None]
    st = st + [70, 0]
    return [
        tuple(v) for v in (1 - q) ** 3 * st + 3 * q * (1 - q) ** 2 * P1 + 3 * q * q * (1 - q) * P2 + q**3 * e
    ]


for i in range(NS):
    c, sd = (PINK, LIGHT_PINK) if i % 2 else (LIGHT_PINK, PINK)
    s.tube(strip(i), [52, 86, 96, 84, 62, 40, 20, 9], c, sd, lw=10, cap=False, side=-1 if i % 2 else 1)
    k = np.array(strip(i))
    for o, w in [(26, 6), (-22, 5)]:
        s.line(k[:9] + np.array([[0, o * v] for v in (1, 1.2, 1.3, 1.3, 1.2, 1, 0.8, 0.5, 0.2)]), w)
for i in range(NS):
    x, y, an = ends[i]
    far = np.clip((2200 - x) / 1300, 0, 1)
    sz = 128 + 22 * far
    a = np.radians(an)
    bird(
        x + np.cos(a) * sz * 0.9,
        y + np.sin(a) * sz * 0.9,
        sz,
        an,
        LIGHT_PINK if i % 2 else PINK,
        PINK if i % 2 else LIGHT_PINK,
        up=[1, 0.7, 1.05][i % 3],
        det=0.5,
    )
# --- and the free ones
for x, y, sz, an, u in [
    (1330, 250, 150, -170, 1), (900, 520, 165, -174, 0.75), (620, 980, 175, 178, 1.05),
    (420, 300, 190, -172, 1.0), (330, 700, 170, 176, 0.7),
]:
    bird(x, y, sz, an, LIGHT_PINK if x > 1000 else CREAM, PINK if x > 1000 else PALE, u, 1.0)
P_ = princess(True)
ed = [(486, 1330), (420, 1620), (392, 1760), (385, 1900), (376, 1985), (400, 2100), (440, 2220), (480, 2330)]
cut = (X < np.interp(Y, [q[1] for q in ed], [q[0] for q in ed])) & (Y > 1760)
P_.color[cut] = NOTHING
P_.lines[cut] = 0
P_.line([(392, 1745)] + ed[3:] + [(490, 2350)], 6.5)
paste(s, P_, MP)
# --- knight with an umbrella
K = knight()
MK = place(0.40, 700, 2200, 0, 3560, 2205)
sh(600, 2205, 230)
h = apply(MK, [(2815, 900)])[0]
tp = h + [30, -430]
s.fill([h + [-7, 0], h + [7, 0], tp + [7, 0], tp + [-7, 0]], YELLOW, SAME, 6, 0)
t = np.linspace(np.pi, 2 * np.pi, 40)
dome = np.stack([tp[0] + 270 * np.cos(t), tp[1] + 110 + 190 * np.sin(t)], 1)
sc = []
for j in range(5):
    v = np.linspace(0, np.pi, 12)
    sc += [(tp[0] + 270 - 108 * j - 54 + 54 * np.cos(v_), tp[1] + 110 - 26 * np.sin(v_)) for v_ in v]
s.fill(np.vstack([dome, sc]), BLUE, SAME, 10, 0)
g1 = [
    (tp[0], tp[1] - 80),
    (tp[0] - 110, tp[1] - 10),
    (tp[0] - 162, tp[1] + 110),
    (tp[0] - 108, tp[1] + 84),
    (tp[0] - 54, tp[1] + 110),
    (tp[0] - 30, tp[1] + 0),
]
g2 = [(2 * tp[0] - x, y) for x, y in g1]
for g in (g1, g2):
    s.tone(g, CREAM, SAME, 0)
    s.line(g[:3], 5, n=2)
    s.line([g[4], g[5], g[0]], 5, n=2)
s.ellipse(tp[0], tp[1] - 92, 13, 16, 0, YELLOW, 7)

paste(s, K, MK, kw=3)
print_sheet(s, "05b_train_of_birds", seed=6)
