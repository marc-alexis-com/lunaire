import numpy as np

from _music import *

s = Sheet(RED)
GY = 1930
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
s.ellipse(760, 2235, 680, 40, 0, BROWN, 0)
s.ellipse(2280, 2225, 340, 24, 0, BROWN, 0)
s.ellipse(3300, 2225, 520, 28, 0, BROWN, 0)
mx, my, mr = 1170, 1240, 490
# ropes behind
sp = [
    (1330, 1990), (1240, 1900), (1050, 1960), (1000, 2090), (700, 2130), (330, 2060), (260, 1800),
    (330, 1450), (230, 1050), (270, 640), (560, 360), (1000, 300), (1400, 330), (1690, 440),
]
s.tube(sp, [14, 34, 56, 80, 120, 150, 160, 150, 145, 142, 140, 135, 128, 118], GREEN, side=-1, **A_)
for x in (960, 1360):
    s.line([(x - 8, 480), (x - 4 + (1190 - x) * 0.05, 830)], 14, c=BLUE, n=0)
for x, y in ((960, 302), (1360, 325)):
    s.tube([(x - 10, y - 150), (x - 40, y), (x - 10, y + 150)], [17, 17, 17], YELLOW, None, lw=9, cap=False)
    s.ellipse(x - 8, y + 165, 30, 30, 0, YELLOW, 9)
head(s, loc(0.80, 1590, 240), 1.05)
s.ellipse(mx, my, mr, mr, 0, CREAM, 13)
s.ellipse(mx, my, mr * 0.90, mr * 0.90, 0, CREAM, 6)
for x, y, a, b in [
    (-190, -330, 62, 44), (210, -300, 44, 32), (-365, 40, 34, 50), (250, 300, 66, 46), (-60, 385, 60, 28),
    (-290, 240, 36, 28),
]:
    s.ellipse(mx + x, my + y, a, b, 20, PALE, 7)
sleeping_face(s, mx - 20, my, mr * 0.82, 1.3, mouth="flat")
for x in (960, 1360):
    s.ellipse(x - 8 + (1190 - x) * 0.05, 850, 24, 24, 0, BLUE, 8)
# knight and mallet
MK = place(0.60, 2330, 2215, 0, 3100, 2195)
a = apply(MK, [(2850, 925)])[0]
b = np.array([mx + mr * 0.955 + 55, my + 130.0])
v = (b - a) / np.hypot(*(b - a))
n = np.array([-v[1], v[0]])
s.fill([a - n * 13 - v * 330, a + n * 13 - v * 330, b + n * 13, b - n * 13], YELLOW, SAME, 9, 0)
R_ = np.degrees(np.arctan2(v[1], v[0]))
s.ellipse(b[0] + 10, b[1], 62, 108, R_, PINK, 11)
s.line([b + n * 85 + [18, 0], b + [-8, 0], b - n * 85 + [18, 0]], 6)
for i in range(3):
    r = mr + 55 + i * 62
    for a0, a1 in ((-28, -6), (28, 47), (120, 150)):
        arc_line(s, mx, my, r, r, a0, a1, 7, c=CREAM)
paste(s, knight(), MK)
# the choir of eggs
s.fill([(2830, 2010), (3790, 2010), (3790, 2215), (2830, 2215)], BLUE, SAME, 12, 0)
s.fill([(2990, 1810), (3630, 1810), (3630, 2020), (2990, 2020)], BLUE, SAME, 12, 0)
s.fill([(2810, 1985), (3810, 1985), (3810, 2035), (2810, 2035)], PINK, SAME, 10, 0)
s.fill([(2970, 1785), (3650, 1785), (3650, 1835), (2970, 1835)], PINK, SAME, 10, 0)


def egg(x, y, z, c, cup, mouth="o", hat=False):
    T = lambda p: np.asarray(p, float) * z + [x, y]
    s.fill([(-60, 0), (60, 0), (20, -40), (22, -70), (-22, -70), (-20, -40)], cup, T, 9, 2)
    s.fill(
        [
            (0, -400), (75, -360), (122, -240), (118, -130), (60, -60), (-60, -60), (-118, -130),
            (-122, -240), (-75, -360),
        ],
        c, T, 11, 3,
    )
    s.fill(
        [(-125, -150), (-60, -128), (60, -128), (125, -150), (95, -80), (30, -48), (-30, -48), (-95, -80)],
        cup, T, 10, 2,
    )
    if mouth == "crack":
        s.fill([(-125, -250), (-60, -440), (60, -440), (125, -250)], RED, T, 0, 1)
        s.ellipse(0, -350, 72, 74, 0, YELLOW, 11, T)
        s.ellipse(-27, -372, 8, 10, 0, BLACK, 0, T)
        s.ellipse(27, -372, 8, 10, 0, BLACK, 0, T)
        s.fill([(-17, -356), (17, -356), (0, -330)], ORANGE, T, 6, 0)
        s.fill(
            [
                (-116, -275), (-78, -318), (-46, -280), (-12, -322), (24, -280), (58, -320), (84, -284),
                (116, -275), (122, -220), (100, -190), (-100, -190), (-122, -220),
            ],
            CREAM, T, 0, 0,
        )
        s.stroke(
            T(
                [
                    (-114, -272), (-78, -318), (-46, -280), (-12, -322), (24, -280), (58, -320),
                    (84, -284), (114, -272),
                ]
            ),
            10,
        )
        s.stroke(T([(-114, -272), (-121, -235), (-121, -190)]), 11)
        s.stroke(T([(114, -272), (121, -235), (121, -190)]), 11)
        sleeping_face(s, *T([(0, -222)])[0], 98 * z, 0.75, mouth="smile")
        return
    cx, cy = T([(0, -245)])[0]
    sleeping_face(s, cx, cy, 115 * z, 0.8, mouth=None)
    s.ellipse(cx, cy + 50 * z, 19 * z, 26 * z, 0, BLACK, 8)


egg(3100, 1790, 0.88, CREAM, GREEN)
egg(3525, 1790, 0.95, LIGHT_PINK, YELLOW)
egg(2950, 1990, 0.78, LIGHT_PINK, YELLOW)
egg(3310, 1990, 0.86, CREAM, RED, "crack")
egg(3670, 1990, 0.80, CREAM, GREEN)
note(s, 2950, 1040, 1.0, CREAM, -10)
note(s, 3290, 860, 1.1, YELLOW, 6, True)
small(s)
print_sheet(s, "15c_gong_moon", seed=9)
