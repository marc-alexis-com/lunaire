import numpy as np

from _games import *

s = Sheet(LIGHT_BLUE)
GY = 1790
hx = np.linspace(-200, 4040, 60)
s.fill(
    np.vstack([np.stack([hx, GY + 30 * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
    YELLOW, SAME, 11, 0,
)
A0 = np.array([480.0, 2092.0])
B0 = np.array([3560.0, 1015.0])
u = (B0 - A0) / np.hypot(*(B0 - A0))
n = np.array([u[1], -u[0]])
n = n if n[1] < 0 else -n
at = lambda t, h=0: A0 + (B0 - A0) * t + n * h
s.ellipse(2920, 2110, 420, 34, 0, BROWN, 0)
s.ellipse(1950, 2168, 430, 32, 0, BROWN, 0)
s.ellipse(600, 2128, 400, 24, 0, BROWN, 0)
# teapot fulcrum
tx, ty = at(0.47)


def pot(T):
    s.fill(
        [(-215, -40), (-262, -120), (-330, -150), (-352, -128), (-300, -70), (-250, 40), (-180, 90)],
        CREAM, T, 10, 2,
    )
    t = np.linspace(-1.95, 1.95, 18)
    s.tube(
        np.stack([122 + 186 * np.cos(t), -6 + 104 * np.sin(t)], 1),
        [27] * 4,
        CREAM,
        None,
        lw=10,
        T=T,
        cap=False,
        chunk=8,
    )
    s.fill(
        [
            (-150, -105), (-205, -30), (-205, 60), (-140, 125), (0, 145), (140, 125), (205, 60),
            (205, -30), (150, -105), (0, -125),
        ],
        CREAM, T, 12, 3,
    )
    s.fill([(-125, -112), (-100, -160), (0, -182), (100, -160), (125, -112), (0, -98)], BLUE, T, 11, 2)
    s.ellipse(0, -198, 24, 24, 0, CREAM, 10, T)
    s.line([(-170, 85), (-60, 112), (60, 112), (170, 85)], 8, T, c=BLUE)
    s.line([(-165, -70), (-50, -92), (60, -92), (165, -70)], 8, T, c=BLUE)
    for x in (-75, 55):
        s.line([(x - 34, -8), (x - 10, 10), (x + 16, 8), (x + 36, -10)], 8, T)
        s.line([(x - 34, -42), (x, -56), (x + 34, -42)], 7, T)
    s.line([(-8, -4), (-24, 34), (-6, 42)], 7, T)
    s.fill([(-32, 70), (-2, 62), (28, 70), (0, 84)], RED, T, 0, 1)
    s.ellipse(-112, 40, 24, 15, 0, LIGHT_PINK, 0, T)
    s.ellipse(98, 40, 24, 15, 0, LIGHT_PINK, 0, T)


k = 1.75
pot(lambda p: np.asarray(p, float) * k + [tx, 2172 - 145 * k + 12])
# dragon kite
D = dragon()
MD = place(0.40, 1330, 560, -14, 1450, 1500)
P_ = princess(True)
px, py = at(0.075, 34)
MP = place(0.52, px, py, 0, 560, 2385)
hd = apply(MP, [(705, 1600)])[0]
kn = apply(MD, [(770, 2225)])[0]
s.line([hd, hd + [120, -190], (960, 1130), kn + [-70, 140], kn], 6, n=3)
# kite tail with bows
tl = apply(MD, [(1812, 738)])[0]
q = smooth(
    np.array(
        [
            tl,
            tl + [130, -110],
            tl + [330, -30],
            tl + [480, 150],
            tl + [650, 170],
            tl + [800, 40],
            tl + [960, 60],
        ]
    ),
    False,
    3,
)
s.line(q, 6, n=0)
for i, c in zip([23, 31, 39, -1], [RED, YELLOW, PINK, RED]):
    x, y = q[i]
    v = q[i] - q[i - 2]
    an = np.arctan2(v[1], v[0]) + np.pi / 2
    for sg in (-1, 1):
        e = np.array([np.cos(an), np.sin(an)]) * sg
        f_ = np.array([-e[1], e[0]])
        s.fill([(x, y), (x, y) + e * 88 + f_ * 62, (x, y) + e * 70, (x, y) + e * 88 - f_ * 62], c, SAME, 8, 2)
    s.ellipse(x, y, 15, 15, 0, c, 7)
paste(s, D, MD, kw=3)
# the plank
s.fill([at(0, 34), at(1, 34), at(1, -34), at(0, -34)], RED, SAME, 12, 0)
s.tone([at(0, -8), at(1, -8), at(1, -34), at(0, -34)], ORANGE, SAME, 0)
s.stroke(np.array([at(0, -8), at(1, -8)]), 6)
s.stroke(np.array([at(0, 34), at(1, 34), at(1, -34), at(0, -34)]), 12, True)
for t in (0.2, 0.66):
    (
        s.tube([at(t, 30), at(t, 160), at(t + 0.03, 190), at(t + 0.03, 190)], [15, 15], YELLOW, None, lw=9)
        if False
        else None
    )
s.ellipse(*at(0.47, 0), 30, 30, 0, YELLOW, 9)
# moon
r = 470
mx, my = at(0.845, 34 + r - 4)
moon(s, mx, my, r, rot=-14)
paste(s, P_, MP, kw=3)
# little handle in front of the princess
# the knight waits for his turn, under the moon
K = knight()
MK = place(0.36, 2960, 2105, 0, 3400, 2200)
a = apply(MK, [(2850, 925)])[0]
b = a + [-150, -330]
paste(s, K, MK, kw=3)
for x, y in [(300, 2290), (3560, 2290), (1300, 2320)]:
    s.ellipse(x, y, 70, 13, 0, ORANGE, 6)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.7, SHIFTS[q_][1] * 0.7)
print_sheet(s, "12a_seesaw", seed=3)
