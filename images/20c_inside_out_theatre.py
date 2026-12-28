import numpy as np

from _finale import *

s = Sheet(CREAM)
GY = 1830
ground(s, GY, BLUE)
A = dict(shade=DARK_GREEN, belly=YELLOW, rings=48, scales=52, lw=11, ringw=4.5)
X0, X1, Y0, Y1 = 1900, 3620, 330, 2060
s.ellipse(2760, Y1 + 40, 1010, 34, 0, BROWN, 0)
# --- the house, seen from the stage
R4 = lambda x0, x1, y0, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
s.fill(R4(X0, X1, Y0, Y1), NAVY, SAME, 12, 0)
box = s.mask(np.array(R4(X0 + 6, X1 - 6, Y0 + 6, Y1), float))
s.clip = box


def rail(y, h, c):
    s.fill(R4(X0 - 20, X1 + 20, y, y + h), c, SAME, 11, 0)
    s.fill(R4(X0 - 20, X1 + 20, y - 24, y + 18), YELLOW, SAME, 9, 0)
    for x in range(X0 + 120, X1, 170):
        arc_line(s, x, y + 50, 62, h * 0.42, 10, 170, 9)
        arc_line(s, x, y + 50, 62, h * 0.42, 12, 168, 5, c=YELLOW)


for x, l, sh in [(2370, 0.12, 0), (2790, 0, 1), (3200, -0.12, 0)]:
    eyecloud(s, x, 840, 124, l, bool(sh))
rail(960, 130, PURPLE)
for i, x in enumerate([2280, 2610, 2950, 3280]):
    s.fill(
        [
            (x - 112, 1390), (x - 104, 1250), (x - 62, 1130), (x, 1092), (x + 62, 1130), (x + 104, 1250),
            (x + 112, 1390), (x, 1470),
        ],
        [CREAM, LIGHT_PINK, CREAM, LIGHT_BLUE][i],
        SAME, 11, 3,
    )
    sleeping_face(s, x, 1280, 104, 0.8, one_open=False, mouth="o" if i == 1 else "smile")
rail(1410, 140, PURPLE)
for i, x in enumerate([2230, 2590, 2960, 3320]):
    eyeball(
        s, x, 1755, 140,
        [-0.2, -0.1, 0.1, 0.2][i] * 0 - 0.18,
        0,
        [BLUE, GREEN, ORANGE, BLUE][i],
        [LIGHT_PINK, GREEN, PINK, ORANGE][i],
    )
rail(1890, 200, PURPLE)
# curtains
for sg, xe in ((1, X0), (-1, X1)):
    F = lambda p, sg=sg, xe=xe: np.asarray(p, float) * [sg, 1] + [xe, 0]
    s.fill(
        [
            (-30, 300), (470, 300), (440, 700), (330, 1080), (180, 1330), (180, 1400), (250, 1600),
            (290, 2100), (-30, 2100),
        ],
        RED, F, 12, 2,
    )
    for a, b, c in [(70, 40, 60), (160, 75, 120), (250, 105, 170), (340, 130, 215)]:
        s.line([(a, 400), (a * 0.92, 900), (b, 1330)], 5.5, F)
        s.line([(b, 1400), (c, 1700), (c + 8, 2070)], 5.5, F)
    s.fill([(-20, 1330), (110, 1350), (200, 1320), (208, 1392), (110, 1428), (-20, 1405)], YELLOW, F, 10, 1)
# valance
for i in range(5):
    w = (X1 - X0) / 5
    x = X0 + w * (i + 0.5)
    s.fill(
        [(x - w * 0.56, 300), (x + w * 0.56, 300), (x + w * 0.5, 470), (x, 600), (x - w * 0.5, 470)],
        RED, SAME, 11, 2,
    )
    for u in (0.35, 0.7):
        arc_line(s, x, 360, w * 0.47 * (0.6 + 0.4 * u), 205 * u, 12, 168, 5)
    s.line([(x - w * 0.47, 490), (x - w * 0.2, 575), (x, 592), (x + w * 0.2, 575), (x + w * 0.47, 490)], 13)
    s.line(
        [(x - w * 0.47, 490), (x - w * 0.2, 575), (x, 592), (x + w * 0.2, 575), (x + w * 0.47, 490)],
        8,
        c=YELLOW,
    )
s.clip = None
# frame
for x in (X0 - 105, X1 - 5):
    s.fill(R4(x, x + 110, Y0 - 20, Y1), YELLOW, SAME, 12, 0)
    s.line([(x + 38, Y0 + 80), (x + 38, Y1 - 90)], 5, n=0)
    s.line([(x + 74, Y0 + 80), (x + 74, Y1 - 90)], 5, n=0)
    s.fill(R4(x - 22, x + 132, Y1 - 70, Y1 + 30), ORANGE, SAME, 11, 0)
s.fill(R4(X0 - 150, X1 + 150, Y0 - 110, Y0 + 30), YELLOW, SAME, 12, 0)
s.line([(X0 - 130, Y0 - 15), (X1 + 130, Y0 - 15)], 5, n=0)
eyeball(s, (X0 + X1) / 2, Y0 - 60, 120, 0, 0.05, BLUE, PINK, 12)
# --- the actors, on their dragon
s.ellipse(860, 2098, 640, 34, 0, BROWN, 0)
sp = [
    (760, 520), (560, 480), (340, 600), (230, 900), (230, 1300), (330, 1680), (620, 1930), (1000, 1990),
    (1370, 1940), (1600, 1770), (1660, 1540), (1610, 1340), (1500, 1230), (1420, 1290), (1470, 1380),
]
s.tube(sp, [116, 126, 136, 142, 146, 150, 152, 150, 136, 108, 78, 54, 38, 26, 14], GREEN, **A)
_r = np.radians(-4)
HT = lambda p: (np.asarray(p, float) - [190, 240]) * 0.8 @ np.array(
    [[np.cos(_r), np.sin(_r)], [-np.sin(_r), np.cos(_r)]]
) + [760, 520]
dhead(s, HT, 1.25)
M = place(0.33, 1280, 1850, -8, 3560, 2205)
M[:, 0] *= -1
M[:, 2] = [1190, 1852] - M[:, :2] @ np.array([3560, 2205])
paste(s, knight(), M, kw=3)
paste(s, princess(), place(0.44, 780, 1868, 0, 560, 2360), kw=3)
soft()
print_sheet(s, "20c_inside_out_theatre", seed=9)
