import numpy as np

from _music import *

s = Sheet(YELLOW)
GY = 1960
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], RED, SAME, 11, 0)
s.ellipse(1960, 2215, 1150, 34, 0, BROWN, 0)
s.ellipse(485, 2215, 330, 22, 0, BROWN, 0)
s.ellipse(3500, 2212, 270, 20, 0, BROWN, 0)


def paw(x, w, back=False):
    c = DARK_GREEN if back else GREEN
    y = 2150 if back else 2200
    s.tube(
        [(x + 20, 1700), (x + 45, 1850), (x + 5, 1990), (x, y - 50)],
        [w * 1.25, w * 1.1, w * 0.75, w * 0.7],
        c,
        None if back else DARK_GREEN,
        lw=11,
        cap=False,
    )
    s.fill(
        [
            (x - w * 0.8, y - 95), (x + w * 0.7, y - 95), (x + w * 0.95, y - 20), (x + w * 0.7, y + 8),
            (x - w * 1.7, y + 8), (x - w * 1.9, y - 28), (x - w * 1.2, y - 70),
        ],
        c, SAME, 11, 2,
    )
    for i in range(3):
        u = x - w * 1.75 + i * w * 0.72
        s.fill([(u - 30, y - 22), (u + 28, y - 30), (u + 18, y + 14), (u - 38, y + 18)], CREAM, SAME, 8, 1)


paw(1290, 62, True)
paw(2900, 62, True)
# tail = the strap the knight pulls
MK = Tm(0.44, 3470, 2200, 3100, 2195)
h = apply(MK, [(2850, 925)])[0]
s.tube(
    [
        (2860, 1560), (3060, 1500), (3120, 1300), (3060, 1120), (2920, 1130), (2920, 1270), (3080, 1330),
        (3260, 1420), (3420, 1600),
        tuple(h + [-10, 6]),
    ],
    [110, 92, 74, 60, 50, 42, 36, 30, 24, 18], GREEN, DARK_GREEN,
    rings=40,
    lw=10,
    belly=YELLOW,
    scales=44,
    side=-1,
)
paste(s, knight(), MK)
# bellows
N = 22
t = np.linspace(0, 1, N * 2 + 1)
xs = 1290 + t * 1430
top = 1180 - 215 * np.sin(np.pi * t)
bot = 1830 - 150 * np.sin(np.pi * t)
z = np.where(np.arange(len(t)) % 2, -34, 16)
tp = np.stack([xs - 40 * np.cos(np.pi * t) * 0, top + z], 1)
bt = np.stack([xs, bot - z], 1)
for i in range(N * 2):
    s.fill([tp[i], tp[i + 1], bt[i + 1], bt[i]], [CREAM, PINK][i % 2], SAME, 8, 0)
for i in range(1, N * 2, 2):
    for P, d in ((tp[i], 1), (bt[i], -1)):
        s.fill(
            [P + [-16, 0 + d * 30], P + [0, -d * 8], P + [16, d * 30], P + [0, d * 52]], YELLOW, SAME, 6, 0
        )
# neck
s.tube(
    [(1090, 1330), (1120, 1120), (1190, 900), (1200, 640), (1060, 420), (860, 400), (740, 560)],
    [205, 185, 160, 145, 135, 125, 112],
    GREEN,
    side=-1,
    **A_
)
H_ = loc(0.78, 880, 350, -1)
head(s, H_, 1.05)


# end cases
def case(x0, x1, y0, y1):
    s.fill(
        [
            (x0, y0 + 70), (x0 + 70, y0), (x1 - 40, y0), (x1, y0 + 40), (x1, y1 - 40), (x1 - 40, y1),
            (x0 + 70, y1), (x0, y1 - 70),
        ],
        GREEN, SAME, 12, 2,
    )
    s.line([(x0 + 45, y0 + 100), (x0 + 100, y0 + 45), (x1 - 60, y0 + 45)], 7)
    s.line([(x0 + 45, y1 - 100), (x0 + 100, y1 - 45), (x1 - 60, y1 - 45)], 7)
    s.fill(
        [(x1 - 62, y0 - 14), (x1 + 12, y0 - 14), (x1 + 12, y1 + 14), (x1 - 62, y1 + 14)], YELLOW, SAME, 11, 1
    )


paw(1010, 74)
paw(2760, 74)
case(850, 1310, 1150, 1870)


# scallop scales on the case, then the grille
def scal(x0, x1, y0, y1):
    for j, y in enumerate(range(y0, y1, 46)):
        for x in range(x0 + 38 * (j % 2), x1 - 60, 76):
            tt = np.linspace(0, np.pi, 14)
            s.stroke(np.stack([x + 36 + 36 * np.cos(tt), y + 32 * np.sin(tt)], 1), 5)


scal(960, 1240, 1240, 1800)
for k in range(12):  # keys
    y = 1210 + k * 50
    s.fill([(690, y), (900, y), (900, y + 50), (690, y + 50)], CREAM, SAME, 9, 0)
for k in (0, 1, 3, 4, 5, 7, 8, 10):
    y = 1210 + k * 50 + 36
    s.fill([(775, y), (906, y), (906, y + 30), (775, y + 30)], BLACK, SAME, 0, 0)
s.fill([(896, 1185), (945, 1185), (945, 1835), (896, 1835)], ORANGE, SAME, 11, 1)


def case2(x0, x1, y0, y1):
    s.fill(
        [
            (x0, y0 + 40), (x0 + 40, y0), (x1 - 110, y0), (x1, y0 + 130), (x1, y1 - 130), (x1 - 110, y1),
            (x0 + 40, y1), (x0, y1 - 40),
        ],
        GREEN, SAME, 12, 2,
    )
    s.fill(
        [(x0 - 12, y0 - 14), (x0 + 62, y0 - 14), (x0 + 62, y1 + 14), (x0 - 12, y1 + 14)], YELLOW, SAME, 11, 1
    )


case2(2700, 3030, 1160, 1860)
for i in range(3):
    for j in range(7):
        s.ellipse(2815 + i * 68, 1290 + j * 72, 22, 22, 0, [CREAM, PINK, CREAM][i], 8)
# the moon sleeps on top
mx, my = 2005, 812
s.ellipse(mx, my, 160, 160, 0, CREAM, 11)
for x, y, a, b in [(-75, -95, 26, 18), (85, -90, 20, 15), (108, 50, 14, 20), (-30, 118, 24, 12)]:
    s.ellipse(mx + x, my + y, a, b, 20, PALE, 6)
sleeping_face(s, mx, my, 150, 0.8)
MP = place(0.76, 560, 2205, 0, 560, 2360)
paste(s, princess(), MP)
note(s, 200, 1300, 0.85, BLUE, -8)
note(s, 85, 1010, 0.75, PINK, 8, True)
small(s)
print_sheet(s, "15a_accordion_dragon", seed=3)
