import numpy as np

from lunaire import *

s = Sheet(RED)
GY = 1990
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
cx, cy, R_ = 640, 930, 1200
s.ellipse(cx + 60, cy + R_ - 6, 620, 42, 0, BROWN, 0)
s.ellipse(cx, cy, R_, R_, 0, BLUE, 13)
# impact point on the rim, lance, knight
K = knight()
MK = place(0.32, 2790, 2150, 0, 3480, 2195)
hand = apply(MK, [(2850, 925)])[0]
ty = 1520
tip = np.array([cx + np.sqrt(R_**2 - (ty - cy) ** 2) + 2, ty])
v = (hand - tip) / np.hypot(*(hand - tip))
n = np.array([-v[1], v[0]])
print(hand, tip)
s.ellipse(2780, 2152, 250, 18, 0, BROWN, 0)
bt = hand + v * 150
s.fill([tip + n * 7, bt + n * 15, bt - n * 15, tip - n * 7], YELLOW, SAME, 8, 0)
paste(s, K, MK, kw=3)


# the plaster from last time
def strip(px, py, a, L=118, w=36):
    r = np.radians(a)
    T = lambda p: np.asarray(p, float) @ np.array([[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]]) + [
        px,
        py,
    ]
    s.fill(
        [
            (-L, -w), (-L - 6, 0), (-L, w), (-L + 30, w), (L - 30, w), (L, w), (L + 6, 0), (L, -w),
            (L - 30, -w), (-L + 30, -w),
        ],
        LIGHT_PINK, T, 9, 2,
    )
    s.fill([(-36, -w + 2), (36, -w + 2), (36, w - 2), (-36, w - 2)], CREAM, T, 5, 0)
    for x in (-82, -62, 62, 82):
        for y in (-14, 14):
            s.ellipse(x, y, 4, 4, 0, BLACK, 0, T)


strip(1470, 1290, 48)
strip(1470, 1290, -42)
for k in SHIFTS:
    SHIFTS[k] = (SHIFTS[k][0] * 0.6, SHIFTS[k][1] * 0.6)
print_sheet(s, "19b_plaster", seed=5)
