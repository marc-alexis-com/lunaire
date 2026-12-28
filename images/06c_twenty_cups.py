import numpy as np

from _circus import *

s = Sheet(RED)
ground(s, 1905)
P_ = princess(True)
MP = place(0.92, 640, 2230, 0, 560, 2360)
shad(s, 590, 2232, 400, 28)
paste(s, P_, MP)
g = apply(MP, [(762, 1558)])[0]
print("hand", g)
path = [
    (g[0] + 4, g[1] - 2),
    (g[0] + 4, g[1] - 150),
    (900, 1130), (1010, 850), (1260, 700), (1540, 790), (1720, 1040), (1960, 1270), (2270, 1300),
    (2480, 1130), (2520, 960), (2520, 860),
]
q, _ = resample(smooth(np.array(path, float), False, 4), 2.0)
d = np.gradient(q, axis=0)
d = np.stack([blur(d[:, i][None].astype(np.float32), 12)[0] for i in (0, 1)], 1)
L = len(q) * 2
sc = 1.28
n = int(L / (100 * sc))
st = len(q) / n
print("cups", n)
cs = [
    (CREAM, BLUE), (PINK, CREAM), (LIGHT_BLUE, NAVY), (CREAM, RED), (GREEN, YELLOW), (CREAM, BLUE),
    (ORANGE, CREAM),
]
for i in range(n):
    j = min(int(i * st + 2), len(q) - 1)
    jj = min(int((i + 0.5) * st), len(q) - 1)
    rot = np.degrees(np.arctan2(d[jj][0], -d[jj][1]))
    wob = [0, 2, -2, 3, -3][i % 5]
    c, b = cs[i % 7]
    T = fr(q[j][0], q[j][1], sc, rot + wob)
    cup(s, T, c, b, mir=1 if i % 2 else -1, lw=10)
top = q[-1]
s.fill(
    [(-370, -34), (-190, 22), (190, 22), (370, -34), (190, -22), (-190, -22)],
    BLUE,
    fr(top[0], top[1] - 8, 1),
    10,
    2,
)
D = dragon()
MD = place(0.44, top[0] + 60, top[1] - 20, 0, 1450, 2240)
paste(s, D, MD, kw=2)
# the moon in all its phases, juggled by the tail
tt = apply(MD, [(1812, 738)])[0]
print("tail", tt)


def phase(x, y, r, k):
    s.ellipse(x, y, r, r, 0, NAVY if k < 1 else CREAM, 11)
    if k < 1:
        t = np.linspace(-np.pi / 2, np.pi / 2, 40)
        A = np.stack([x + r * np.cos(t), y + r * np.sin(t)], 1)
        B = np.stack([x + r * (1 - 2 * k) * np.cos(t), y + r * np.sin(t)], 1)
        s.fill(np.vstack([A, B[::-1]]), CREAM, SAME, 7, 0)
        s.stroke(
            np.stack(
                [x + r * np.cos(np.linspace(0, 6.283, 100)), y + r * np.sin(np.linspace(0, 6.283, 100))], 1
            ),
            11,
            True,
        )


for x, y, r, k in [
    (1790, 470, 82, 0.18), (2010, 250, 92, 0.5), (2700, 165, 105, 1), (3200, 350, 92, 0.75),
    (3420, 630, 82, 0.3),
]:
    moon(s, x, y, r, lw=10) if k == 1 else phase(x, y, r, k)
# a lost cup and its patient owner
K = knight()
MK = place(0.34, 3250, 2170, 0, 3560, 2195)
shad(s, 3250, 2172, 165, 18)
h = apply(MK, [(2850, 925)])[0]
tp = h + [-150, -420]
lance(s, h, tp, 8, 5, 8)
Q = fr(tp[0], tp[1], 1, -9)
s.fill([(-150, -34), (-60, 4), (60, 4), (150, -34), (60, -22), (-60, -22)], CREAM, Q, 9, 2)
s.ellipse(0, -30, 142, 20, 0, CREAM, 9, Q)
s.ellipse(0, -30, 82, 10, 0, BLUE, 5, Q)
for sg in (-1, 1):
    s.line([(sg * 185, -70), (sg * 205, -35), (sg * 180, 0)], 6, Q)
    s.line([(sg * 220, -62), (sg * 234, -35), (sg * 218, -8)], 5, Q)
paste(s, K, MK, kw=2)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.6, SHIFTS[q_][1] * 0.6)
print_sheet(s, "06c_twenty_cups", seed=8)
