import numpy as np

from lunaire import *

s = Sheet(NAVY)
GY = 1960
cx = 2720
SY = 1080
t = np.linspace(0, 1, 60)
yy = SY - t * 1180
Lx = cx - 24 - 560 * t**1.25
Rx = cx + 24 + 500 * t**1.15
L = np.stack([Lx, yy], 1)
R = np.stack([Rx, yy + 0 * t], 1)
hole = np.vstack([L, R[::-1]])
s.fill(hole, RED, SAME, 0, 0)
# the day, still in there
s.clip = s.mask(hole)
sx, sy, r = cx - 14, 335, 258
for i in range(16):
    a = i * 2 * np.pi / 16 + 0.1
    u = np.array([np.cos(a), np.sin(a)])
    w = np.array([-u[1], u[0]])
    c = np.array([sx, sy])
    s.fill([c + u * (r + 20) + w * 34, c + u * (r + 118), c + u * (r + 20) - w * 34], YELLOW, SAME, 9, 1)
s.ellipse(sx, sy, r, r, 0, YELLOW, 12)
sleeping_face(s, sx, sy - 6, r * 0.93, 1.05, one_open=True, mouth="flat")
s.clip = None


def tape(p, side, w=62):
    d = np.gradient(p, axis=0)
    d /= np.hypot(d[:, 0], d[:, 1])[:, None]
    n = np.stack([-d[:, 1], d[:, 0]], 1) * side
    n = n * np.sign(n[:, 0].mean()) * side
    q = np.vstack([p, (p + n * w)[::-1]])
    s.fill(q, BLUE, SAME, 9, 0)
    s.line(p + n * w * 0.62, 3.5, n=0)
    pp, _ = resample(p, 46.0)
    dd = np.gradient(pp, axis=0)
    dd /= np.hypot(dd[:, 0], dd[:, 1])[:, None]
    nn = np.stack([-dd[:, 1], dd[:, 0]], 1) * side
    nn *= np.sign(nn[:, 0].mean()) * side
    for a, b, e in zip(pp[1:], nn[1:], dd[1:]):
        s.fill(
            [a + b * 20 - e * 12, a - b * 26 - e * 12, a - b * 26 + e * 12, a + b * 20 + e * 12], CREAM,
            SAME, 6, 1,
        )


tape(L, -1)
tape(R, 1)
# closed part, down to the ground
s.fill([(cx - 84, SY), (cx + 84, SY), (cx + 84, GY + 4), (cx - 84, GY + 4)], BLUE, SAME, 9, 0)
for x in (-58, 58):
    s.line([(cx + x, SY), (cx + x, GY)], 3.5, n=0)
for i, y in enumerate(np.arange(SY + 60, GY - 10, 25)):
    a, b = (-32, 14) if i % 2 else (-14, 32)
    s.fill([(cx + a, y - 11), (cx + b, y - 11), (cx + b, y + 11), (cx + a, y + 11)], CREAM, SAME, 6, 1)
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
# slider
s.fill(
    [
        (cx - 92, SY - 70), (cx - 40, SY - 92), (cx, SY - 60), (cx + 40, SY - 92), (cx + 92, SY - 70),
        (cx + 78, SY + 40), (cx + 52, SY + 104), (cx - 52, SY + 104), (cx - 78, SY + 40),
    ],
    YELLOW, SAME, 11, 2,
)
s.fill([(cx - 22, SY - 40), (cx + 22, SY - 40), (cx + 22, SY + 46), (cx - 22, SY + 46)], ORANGE, SAME, 8, 1)
rt = np.radians(17)
T = lambda p: np.asarray(p, float) @ np.array([[np.cos(rt), np.sin(rt)], [-np.sin(rt), np.cos(rt)]]) + [
    cx,
    SY + 18,
]
s.fill([(-26, -8), (26, -8), (44, 150), (30, 196), (-30, 196), (-44, 150)], YELLOW, T, 10, 2)
s.ellipse(0, 150, 17, 17, 0, NAVY, 8, T)
MP = place(0.62, 2050, 2180, 0, 560, 2360)
h = apply(MP, [(738, 1588)])[0]
e = T([(0, 152)])[0]
s.ellipse(2030, 2184, 270, 20, 0, BROWN, 0)
for w_, k_ in ((17, BLACK), (9, CREAM)):
    s.line([h + [-4, 4], h + [-14, 60], h + [10, 130], h + [-8, 190]], w_, c=k_)
    s.line([h + [-4, 4], h * 0.5 + e * 0.5 + [6, 14], e], w_, c=k_)
paste(s, princess(True), MP)
for k in SHIFTS:
    SHIFTS[k] = (SHIFTS[k][0] * 0.65, SHIFTS[k][1] * 0.65)
print_sheet(s, "19c_zip", seed=9)
