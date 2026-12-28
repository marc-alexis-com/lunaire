import cv2
import numpy as np

from lunaire import *

s = Sheet(LIGHT_PINK)
GY = 1880
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], RED, SAME, 11, 0)
F = 2090  # where the foot touches
M = place(0.86, 0, 0)
M[:, 2] = [-1290, -110]
f = lambda p: apply(M, p)
K = knight()
K0 = knight()
# no hindquarters any more: only the knight survives behind the saddle
blue = np.isin(K.color, [BLUE, LIGHT_BLUE, RED])
kill = ((Y > 1640) & (X > 2985)) | ((X > 3425) & ((Y < 1060) | (X > 3500))) & ~np.isin(
    K.color, [BLUE, LIGHT_BLUE]
)
K.color[kill] = NOTHING
K.lines[kill] = 0
# slime
tr = [
    (3000, F - 10), (3300, F - 34), (3650, F - 20), (3950, F - 34), (3950, F + 44), (3600, F + 50),
    (3300, F + 36), (3000, F + 52),
]
s.fill(tr, LIGHT_BLUE, SAME, 9, 2)
for x, w in [(3380, 70), (3620, 110)]:
    s.line([(x - w, F + 6), (x, F - 4), (x + w, F + 4)], 6, c=CREAM)
s.ellipse(1900, F + 34, 1150, 34, 0, BROWN, 0)
paste(s, K, M)
# --- the horse's chest pours down into one long foot
b0 = f([(2985, 1560), (2985, 1655)])
body = [
    (1330, 1130), (1277, 1225), (1277, 1318), (1262, 1480), (1215, 1660), (1110, 1840), (960, 1960),
    (860, 2030), (870, 2085), (960, 2112), (1500, 2112), (2200, 2112), (2800, 2110), (3250, 2106),
    (3420, 2090), (3250, 2040), (2950, 1960), (2450, 1870), (2400, 1200), (2000, 1000), (1760, 1010),
    (1640, 1010),
]
s.fill(body, PALE, SAME, 11, 2)
s.tone(
    [
        (1290, 1330), (1330, 1500), (1270, 1690), (1160, 1860), (1010, 1980), (900, 2050), (1000, 2060),
        (1180, 1960), (1330, 1800), (1430, 1600), (1420, 1380),
    ],
    CREAM,
)
s.tone([(1290, 1090), (1700, 1080), (1700, 1260), (1290, 1300)], PALE, SAME, 0)
L = [(880, 2046), (1200, 2040), (1700, 2050), (2300, 2046), (2900, 2050), (3360, 2078)]
s.line(L, 6)
for x in np.arange(960, 3260, 74):
    s.line([(x, 2056), (x - 14, 2082), (x - 6, 2106)], 4.5, n=1)
for q in [
    [(1360, 1420), (1370, 1560), (1310, 1720)],
    [(1480, 1440), (1500, 1620), (1430, 1800), (1330, 1920)],
    [(1600, 1500), (1640, 1700), (1600, 1860)],
    [(2560, 1800), (2760, 1920), (2980, 2000)],
]:
    s.line(q, 5.5)
for x, y in [
    (1420, 1700), (1540, 1780), (1380, 1880), (1530, 1940), (1700, 1930), (1250, 1930), (2850, 1985),
    (2700, 1960),
]:
    s.line([(x - 26, y), (x, y + 13), (x + 26, y)], 4.5)
# the forequarters and the rider again, over the join
K2 = knight()
keep = (
    ((Y < 1560) & (X < 3500))
    | ((X > 3235) & (X < 3470) & (Y < 1800) & np.isin(K0.color, [BLUE, LIGHT_BLUE, YELLOW, NAVY]))
    | ((X < 2990) & (Y < 1900))
)
kn = (
    s.mask(
        np.array(
            [
                (3262, 1440), (3470, 1440), (3450, 1600), (3475, 1700), (3470, 1770), (3410, 1805),
                (3370, 1795), (3335, 1700), (3305, 1560),
            ],
            float,
        )
    )
    > 0.5
)
keep = (
    ((Y < 1530) & ((X < 3425) | ((X < 3500) & (Y > 1060)) | np.isin(K0.color, [BLUE, LIGHT_BLUE])))
    | kn
    | (X < 2990)
)
K2.color[(X > 3400) & (Y > 1150) & (K2.color == CREAM)] = PALE
K2.color[~keep] = NOTHING
K2.lines[~keep] = 0
paste(s, K2, M)


# chimney
def chim(x, y):
    s.fill([(x - 62, y + 190), (x - 62, y), (x + 62, y), (x + 62, y + 190)], RED, SAME, 11, 0)
    s.fill([(x - 84, y - 44), (x + 84, y - 44), (x + 84, y + 4), (x - 84, y + 4)], CREAM, SAME, 10, 0)
    for yy in (52, 100):
        s.line([(x - 60, y + yy), (x + 60, y + yy)], 4, n=0)
    for xx, yy in [(-10, 28), (26, 76), (-26, 76)]:
        s.line([(x + xx, y + yy - 22), (x + xx, y + yy + 22)], 4, n=0)
    for q, r in [((60, -130), 40), ((130, -220), 54), ((250, -300), 70)]:
        s.ellipse(x + q[0], y + q[1], r * 1.25, r, 0, CREAM, 9)
        arc_line(s, x + q[0], y + q[1], r * 0.6, r * 0.5, 150, 400, 5)


chim(2230, 420)
# --- the shell
cx, cy = 2080, 1130
a = np.linspace(0, 2 * np.pi * 2.75, 70)
g = np.exp(-a * 0.155)
R0 = 590 * g
rad = 340 * g
A0 = np.radians(112)
sgn = -1
spn = np.stack([cx + R0 * 1.06 * np.cos(A0 + sgn * a), cy + R0 * np.sin(A0 + sgn * a)], 1)
al = np.r_[0, np.cumsum(np.hypot(*np.diff(spn, axis=0).T))]
rad = np.interp(np.linspace(0, al[-1], 400), al, rad)
s.ellipse(cx, cy, 40, 40, 0, ORANGE, 0)
s.tube(spn, list(rad), ORANGE, YELLOW, rings=104, lw=12, ringw=6, side=1, cap=True)
u_ = np.array([np.cos(A0) * 1.03, np.sin(A0)])
s.tube(
    [
        np.array([cx, cy]) + u_ * v + np.array([-1, -0.4]) * w
        for v, w in ((290, 8), (400, 45), (620, 50), (900, 0))
    ],
    [44, 50, 50, 50], CREAM, None,
    lw=11,
)
# window with the lady of the house
wx, wy = 2548, 1130
ar = [(wx + 135 * np.cos(v), wy - 40 + 135 * np.sin(v)) for v in np.linspace(np.pi, 2 * np.pi, 30)] + [
    (wx + 135, wy + 165),
    (wx - 135, wy + 165),
]
s.fill([(wx + (x - wx) * 1.22, wy + (y - wy) * 1.16) for x, y in ar], CREAM, SAME, 10, 0)
s.fill(ar, NAVY, SAME, 9, 0)
P_ = princess(True)
m = np.zeros((H, W), np.uint8)
cv2.fillPoly(m, [np.int32(np.array(ar))], 1)
m = cv2.erode(m, np.ones((9, 9)))
MP = np.array([[-1.02, 0, wx + 1.02 * 560], [0, 1.02, wy - 1.02 * 1195]])
o = Sheet(NOTHING)
paste(o, P_, MP)
o.color[m == 0] = NOTHING
o.lines[m == 0] = 0
q = o.color != NOTHING
s.color[q] = o.color[q]
s.lines = np.where(q | (o.lines > 0.3), o.lines, s.lines)
s.fill(
    [(wx - 190, wy + 155), (wx + 190, wy + 155), (wx + 190, wy + 200), (wx - 190, wy + 200)],
    BLUE, SAME, 10, 0,
)
# the back of the animal comes up round the shell
lip = smooth(
    [
        (1640, 1180), (1660, 1360), (1740, 1540), (1900, 1690), (2150, 1770), (2450, 1780), (2680, 1800),
        (2860, 1910), (3040, 1985), (3230, 2034),
    ],
    False,
    3,
)
s.ink(s.mask(np.vstack([lip, [(3230, 2036), (1500, 2036), (1500, 1560), (1560, 1180)]])), PALE)
s.stroke(lip, 11)
for q in [[(2050, 1850), (2350, 1890), (2650, 1870)], [(2500, 1940), (2700, 1950), (2880, 2000)]]:
    s.line(q, 5.5)
for x, y in [
    (1700, 1750), (1800, 1850), (1940, 1930), (2200, 1960), (2420, 1975), (2750, 1850), (1640, 1900),
]:
    s.line([(x - 26, y), (x, y + 13), (x + 26, y)], 4.5)
keep = (
    kn
    | ((X < 3420) & (Y < 1530))
    | (
        (cv2.dilate((np.isin(K0.color, [RED, BLUE]) & (X < 3500)).astype(np.uint8), np.ones((11, 11))) > 0)
        & (Y < 1475)
        & (X < 3500)
    )
)
K2.color[~keep] = NOTHING
K2.lines[~keep] = 0
paste(s, K2, M)
s.line([(1628, 806), (1665, 800), (1712, 816)], 7, n=2)
# snail's horns on the horse
for q in [
    [(1140, 850), (1090, 740), (1010, 650), (900, 600)],
    [(1175, 800), (1160, 680), (1110, 560), (1040, 480)],
]:
    s.tube(q, [24, 17, 14, 14], PALE, None, lw=9, cap=False)
    x, y = q[-1]
    s.ellipse(x - 10, y - 14, 42, 40, 0, CREAM, 10)
    s.ellipse(x - 22, y - 14, 17, 19, 0, BLACK, 0)
    s.fill(
        [(x - 52, y - 20), (x - 40, y - 48), (x - 10, y - 58), (x + 22, y - 46), (x + 32, y - 20)],
        PALE, SAME, 8, 1,
    )
# finish line: a real snail has already won
x, y = 330, 2080
s.ellipse(x + 10, y + 4, 90, 12, 0, BROWN, 0)
s.fill([(x - 10, y), (x + 10, y), (x + 10, y - 760), (x - 10, y - 760)], YELLOW, SAME, 9, 0)
s.ellipse(x, y - 775, 24, 24, 0, YELLOW, 9)
fl = lambda u, v: (x + 10 + u * 330, y - 740 + v * 220 + 26 * np.sin(u * 5.5))
U = np.linspace(0, 1, 30)
s.fill([fl(u, 0) for u in U] + [fl(u, 1) for u in U[::-1]], CREAM, SAME, 10, 0)
for i in range(6):
    for j in range(4):
        if (i + j) % 2:
            uu = np.linspace(i / 6, (i + 1) / 6, 7)
            s.tone([fl(u, j / 4) for u in uu] + [fl(u, (j + 1) / 4) for u in uu[::-1]], BLACK, SAME, 0)
x, y = 235, 2230
s.ellipse(x + 20, y + 4, 150, 13, 0, BROWN, 0)
s.fill(
    [
        (x - 125, y - 85), (x - 100, y - 100), (x - 72, y - 82), (x - 60, y - 40), (x + 60, y - 32),
        (x + 170, y), (x - 90, y), (x - 118, y - 40),
    ],
    CREAM, SAME, 9, 2,
)
s.ellipse(x + 22, y - 88, 74, 70, 0, PURPLE, 10)
tt = np.linspace(0, 1, 50)
s.stroke(
    np.stack(
        [x + 22 + (1 - tt) * 62 * np.cos(tt * 11 + 1.5), y - 88 + (1 - tt) * 60 * np.sin(tt * 11 + 1.5)], 1
    ),
    6,
)
for e in (-132, -92):
    s.line([(x - 100, y - 88), (x + e, y - 150)], 6, n=0)
    s.ellipse(x + e, y - 152, 9, 9, 0, BLACK, 0)
print_sheet(s, "05c_snail_horse", seed=5)
