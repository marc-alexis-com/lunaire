import numpy as np

from _music import *

s = Sheet(PURPLE)
GY = 1900
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
s.ellipse(1130, 2205, 900, 36, 0, BROWN, 0)
s.ellipse(3340, 2212, 310, 22, 0, BROWN, 0)
# stem of the horn, behind the record
s.tube(
    [
        (1600, 1640), (1800, 1560), (1960, 1400), (1930, 1180), (1740, 1010), (1700, 780), (1850, 640),
        (2080, 650), (2300, 720),
    ],
    [52, 52, 54, 56, 60, 68, 82, 120, 190], GREEN, DARK_GREEN,
    lw=11,
    rings=0,
    cap=False,
)
for b, m, e, w in [
    ((1955, 1330), (2120, 1230), (2330, 1290), 70),
    ((1715, 960), (1570, 820), (1400, 830), 64),
]:
    b, m, e = map(np.array, (b, m, e))
    d = (e - b) / np.hypot(*(e - b))
    n = np.array([-d[1], d[0]]) * w
    s.fill(
        [
            b,
            (b + m) / 2 - n * 0.9,
            m - n,
            (m + e) / 2 - n * 0.5,
            e,
            (m + e) / 2 + n * 0.9,
            m + n * 1.1,
            (b + m) / 2 + n * 0.8,
        ],
        GREEN, SAME, 10, 2,
    )
    s.line([b, m, e], 6)
# flower: petals round a tilted mouth
fx, fy = 2430, 760
an = 14
F = rot(fx, fy, 1, an)
K_ = [(np.cos(a), np.sin(a)) for a in np.linspace(0, 2 * np.pi, 9)[:-1] + 0.2]
s.fill([(-420, -130), (-250, -250), (-60, -470), (-40, 460), (-240, 190), (-420, 90)], PINK, F, 11, 2)
for x, y in [(-150, -200), (-170, -60), (-160, 80)]:
    s.line([(-370, y * 0.35 - 10), (-250, y * 0.7), (x + 60, y * 1.6)], 6, F)
for i in (4, 5, 3, 6, 2, 7, 1, 0):
    a = 0.2 + i * np.pi / 4
    c, d = np.cos(a), np.sin(a)
    s.ellipse(c * 205, d * 395, 185, 215, 0, PINK, 11, F)

s.ellipse(0, 0, 285, 450, 0, LIGHT_PINK, 0, F)
for i in range(8):
    a = 0.2 + i * np.pi / 4
    c, d = np.cos(a), np.sin(a)
    s.line([F([(c * 150, d * 250)])[0], F([(c * 240, d * 400)])[0], F([(c * 315, d * 520)])[0]], 7)
s.ellipse(0, 0, 190, 300, 0, YELLOW, 10, F)
s.ellipse(12, 0, 150, 240, 0, BLACK, 8, F)
# the sung fish
B = rot(2510, 775, 1.28, 8)
s.clip = 1 - (
    (
        (X - F([(12, 0)])[0][0]) * np.cos(np.radians(an)) + (Y - F([(12, 0)])[0][1]) * np.sin(np.radians(an))
        < 0
    )
).astype(np.float32)
m0 = np.zeros((H, W), np.float32)
q = Sheet(0)
q.ellipse(12, 0, 150, 240, 0, 1, 0, F)
s.clip = np.maximum(s.clip, (q.color == 1).astype(np.float32))
s.fill([(210, -150), (270, -290), (420, -310), (520, -240), (470, -120)], ORANGE, B, 11, 2)
for x in (290, 350, 410):
    s.line([(x, -160), (x + 30, -265)], 6, B)
s.fill(
    [
        (-330, -60), (80, -150), (300, -185), (480, -165), (620, -90), (690, 10), (620, 100), (480, 165),
        (300, 180), (80, 145), (-330, 60),
    ],
    CREAM, B, 12, 3,
)
for p in [
    [(90, -155), (260, -190), (330, -130), (250, -60), (120, -80)],
    [(180, 60), (300, 30), (350, 110), (290, 185), (170, 165)],
]:
    s.fill(p, RED, B, 0, 2)
fp = B(
    np.array(
        [
            (-330, -60), (80, -150), (300, -185), (480, -165), (620, -90), (690, 10), (620, 100),
            (480, 165), (300, 180), (80, 145), (-330, 60),
        ],
        float,
    )
)
old = s.clip
for j in range(7):
    for i in range(-5, 8):
        x = i * 62 - 20 + 31 * (j % 2)
        y = -150 + j * 50
        if x < 390 and abs(y) < 150 - (max(0, 60 - x) * 0.32):
            tt = np.linspace(-np.pi / 2, np.pi / 2, 12)
            s.stroke(B(np.stack([x + 26 * np.cos(tt), y + 25 * np.sin(tt)], 1)), 4.5)
s.fill(
    [
        (440, -172), (560, -135), (650, -60), (690, 10), (620, 100), (480, 165), (430, 170), (480, 70),
        (485, -70),
    ],
    RED, B, 0, 2,
)
s.line([(425, -175), (478, -80), (482, 60), (425, 172)], 10, B)
s.stroke(smooth(fp, True, 3), 12, True)
s.fill([(250, 120), (330, 90), (400, 120), (370, 250), (270, 330), (200, 290)], ORANGE, B, 11, 2)
for x in (270, 310):
    s.line([(x + 40, 130), (x - 10, 280)], 6, B)
arc_line(s, *B([(565, -45)])[0], 52, 30, 10, 170, 9)
for a in (35, 90, 145):
    v = np.radians(a)
    p = B([(565, -45)])[0] + [52 * np.cos(v), 30 * np.sin(v)]
    s.line([p, p + [14 * np.cos(v), 20]], 6, n=0)
s.ellipse(530, 45, 36, 22, 0, PINK, 0, B)
s.ellipse(690, 18, 40, 50, 0, LIGHT_PINK, 10, B)
s.ellipse(696, 18, 19, 28, 0, BLACK, 0, B)
s.clip = None
hq = np.linspace(np.pi / 2, 1.5 * np.pi, 60)
s.stroke(F(np.stack([12 + 150 * np.cos(hq), 240 * np.sin(hq)], 1)), 9)
for x, y, r in [(3560, 820, 36), (3660, 700, 54), (3590, 540, 30)]:
    s.ellipse(x, y, r, r, 0, LIGHT_BLUE, 8)
    s.line([(x - r * 0.5, y), (x - r * 0.35, y - r * 0.4), (x, y - r * 0.55)], 5)
# box
for x in (480, 1690):
    s.fill(
        [(x - 90, 2080), (x + 90, 2080), (x + 60, 2160), (x + 110, 2200), (x - 110, 2200), (x - 60, 2160)],
        YELLOW, SAME, 11, 2,
    )
s.fill([(380, 1660), (1790, 1660), (1790, 2110), (380, 2110)], RED, SAME, 12, 0)
s.fill([(340, 1600), (1830, 1600), (1830, 1690), (340, 1690)], ORANGE, SAME, 12, 0)
s.fill([(340, 2050), (1830, 2050), (1830, 2120), (340, 2120)], ORANGE, SAME, 12, 0)
s.fill([(470, 1760), (1700, 1760), (1700, 1985), (470, 1985)], BLUE, SAME, 10, 0)
for i in range(5):
    blossom(s, 620 + i * 232, 1872, 74, 0.3 + i, CREAM, YELLOW, 7)
s.line([(1800, 1870), (1960, 1870), (1970, 1990), (2010, 2000)], 15, n=1)
s.line([(1800, 1870), (1955, 1870), (1965, 1990)], 8, c=YELLOW, n=1)
s.ellipse(1985, 2010, 58, 34, 0, PINK, 10)
s.ellipse(1802, 1870, 28, 34, 0, YELLOW, 9)
# record on the box
s.ellipse(1050, 1600, 650, 150, 0, NAVY, 12)
s.ellipse(1050, 1575, 650, 150, 0, BLACK, 12)
for r in (0.92, 0.84, 0.76, 0.68, 0.60, 0.52):
    for a0, a1 in ((15, 75), (195, 255)):
        arc_line(s, 1050, 1575, 650 * r, 150 * r, a0 + r * 20, a1 + r * 20, 3, c=PALE)
s.ellipse(1050, 1575, 220, 52, 0, CREAM, 8)
s.ellipse(1050, 1575, 13, 6, 0, BLACK, 0)
# knight on it, the lance is the needle
MK = place(0.62, 1180, 1610, 0, 3100, 2195)
a = apply(MK, [(2850, 925)])[0]
b = np.array([600, 1545.0])
v = (b - a) / np.hypot(*(b - a))
n = np.array([-v[1], v[0]]) * 12
s.ellipse(1200, 1602, 340, 20, 0, NAVY, 0)
s.fill([a - n - v * 330, a + n - v * 330, b + n * 0.7, b - n * 0.7], YELLOW, SAME, 8, 0)
s.fill([b - v * 60 - n * 3, b - v * 60 + n * 3, b + v * 12], CREAM, SAME, 9, 0)
paste(s, knight(), MK)
for i in (0, 1):
    arc_line(s, 600, 1560, 75 + i * 45, 22 + i * 14, 150, 215, 6, c=CREAM)
# princess waits with the bowl
MP = Tm(0.74, 3390, 2205, 560, 2360)
paste(s, princess(), MP)
h = apply(MP, [(720, 1600)])[0]
bx, by = h[0] - 105, h[1] - 125
s.ellipse(bx, by, 165, 150, 0, LIGHT_BLUE, 11)
s.fill(
    [(bx - 160, by - 10), (bx + 160, by - 10), (bx + 130, by + 90), (bx, by + 143), (bx - 130, by + 90)],
    BLUE, SAME, 0, 2,
)
s.ellipse(bx, by - 128, 105, 26, 0, PALE, 10)
s.line([(bx - 125, by - 20), (bx - 115, by - 70), (bx - 85, by - 100)], 7, c=CREAM)
s.fill(
    [
        (h[0] - 55, h[1] - 8),
        (h[0] - 8, h[1] - 22),
        (h[0] + 15, h[1] + 2),
        (h[0] - 10, h[1] + 18),
        (h[0] - 60, h[1] + 14),
    ],
    CREAM, SAME, 7, 2,
)
small(s)
print_sheet(s, "15b_fish_gramophone", seed=5)
