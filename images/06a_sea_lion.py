import numpy as np

from _circus import *

s = Sheet(RED)
ground(s, 1900)
# stool
SX, ST = 1340, 1950
shad(s, SX + 20, 2235, 480, 34)
s.fill([(SX - 300, ST), (SX + 300, ST), (SX + 420, 2220), (SX - 420, 2220)], PINK, SAME, 11, 0)
for u in (-0.72, -0.2, 0.34):
    s.fill(
        [
            (SX + 300 * u, ST), (SX + 300 * (u + 0.27), ST), (SX + 420 * (u + 0.27), 2220),
            (SX + 420 * u, 2220),
        ],
        CREAM, SAME, 7, 0,
    )
s.fill([(SX - 450, 2175), (SX + 450, 2175), (SX + 450, 2240), (SX - 450, 2240)], BLUE, SAME, 11, 1)
s.fill(
    [(SX - 355, ST - 30), (SX + 355, ST - 30), (SX + 355, ST + 45), (SX - 355, ST + 45)], BLUE, SAME, 11, 1
)
# the dragon, seal of the circus
right_wing(s, fr(1330, 1720, 0.62, 8, 1640, 1450, mir=-1), 14)
s.tube(
    [
        (x, y + 110)
        for x, y in [
            (1600, 1235), (1450, 1330), (1395, 1500), (1385, 1650), (1230, 1715), (1010, 1690),
            (800, 1590), (590, 1560), (400, 1420), (340, 1190), (440, 1010), (590, 1040), (600, 1170),
            (510, 1190),
        ]
    ],
    [118, 128, 140, 148, 142, 128, 108, 88, 72, 58, 44, 32, 22, 12],
    GREEN,
    side=1,
    rings=52,
    scales=54,
    **SKIN
)
H_ = fr(1530, 1400, 0.80, -40, 150, 330)
fins(s, H_)
dragon_head(s, H_, 1.25)
q = H_(
    np.stack([634 + 76 * np.cos(np.linspace(0, 6.28, 60)), 176 + 66 * np.sin(np.linspace(0, 6.28, 60))], 1)
)
n = q[np.argmin(q[:, 1])]
print(n)
R_ = 235
mx, my = n[0] + 6, n[1] - R_ + 8
moon(s, mx, my, R_)
# the princess, on top, a cup on her head
P_ = princess(True)
MP = place(0.31, mx + 4, my - R_ + 10, 2, 575, 2345)
paste(s, P_, MP, kw=3)
t = apply(MP, [(560, 1040)])[0]
print("head", t)
# trainer with a fish
K = knight()
MK = place(0.62, 3380, 2170, 0, 3560, 2195)
shad(s, 3370, 2172, 290, 26)
h = apply(MK, [(2850, 925)])[0]
tip = np.array([2330, 1100.0])
lance(s, h, tip)
F = fr(tip[0] - 8, tip[1] + 20, 1.15, 97)
s.line([tip, tip + [-8, 25]], 6)
s.fill([(150, -8), (235, -70), (262, -60), (238, 0), (262, 62), (235, 70), (150, 10)], BLUE, F, 10, 2)
s.fill(
    [(0, 0), (30, -42), (95, -62), (160, -22), (185, 0), (160, 22), (95, 60), (30, 42)], LIGHT_BLUE, F, 10, 2
)
s.line([(62, -48), (78, 0), (62, 46)], 6, F)
s.line([(30, -14), (42, -4), (54, -16)], 5, F)
for x, y in [(98, -20), (98, 14), (128, -4)]:
    s.line([(x, y - 13), (x + 11, y), (x, y + 13)], 4.5, F)
paste(s, K, MK)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.6, SHIFTS[q_][1] * 0.6)
print_sheet(s, "06a_sea_lion", seed=6)
