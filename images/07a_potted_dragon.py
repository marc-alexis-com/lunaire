import numpy as np

from _garden import *

s = Sheet(LIGHT_PINK)
ground(s, 1890, DARK_GREEN, 40)
# mushroom stand + princess
mushroom(s, 560, 1392, 1010, 330, 2120)
# --- pot
cx, ry = 2080, 1545
shadow(s, cx + 30, 2212, 470, 34)
# far rim, soil
s.ellipse(cx, ry, 500, 74, 0, CREAM, 12)
s.ellipse(cx, ry + 6, 440, 54, 0, BROWN, 9)
# plant
A = dict(shade=DARK_GREEN, belly=YELLOW, rings=58, scales=62, lw=11, ringw=5.0)
s.clip = None
right_wing(s, scale_and_move(0.60, 2905 - 0.60 * 1600, 1270 - 0.60 * 1400), 12)
sp = [
    (2060, 1575), (2040, 1440), (2160, 1330), (2420, 1350), (2760, 1390), (3000, 1220), (3040, 930),
    (2900, 690), (2620, 610),
]
leaf(s, 2100, 1390, -62, 330, 105)
s.tube(sp, [74, 78, 84, 92, 100, 108, 112, 112, 105], GREEN, side=1, **A)
leaf(s, 2440, 1290, -28, 1, 1) if False else None
# soil mound in front of the stem
s.fill(
    [(1900, 1590), (1960, 1555), (2030, 1566), (2090, 1548), (2170, 1560), (2240, 1592), (2070, 1606)],
    BROWN, SAME, 9, 2,
)
# little tail-tip sprouts
for x, y, h_, g in [(2330, 1575, 110, 1), (1800, 1572, 90, -1)]:
    s.tube(
        [
            (x, y), (x - 8 * g, y - h_ * 0.6), (x + 20 * g, y - h_), (x + 52 * g, y - h_ * 0.85),
            (x + 40 * g, y - h_ * 0.6),
        ],
        [20, 17, 14, 10, 6], GREEN, None,
        rings=16,
        lw=8,
        ringw=3,
    )
# pot body
s.fill(
    [
        (cx - 500, ry), (cx - 505, ry + 90), (cx - 440, ry + 110), (cx - 400, ry + 400),
        (cx - 300, ry + 640), (cx - 200, ry + 668), (cx + 200, ry + 668), (cx + 300, ry + 640),
        (cx + 400, ry + 400), (cx + 440, ry + 110), (cx + 505, ry + 90), (cx + 500, ry),
    ]
    + [(cx + 500 * np.cos(t), ry + 74 * np.sin(t)) for t in np.linspace(0.15, np.pi - 0.15, 14)],
    BLUE, SAME, 12, 1,
)
s.fill(
    [(cx + 500 * np.cos(t), ry + 74 * np.sin(t)) for t in np.linspace(0, np.pi, 24)]
    + [(cx - 500, ry + 80)]
    + [(cx + 500 * np.cos(t), ry + 82 + 74 * np.sin(t)) for t in np.linspace(np.pi, 0, 24)]
    + [(cx + 500, ry)],
    CREAM, SAME, 11, 0,
)
for t in np.linspace(0.35, np.pi - 0.35, 9):
    x_, y_ = cx + 500 * np.cos(t), ry + 42 + 74 * np.sin(t)
    s.ellipse(x_, y_, 20, 20, 0, RED, 6)
sleeping_face(s, cx, ry + 385, 300, 1.3, mouth="smile")
# --- flower: petals behind, dragon head as the heart
fx, fy = 2600, 610
for i in range(9):
    petal(s, fx, fy, i * 40 + 8, 500, 175, RED, 11, ci=None)
for i in range(9):
    petal(s, fx, fy, i * 40 + 28, 385, 140, PINK, 11)
for i in range(8):
    petal(s, fx, fy, i * 45 + 5, 265, 100, CREAM, 10)
HT = lambda p: np.asarray(p, float) * [-0.92, 0.92] + [fx + 190, fy - 230]
dragon_head(s, HT, 1.2)
# --- princess with the can
MP = place(0.64, 590, 1412, 0, 650, 2360)
h = apply(MP, [(700, 1588)])[0]
s.ellipse(600, 1410, 215, 11, 0, BROWN, 0)
C0 = rotT(0, 0, 16, 0.9)
o_ = np.array(h) + [26, 4] - C0([(128, -8)])[0]
C = lambda p: C0(p) + o_
paste(s, princess(True), MP)
q = s.fill(
    [(250, 215), (330, 130), (430, -10), (505, -70), (540, -40), (470, 40), (380, 190), (262, 300)],
    YELLOW, C, 10, 2,
)
t = np.linspace(np.pi * 1.0, 2.06 * np.pi, 16)
s.tube(
    C(np.stack([128 + 138 * np.cos(t), 120 + 128 * np.sin(t)], 1)),
    [15] * 4,
    YELLOW,
    None,
    lw=9,
    cap=False,
    chunk=8,
)
s.fill([(-6, 110), (262, 110), (292, 350), (-36, 350)], ORANGE, C, 11, 1)
s.ellipse(128, 112, 134, 26, 0, BROWN, 9, C)
s.line([(-18, 190), (128, 215), (272, 190)], 7, C)
s.line([(-26, 290), (128, 318), (282, 290)], 7, C)
eye(
    s,
    *C([(128, 262)])[0],
    78, 0.9, 0, GREEN, 8, 14,
)
s.fill([(488, -112), (590, -10), (560, 18), (462, -78)], YELLOW, C, 10, 1)
Hh = lambda p: apply(MP, HN(p))
s.fill(
    [
        (694, 566), (722, 558), (752, 554), (774, 564), (776, 582), (770, 600), (756, 612), (738, 614),
        (722, 606), (700, 590),
    ],
    CREAM, Hh, 7, 2,
)
for y in (577, 590, 601):
    s.line([(738, y), (756, y + 1), (772, y - 3)], 3.4, Hh)
r0 = C([(575, 0)])[0]
print(h, r0)
for i, (u, ex) in enumerate([(-0.35, 1720), (0, 1790), (0.3, 1860)]):
    a = np.array(r0) + [u * 50, u * 50]
    b = np.array([ex, 1572])
    q = [a, a + [(b[0] - a[0]) * 0.35, 10 + u * 20], a + [(b[0] - a[0]) * 0.75, (b[1] - a[1]) * 0.35], b]
    s.line(q, 12)
    s.line(q, 7, c=LIGHT_BLUE)
# --- small pot, a flower that watches the watering
x = 3390
shadow(s, x + 12, 2116, 150, 16)
s.tube([(x, 1900), (x + 14, 1760), (x - 16, 1640), (x, 1540)], [15, 14, 13], GREEN, None, lw=9, cap=False)
leaf(s, x + 6, 1800, 58, 190, 58)
leaf(s, x + 2, 1840, -55, 170, 52)
for a in range(0, 360, 40):
    petal(s, x, 1450, a + 10, 200, 72, YELLOW, 10, tip=1, vein=False)
s.ellipse(x, 1450, 112, 112, 0, CREAM, 10)
eye(s, x, 1452, 88, -1, 0.1, BLUE, 9)
s.fill([(x - 130, 1880), (x + 130, 1880), (x + 98, 2110), (x - 98, 2110)], RED, SAME, 11, 1)
s.fill([(x - 150, 1860), (x + 150, 1860), (x + 150, 1925), (x - 150, 1925)], RED, SAME, 11, 1)
print_sheet(s, "07a_potted_dragon", seed=21)
