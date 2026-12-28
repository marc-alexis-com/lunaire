import numpy as np

from _games import *

s = Sheet(ORANGE)
hz = 1190
w0 = 760
dz = 0.35
cx = 1920
F = 1200
P = lambda i, j: (cx + (i) * w0 / (0.72 + dz * j), hz + F / (0.72 + dz * j))
z = lambda j: 1 / (0.72 + dz * j)
N = 8
GY = P(0, N)[1]
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], CREAM, SAME, 0, 0)
for j in range(N):
    for i in range(-9, 9):
        if (i + j) % 2:
            s.tone([P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)], BLUE, SAME, 0)
for j in range(N + 1):
    s.stroke(np.array([P(-10, j), P(10, j)]), 11 if j == N else 6)
for i in range(-9, 10):
    s.stroke(np.array([P(i, 0), P(i, N)]), 6)
# one square has been taken away : night underneath
hj, hi = 1, 0
q = [P(hi, hj), P(hi + 1, hj), P(hi + 1, hj + 1), P(hi, hj + 1)]
s.fill(q, NAVY, SAME, 11, 0)
for u, v, r in [
    (0.18, 0.3, 15), (0.42, 0.72, 20), (0.68, 0.25, 13), (0.86, 0.66, 17), (0.6, 0.5, 8), (0.25, 0.75, 8),
]:
    a_ = np.array(q[0]) * (1 - u) + np.array(q[1]) * u
    b_ = np.array(q[3]) * (1 - u) + np.array(q[2]) * u
    m_ = a_ * (1 - v) + b_ * v
    t_ = np.linspace(0, 2 * np.pi, 9)[:-1]
    rr = np.where(np.arange(8) % 2, 0.34, 1) * r * 2.1
    s.fill(np.stack([m_[0] + rr * np.cos(t_), m_[1] + rr * 0.8 * np.sin(t_)], 1), YELLOW, SAME, 0, 0)

PW = [
    (0.0, 1.02), (0.36, 1.02), (0.40, 0.95), (0.36, 0.88), (0.22, 0.86), (0.23, 0.70), (0.30, 0.45),
    (0.46, 0.28), (0.44, 0.22), (0.52, 0.20), (0.56, 0.12), (0.56, 0.0),
]


def pawn(i, j, sc, ang=0, mouth="smile"):
    x, y = P(i, j)
    k = sc * z(j)
    s.ellipse(x + k * 0.15, y + k * 0.03, k * 0.80, k * 0.12, 0, BROWN, 0)
    turned(s, x, y, k, PW, RED, PINK, [(0.26, 0.80), (0.45, 0.25), (0.55, 0.13)], lw=9)
    moon(s, x, y - k * 1.36, k * 0.42, lw=9, mouth=mouth)


# far row of moons
for i in (1.5, 2.5, 3.5):
    pawn(i, 6.45, 520)
# queen
x, y = P(2.65, 2.5)
s.ellipse(x + 30, y + 8, 330, 40, 0, BROWN, 0)
QB = [
    (0.0, 0.62), (0.80, 0.62), (0.86, 0.54), (0.74, 0.47), (0.62, 0.40), (0.70, 0.26), (0.92, 0.20),
    (1.0, 0.12), (1.0, 0.0),
]
turned(s, x, y, 300, QB, YELLOW, ORANGE, [(0.76, 0.46), (0.91, 0.20)])
s.ellipse(x, y - 186, 240, 34, 0, YELLOW, 10)
P_ = princess(True)
mm = Tm(0.60, x + 10, y - 180, 0, 590, 2385)
paste(s, P_, mm)
# the horse IS the knight
K = knight()
yc = 1690 + 46 * np.sqrt(np.clip(1 - ((X - 3323) / 313) ** 2, 0, 1))
fl_ = (X > 3006) & (X < 3634) & (Y > 1600) & (Y < yc) & (K.color == NOTHING)
K.color[fl_] = PALE
low = (X > 3030) & (X < 3615) & (Y > 1640) & (K.color != BLUE) & (K.color != LIGHT_BLUE) & (K.color != BLACK)
K.lines[low] = 0
cut = (Y > yc) & (X > 3006)
K.color[cut] = NOTHING
K.lines[cut] = 0
tt = np.linspace(0, np.pi, 40)
K.stroke(np.stack([3323 + 311 * np.cos(tt), 1690 + 46 * np.sin(tt)], 1)[1:-1], 10)
x, y = P(-0.95, 1.55)
k = 1.0
ky = y - 1040 + 0
s.ellipse(x + 60, y + 24, 640, 62, 0, BROWN, 0)
MK = Tm(0.90, x - 10, y - 775, 0, 3311, 1690)
HB = [
    (0.0, 1.42), (0.72, 1.42), (0.76, 1.36), (0.72, 1.28), (0.42, 1.18), (0.36, 0.96), (0.42, 0.74),
    (0.60, 0.66), (0.62, 0.56), (0.50, 0.50), (0.60, 0.40), (0.92, 0.30), (1.02, 0.20), (1.02, 0.0),
]
turned(
    s, x, y, 540, HB, PALE, LIGHT_BLUE,
    [(0.41, 0.78), (0.60, 0.60), (0.51, 0.49), (0.90, 0.29), (0.72, 1.30)],
    lw=12,
)
s.ellipse(x, y - 768, 389, 62, 0, LIGHT_BLUE, 11)
paste(s, K, MK)
D = dragon()
dx, dy = P(0.62, 2.05)
s.ellipse(dx, dy + 2, 250, 16, 0, BROWN, 0)
paste(s, D, place(0.30, dx, dy, 0, 1450, 2240), kw=3)
print_sheet(s, "12b_chess_horse", seed=4)
