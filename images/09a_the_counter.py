import numpy as np

from _office import *

s = Sheet(RED)
GY = 1900
horizon(s, GY, 50)
CX0, CX1, CT, CB = 2760, 3640, 1420, 2060
# clerk, then her counter
s.ellipse((CX0 + CX1) / 2, CB + 6, 520, 30, 0, BROWN, 0)
P = princess(True)
MP = mir(1.0, 3130, 2010, 560, 2360)
MPi = 2010 - 2360
cut = Y + MPi > CT + 20
P.color[cut] = NOTHING
P.lines[cut] = 0
paste(s, P, MP)
papers(s, 3440, CT - 20, -60, 300, seed=4)
box(s, CX0, CT, CX1, CB, BLUE)
box(s, CX0 + 70, CT + 130, CX1 - 70, CB - 80, PURPLE, 8)
stamp(s, (CX0 + CX1) / 2, (CT + CB) / 2 + 30, 130, "eye", YELLOW)
s.tone(
    np.stack([(CX0 + CX1) / 2 + 0 * np.arange(3), (CT + CB) / 2 + 30 + 0 * np.arange(3)], 1), YELLOW, SAME, 0
)
box(s, CX0 - 60, CT - 30, CX1 + 60, CT + 40, ORANGE)
s.fill(
    [(2960, CT - 30), (2965, CT - 75), (3010, CT - 100), (3055, CT - 75), (3060, CT - 30)], YELLOW, SAME, 9, 2
)
s.ellipse(3010, CT - 108, 13, 13, 0, YELLOW, 7)
# the moon, first in line
mx, my, mr = 2245, 960, 400
s.ellipse(mx + 20, 2075, 240, 22, 0, BROWN, 0)
for x, fx in [(-120, 2068), (110, 2080)]:
    limb(s, [(mx + x, my + mr - 40), (mx + x - 8, 1560), (mx + x + 10, 1780), (mx + x, fx - 30)], 22, PALE)
    shoe(s, mx + x, fx, 1.25, RED)
s.ellipse(mx, my, mr, mr, 0, CREAM, 12)
for x, y, a, b in [
    (110, -300, 70, 46), (-120, -290, 32, 22), (265, -190, 36, 28), (-315, 40, 28, 44),
    (-240, 250, 50, 36), (60, 330, 46, 24),
]:
    s.ellipse(mx + x, my + y, a, b, 20, PALE, 7)
sleeping_face(s, mx + 60, my + 10, mr * 0.85, 1.15, mouth="flat")
s.fill([(2650, 1290), (2820, 1265), (2850, 1470), (2680, 1495)], CREAM, SAME, 9, 0)
stamp(s, 2752, 1382, 46, "moon")
limb(s, [(2470, 1230), (2540, 1340), (2610, 1395), (2680, 1400)], 20, CREAM)
s.fill(
    [(2650, 1370), (2700, 1362), (2735, 1385), (2738, 1412), (2700, 1432), (2650, 1428)], CREAM, SAME, 9, 2
)
# the dragon, second, with its number
A = dict(shade=DARK_GREEN, belly=YELLOW, rings=60, scales=62, lw=11, ringw=5.0)
s.ellipse(1130, 2100, 640, 34, 0, BROWN, 0)
s.tube(
    [
        (560, 1330), (500, 1420), (560, 1520), (680, 1480), (700, 1370), (610, 1290), (480, 1330),
        (440, 1560), (520, 1850), (800, 1975), (1130, 1985), (1420, 1900), (1440, 1660), (1240, 1440),
        (1120, 1180), (1130, 900), (1220, 760),
    ],
    [10, 20, 30, 40, 50, 60, 72, 86, 100, 112, 122, 130, 138, 138, 130, 122, 118],
    GREEN,
    side=-1,
    **A
)
TH = at(1100, 560, 0.76)
mane(s, TH, 0.95)
dragon_head(s, TH, 1.05, tongue=False)
T = at(1500, 1330, 1.1, 8)
s.fill([(-70, -95), (70, -95), (70, 95), (-70, 95)], PALE, T, 9, 0)
stamp(s, 1500, 1320, 52, "star", BLUE, 8)
limb(s, [(1140, 1290), (1190, 1400), (1290, 1440), (1420, 1400)], 30, GREEN, 10)
s.fill(
    [
        (1385, 1355), (1440, 1345), (1480, 1362), (1484, 1388), (1455, 1398), (1476, 1412), (1466, 1436),
        (1430, 1440), (1385, 1436),
    ],
    GREEN, SAME, 10, 2,
)
for x, y in [(1482, 1374), (1468, 1424)]:
    s.fill([(x - 8, y - 13), (x + 34, y + 4), (x - 8, y + 13)], YELLOW, SAME, 6, 1)
s.ellipse(1142, 1285, 36, 36, 0, GREEN, 0)
# the knight, third, no hurry
s.ellipse(235, 2032, 95, 11, 0, BROWN, 0)
paste(s, knight(), mir(0.2, 235, 2030, 3420, 2195), kw=5)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.55, SHIFTS[q_][1] * 0.55)
print_sheet(s, "09a_the_counter", seed=9)
