import numpy as np

from _office import *

s = Sheet(RED)
GY = 1900
horizon(s, GY, -50)
px, py = 1960, 520
L = 1130
an = np.radians(-13)
u = np.array([np.cos(an), np.sin(an)])
E1, E2 = np.array([px, py]) - u * L, np.array([px, py]) + u * L
CT, CB = 1500, 2080
X0, X1 = 1400, 2420
s.ellipse((X0 + X1) / 2, CB + 6, 600, 30, 0, BROWN, 0)
# column and beam
s.tube([(px, CT), (px, 1000), (px, py)], [26] * 3, YELLOW, None, lw=10, cap=False)
for y in (1330, 900):
    s.ellipse(px, y, 44, 28, 0, YELLOW, 9)
s.fill(
    [(px - 130, CT - 20), (px - 90, CT - 80), (px + 90, CT - 80), (px + 130, CT - 20)], YELLOW, SAME, 10, 1
)
nr = np.array([-u[1], u[0]])
C = np.array([px, py])
s.fill(
    [E1 - nr * 14, C - nr * 46, E2 - nr * 14, E2 + nr * 14, C + nr * 34, E1 + nr * 14], YELLOW, SAME, 11, 1
)
s.ellipse(px, py, 66, 66, 0, RED, 10)
s.ellipse(px, py, 24, 24, 0, YELLOW, 8)
s.fill([(px - 34, py - 66), (px, py - 190), (px + 34, py - 66)], YELLOW, SAME, 9, 1)


def pan(E, drop, w):
    x, y = E
    yb = y + drop
    s.ellipse(x, y, 24, 24, 0, YELLOW, 8)
    for d in (-1, 0, 1):
        s.stroke(np.array([[x, y + 20], [x + d * w, yb]]), 7)
    return x, yb


def dish(x, y, w):
    s.fill(
        [
            (x - w - 30, y - 14), (x + w + 30, y - 14), (x + w - 20, y + 70), (x + w * 0.45, y + 118),
            (x - w * 0.45, y + 118), (x - w + 20, y + 70),
        ],
        ORANGE, SAME, 11, 2,
    )
    s.ellipse(x, y - 6, w + 22, 24, 0, YELLOW, 10)


x, y = pan(E1, 960, 400)
s.ellipse(x, 2130, 380, 28, 0, BROWN, 0)
dish(x, y, 400)
eyeball(s, x, y - 385, 390, 0.16, 0.06, PINK, 12)
x2, y2 = pan(E2, 800, 330)
dish(x2, y2, 330)
K = knight()
MK = place(0.36, x2 + 110, y2 + 2, 0, 3420, 2195)
paste(s, K, MK, kw=3)
# the princess at the desk
P = princess(True)
oy = -280
cut = Y + oy > CT + 20
P.color[cut] = NOTHING
P.lines[cut] = 0
paste(s, P, np.float32([[1, 0, 1190], [0, 1, oy]]))
papers(s, 2260, CT - 20, 1120, 250, seed=8)
box(s, X0, CT, X1, CB, PURPLE)
for k in (0, 1):
    a = X0 + 60 + k * (X1 - X0 - 40) / 2
    b = a + (X1 - X0 - 40) / 2 - 80
    for j in (0, 1):
        box(s, a, CT + 90 + j * 225, b, CT + 280 + j * 225, LIGHT_PINK, 8)
        s.ellipse((a + b) / 2, CT + 185 + j * 225, 22, 22, 0, YELLOW, 8)
box(s, X0 - 60, CT - 30, X1 + 60, CT + 40, ORANGE)
# next ones, please
for i, (x, r) in enumerate([(2790, 105), (3130, 105), (3470, 105)]):
    yy = 1780 + i * 8
    f = 2080 + i * 8
    s.ellipse(x, f + 16, 110, 14, 0, BROWN, 0)
    for d in (-36, 40):
        limb(s, [(x + d, yy + 80), (x + d - 4, yy + 180), (x + d, f - 20)], 11, PALE, 8)
        shoe(s, x + d, f, 0.62, [RED, BLUE, GREEN][i], -1, 8)
    eyeball(s, x, yy, r, -0.22, 0.08, [GREEN, LIGHT_PINK, YELLOW][i], 9, 0.30 if i != 1 else 0.12)
print_sheet(s, "09b_weighing_eyes", seed=9)
