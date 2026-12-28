import cv2
import numpy as np

from lunaire import *

s = Sheet(RED)
GY = 1500
# moon rising exactly where the road ends
mx, my, mr = 2830, 1330, 330
s.ellipse(mx, my, mr, mr, 0, CREAM, 12)
for x, y, a, b in [(-190, -170, 46, 34), (170, -200, 34, 24), (240, -60, 30, 40), (-20, -265, 26, 17)]:
    s.ellipse(mx + x, my + y, a, b, 20, PALE, 6)
sleeping_face(s, mx, my - 30, mr * 0.82, 1.0, mouth=None)
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
# ---- dragon that turns into a road
sp = [
    (1040, 560), (900, 300), (600, 200), (330, 400), (270, 800), (300, 1250), (330, 1720), (620, 2080),
    (1250, 2190), (2000, 2170), (2800, 2130), (3430, 2060), (3640, 1915), (3380, 1775), (2700, 1745),
    (2050, 1700), (2000, 1610), (2500, 1580), (2800, 1545), (2850, 1500),
]
p, t = resample(smooth(np.array(sp, float), False, 4), 8.0)
N = len(p)


def key(ks):
    return np.interp(t, [k[0] for k in ks], [k[1] for k in ks])


arc = lambda q: t[int(np.argmin(np.hypot(*(p - np.array(q)).T)))]
tg, t0, t1 = arc((330, 1650)), arc((900, 2140)), arc((2650, 2140))
tr, tb_, tc = arc((3560, 1910)), arc((2700, 1745)), arc((2020, 1650))
r = key(
    [
        (0, 165), (0.12, 190), (tg, 215), (t0, 215), (t1, 265), (tr, 150), (tb_, 130), (tc, 85),
        (arc((2500, 1580)), 62),
        (1, 14),
    ]
)
sm = lambda v, k: cv2.GaussianBlur(v[None].astype(np.float32), (0, 0), k, borderType=cv2.BORDER_REPLICATE)[0]
r = sm(r, 14)
fl = sm(key([(0, 1), (tg, 1), (t0, 0.93), (t1, 0.50), (tr, 0.42), (1, 0.36)]), 16)
d = np.gradient(p, axis=0)
d = np.stack([sm(d[:, i], 5) for i in (0, 1)], 1)
d /= np.hypot(d[:, 0], d[:, 1])[:, None]
nn = np.stack([-d[:, 1], d[:, 0]], 1)
off = nn * np.stack([r, r * fl], 1)
at = lambda i, u: p[i] + off[i] * np.asarray(u, float)[..., None]
road = smoothstep(t0, t1, t)  # 0 dragon, 1 road
bw = 1 - (0.58 * (1 - road) + 0.09 * road)  # inner limit of the belly band, on the +1 side
side = -1  # belly on the inside of the neck
# contact shadow
q = np.arange(int(tg * N) + 10, int(t1 * N))
s.tone(
    np.vstack(
        [
            at(q, np.full(len(q), 0.9)) + [0, 0],
            (at(q, np.full(len(q), 1.0)) + np.stack([0 * q, 46 * (1 - road[q])], 1))[::-1],
        ]
    ),
    BROWN, SAME, 0,
)
I = np.arange(N)
one = np.ones(N)
s.ink(s.mask(np.vstack([at(I, one), at(I, -one)[::-1]])), GREEN)
s.color[s.mask(np.vstack([at(I, -side * one), at(I, -side * 0.5 * one)[::-1]])) > 0.5] = DARK_GREEN
# scales, each one turning to asphalt in its turn
rng = np.random.default_rng(3)
q = 0.0
row = 0
lim = int(t1 * N) + 20
lo0 = -0.95
cells = []
while q < lim:
    i = int(q)
    n_ = 6
    w = 1.9 / n_
    ln = r[i] * 0.30 * (0.5 + 0.5 * fl[i])
    for m in range(-1, n_ + 1):
        u0 = -0.95 + w * (m + 0.5 * (row % 2))
        uu = np.linspace(u0, u0 + w, 14)
        ok = (uu >= -1) & (uu <= 1)
        h = np.sqrt(np.clip(1 - ((uu - u0) / w * 2 - 1) ** 2, 0, 1)) * ln * 1.25
        P = np.array([at(i, v) for v in uu]) + d[i] * h[:, None]
        cells.append((i, P, ok, ln, uu, road[i] + rng.normal(0, 0.21) > 0.45))
    q += ln * 1.15 / 8
    row += 1
# asphalt first, everywhere past the middle, then the last scales over it
s.color[
    s.mask(
        np.vstack(
            [
                at(I[int((t0 + (t1 - t0) * 0.62) * N) :], one[int((t0 + (t1 - t0) * 0.62) * N) :]),
                at(I[int((t0 + (t1 - t0) * 0.62) * N) :], -one[int((t0 + (t1 - t0) * 0.62) * N) :])[::-1],
            ]
        )
    )
    > 0.5
] = NAVY
for i, P, ok, ln, uu, asph in cells[::-1]:
    if ok.sum() < 3:
        continue
    if t[i] > t0:
        poly = np.vstack([P[ok], np.array([at(max(0, i - int(ln * 1.3 / 8)), v) for v in uu[ok]])[::-1]])
        mid = uu[ok].mean() * (-side)
        s.ink(s.mask(poly), NAVY if asph else (DARK_GREEN if mid > 0.5 else GREEN))
    if not asph:
        s.stroke(P[ok], 4.5 + 1.5 * (t[i] > t0))
# belly band -> white line of the verge
b = side * bw
s.ink(s.mask(np.vstack([at(I, b), at(I, side * one)[::-1]])), YELLOW)
jr = I[t > t0 + (t1 - t0) * 0.5]
s.color[s.mask(np.vstack([at(jr, b[jr]), at(jr, side * one[jr])[::-1]])) > 0.5] = CREAM
j0 = I[t < t1]
s.stroke(at(j0, b[j0]), 6)
acc = 0
for i in range(N):
    acc += 8
    if road[i] < 0.9 and acc > 60:
        acc = 0
        u = np.linspace(b[i], side, 8)
        s.stroke(
            np.array([at(i, v) for v in u])
            + d[i] * (np.sqrt(np.clip(1 - np.linspace(-1, 1, 8) ** 2, 0, 1)) * 14)[:, None],
            5,
        )
je = I[t > t0 + (t1 - t0) * 0.8]
s.color[s.mask(np.vstack([at(je, -side * 0.91 * one[je]), at(je, -side * one[je])[::-1]])) > 0.5] = CREAM
# centre dashes, growing out of the scales
pos = int((t0 + (t1 - t0) * 0.55) * N)
while pos < N - 6:
    L = max(3, int(r[pos] * 0.62 * (1 if abs(d[pos, 0]) > 0.5 else 0.6) / 8))
    e = min(N - 1, pos + L)
    k = np.arange(pos, e + 1)
    s.ink(s.mask(np.vstack([at(k, 0.055 * one[k]), at(k, -0.055 * one[k])[::-1]])), CREAM)
    pos += int(L * 2.1) + 1
s.stroke(at(I, one), 11)
s.stroke(at(I, -one), 11)
# ---- the head
H_ = scale_and_move(0.90, 890, 380)
for q in [
    [(900, 600), (800, 520), (700, 560), (600, 500), (740, 430), (880, 470)],
    [(930, 720), (820, 700), (740, 790), (620, 780), (750, 650), (890, 600)],
    [(980, 500), (900, 400), (790, 380), (730, 280), (880, 290), (1010, 400)],
    [(1120, 430), (1070, 310), (970, 240), (960, 130), (1090, 200), (1200, 350)],
    [(1260, 430), (1250, 310), (1180, 230), (1210, 120), (1310, 230), (1350, 390)],
]:
    q = np.array(q, float) + [20, 0]
    s.fill(q, YELLOW, SAME, 11, 2)
    s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 5)
dragon_head(s, H_, 1.2)
# ---- the knight trots along, unaware
K = knight()
MK = place(0.42, 2990, 2215, 0, 3560, 2205)
s.ellipse(2900, 2215, 240, 20, 0, BLACK, 0)
a = apply(MK, [(2850, 925)])[0]
bb = a + np.array([-560, -170])
v = (bb - a) / np.hypot(*(bb - a))
n_ = np.array([-v[1], v[0]]) * 10
back = a - v * 330
paste(s, K, MK, kw=3)
# ---- the princess hitch-hikes, facing him
P_ = princess(True)
MP = place(0.36, 1560, 1905, 0, 560, 2370)
s.ellipse(1530, 1908, 170, 14, 0, BROWN, 0)
paste(s, P_, MP, kw=2)
# ---- warning sign : bends
x, y = 1080, 1900
s.ellipse(x, y, 70, 10, 0, BROWN, 0)
s.fill([(x - 9, y), (x + 9, y), (x + 9, y - 330), (x - 9, y - 330)], PALE, SAME, 8, 0)
s.fill(
    [
        (x - 14, y - 600), (x + 14, y - 600), (x + 172, y - 326), (x + 158, y - 300), (x - 158, y - 300),
        (x - 172, y - 326),
    ],
    BLUE, SAME, 11, 0,
)
s.fill([(x, y - 545), (x + 122, y - 332), (x - 122, y - 332)], CREAM, SAME, 6, 0)
s.line([(x - 32, y - 340), (x + 24, y - 368), (x - 26, y - 402), (x + 8, y - 440), (x + 2, y - 462)], 8)
s.ellipse(x + 4, y - 458, 13, 10, 0, BLACK, 0)
for x, y, r_ in [(3560, 2330, 110), (160, 2330, 120), (480 + 260, 1640, 60), (3560, 1610, 60)]:
    crater(s, x, y, r_)
print_sheet(s, "05a_dragon_road", seed=3)
