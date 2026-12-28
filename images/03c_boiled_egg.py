import numpy as np

from _giants import *

s = Sheet(RED)
GY = 1900
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
cx = 1500
s.ellipse(cx + 30, 2225, 620, 42, 0, BROWN, 0)
# egg
t = np.linspace(0, 2 * np.pi, 240)[:-1]
ex = cx + 585 * np.sin(t) * (1 + 0.13 * np.cos(t) * 1.0)
ey = 1220 + 720 * np.cos(t)
E_ = np.stack([ex, ey], 1)
em = s.mask(E_)
s.ink(em, CREAM)
s.clip = em
s.tone(np.vstack([E_, (E_ * [1, 1] + [-95, -50])[::-1]]), PALE, n=0) if False else None
for x, y, a, b, r in [
    (-380, 1000, 46, 34, 20), (-300, 1430, 60, 42, -20), (300, 770, 44, 30, 10), (450, 1180, 52, 40, 30),
    (250, 1480, 40, 30, 0), (-110, 700, 34, 24, 0), (-470, 1230, 30, 40, 10), (60, 1540, 56, 34, 0),
    (-250, 790, 26, 20, 0), (420, 1450, 26, 20, 0), (480, 960, 26, 20, 0),
]:
    s.ellipse(cx + x, y, a, b, r, LIGHT_PINK, 7)
s.clip = None
s.stroke(E_, 12, True)
# the hole and the eye
O_ = [
    (-190, 1090), (-120, 1010), (-70, 1040), (-10, 960), (60, 1020), (130, 985), (170, 1060), (235, 1090),
    (180, 1160), (200, 1230), (110, 1250), (50, 1310), (-20, 1255), (-100, 1290), (-130, 1210),
    (-210, 1180),
]
s.fill([(cx + x, y) for x, y in O_], NAVY, SAME, 12, 0)
q = cx + 10
s.fill(
    [
        (q - 150, 1140), (q - 80, 1065), (q, 1040), (q + 80, 1065), (q + 150, 1140), (q + 80, 1200),
        (q, 1222), (q - 80, 1200),
    ],
    CREAM, SAME, 10, 3,
)
s.ellipse(q + 8, 1108, 62, 62, 0, BLUE, 9)
s.ellipse(q + 8, 1102, 31, 31, 0, BLACK, 0)
s.ellipse(q - 12, 1086, 12, 12, 0, CREAM, 0)
for l in [
    [(-190, 1090), (-270, 1060), (-300, 1110), (-390, 1070)],
    [(235, 1090), (300, 1060), (330, 1110), (400, 1080)],
    [(50, 1310), (70, 1370), (30, 1400), (60, 1450)],
    [(-10, 960), (10, 900), (-30, 870), (0, 810)],
]:
    s.stroke(np.array([(cx + x, y) for x, y in l]), 8)
# cup
s.fill(
    [
        (cx - 120, 1960), (cx - 90, 2060), (cx - 250, 2150), (cx - 330, 2225), (cx + 330, 2225),
        (cx + 250, 2150), (cx + 90, 2060), (cx + 120, 1960),
    ],
    CREAM, SAME, 12, 2,
)
s.fill(
    [
        (cx - 640, 1590), (cx - 600, 1800), (cx - 440, 1960), (cx - 200, 2030), (cx + 200, 2030),
        (cx + 440, 1960), (cx + 600, 1800), (cx + 640, 1590),
    ],
    CREAM, SAME, 12, 2,
)
s.clip = s.mask(
    smooth(
        [
            (cx - 640, 1590), (cx - 600, 1800), (cx - 440, 1960), (cx - 200, 2030), (cx + 200, 2030),
            (cx + 440, 1960), (cx + 600, 1800), (cx + 640, 1590),
        ],
        True,
        2,
    )
)
s.fill([(cx - 700, 1560), (cx + 700, 1560), (cx + 700, 1655), (cx - 700, 1655)], BLUE, SAME, 9, 0)
for i in range(-3, 4):
    blossom(s, cx + i * 170, 1800 - 10 * abs(i), 62, i * 0.5, BLUE, CREAM, 6)
s.line([(cx - 520, 1950), (cx - 200, 1985), (cx + 200, 1985), (cx + 520, 1950)], 9, c=BLUE)
s.clip = None
s.stroke(
    smooth(
        [
            (cx - 640, 1590), (cx - 600, 1800), (cx - 440, 1960), (cx - 200, 2030), (cx + 200, 2030),
            (cx + 440, 1960), (cx + 600, 1800), (cx + 640, 1590),
        ],
        True,
        2,
    ),
    12,
    True,
)
# rim over the egg
s.fill(
    [
        (cx - 655, 1560), (cx + 655, 1560), (cx + 670, 1595), (cx + 655, 1632), (cx - 655, 1632),
        (cx - 670, 1595),
    ],
    CREAM, SAME, 12, 2,
)
s.line([(cx - 240, 2165), (cx, 2180), (cx + 240, 2165)], 8, c=BLUE)
# the tiny dragon broods
D = dragon()
MD = place(0.27, cx - 15, 528, 0, 1400, 2215)
paste(s, D, MD, kw=3)
# the knight and his spoon
K = knight()
MK = place(0.30, 3180, 2170, 0, 3400, 2200)
s.ellipse(3160, 2176, 230, 18, 0, BROWN, 0)
a = apply(MK, [(2850, 925)])[0]
b = np.array([2470, 1590.0])
v = (b - a) / np.hypot(*(b - a))
n = np.array([-v[1], v[0]])
a2 = a - v * 150
s.fill([a2 - n * 15, a2 + n * 15, b + n * 10, b - n * 10], LIGHT_BLUE, SAME, 9, 0)
s.ellipse(*(a2), 24, 20, 0, LIGHT_BLUE, 9)
an = np.degrees(np.arctan2(v[1], v[0]))
c_ = b + v * 95
s.ellipse(*c_, 125, 80, an, LIGHT_BLUE, 11)
s.ellipse(*(c_ + v * 6), 92, 52, an, PALE, 6)
paste(s, K, MK, kw=3)
soft(0.7)
print_sheet(s, "03c_boiled_egg", seed=9)
