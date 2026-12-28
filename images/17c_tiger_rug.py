import cv2
import numpy as np

from _animals import *

s = Sheet(PURPLE)
GY = 1500
ground(s, GY, LIGHT_PINK)
cx = 1980
m_ = lambda P: [(2 * cx - x, y) for x, y in P[::-1]]
# --- tail with the moon on it
moon(s, 3270, 560, 240)
# --- pelt lying flat: red felt border, then the skin
half = [
    (cx, 1560), (cx - 420, 1570), (cx - 640, 1600), (cx - 800, 1560), (cx - 1010, 1545), (cx - 1080, 1600),
    (cx - 980, 1665), (cx - 840, 1700), (cx - 900, 1800), (cx - 1020, 1920), (cx - 1290, 1950),
    (cx - 1420, 2030), (cx - 1370, 2130), (cx - 1180, 2160), (cx - 960, 2110), (cx - 700, 2130),
    (cx - 400, 2170), (cx, 2190),
]
P = np.array(half + m_(half)[1:-1], float)
pel = s.mask(smooth(P, True, 3))
un = cv2.dilate((pel > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (111, 75))) * 255
edge(s, un, RED, 12)
s.tone
s.fill(P, ORANGE, SAME, 12, 3)
# tail
tl = [
    (cx + 640, 1640), (cx + 860, 1500), (cx + 900, 1250), (cx + 960, 1040), (cx + 1130, 930),
    (cx + 1370, 900), (cx + 1560, 760), (cx + 1600, 560), (cx + 1500, 380), (cx + 1350, 300),
    (cx + 1220, 300),
]
p, d, nn, r = s.tube(tl, [64, 62, 58, 56, 54, 52, 50, 48, 46, 44, 40], ORANGE, lw=12)
for i in range(20, len(p) - 30, 30):
    a, b = p[i] + nn[i] * r[i], p[i] - nn[i] * r[i]
    w = d[i] * 11
    s.fill(
        [a - w, (a + b) / 2 - w + d[i] * 14, b - w, b + w, (a + b) / 2 + w + d[i] * 14, a + w],
        BLACK, SAME, 0, 1,
    )
# stripes and paws
s.clip = pel
for sg in (-1, 1):
    for x, y, L, t, g in [
        (740, 1610, 130, 30, -62), (890, 1610, 120, 28, -70), (700, 2070, 150, 34, 60),
        (860, 2040, 150, 34, 66), (1020, 2060, 140, 32, 72), (1010, 1960, 110, 28, -75),
        (760, 1800, 120, 30, 8), (850, 1720, 110, 26, 80),
    ]:
        c_, s_ = np.cos(np.radians(g)), np.sin(np.radians(g))
        q = [
            (-L, 0), (-L * 0.3, -t), (L * 0.8, -t * 1.1), (L * 1.1, 0), (L * 0.8, t * 0.8),
            (-L * 0.2, t * 0.5),
        ]
        s.fill(
            [(cx + sg * (x + u * c_ - v * s_), y + (u * s_ + v * c_) * 0.62) for u, v in q], BLACK, SAME, 0, 2
        )
s.clip = None
for sg in (-1, 1):
    s.fill(
        [
            (cx + sg * 1250, 1955), (cx + sg * 1290, 1950), (cx + sg * 1420, 2030), (cx + sg * 1370, 2130),
            (cx + sg * 1240, 2155), (cx + sg * 1200, 2060),
        ],
        CREAM, SAME, 10, 3,
    )
    for y in (2010, 2050, 2092):
        s.line([(cx + sg * 1405, y), (cx + sg * 1335, y + 8)], 7, n=1)
    s.fill(
        [
            (cx + sg * 985, 1550), (cx + sg * 1010, 1545), (cx + sg * 1080, 1600), (cx + sg * 985, 1660),
            (cx + sg * 955, 1600),
        ],
        CREAM, SAME, 9, 3,
    )
# --- the head, yawning
hy = 1130
for sg in (-1, 1):
    s.ellipse(cx + sg * 400, 730, 150, 150, 0, ORANGE, 12)
    s.ellipse(cx + sg * 400, 745, 88, 90, 0, LIGHT_PINK, 8)
hd = [
    (cx, 650), (cx - 300, 690), (cx - 500, 850), (cx - 580, 1080), (cx - 640, 1280), (cx - 600, 1500),
    (cx - 520, 1700), (cx - 480, 1950), (cx - 330, 2130), (cx, 2180),
]
sh(s, cx, 2185, 480, 34)
hp = s.fill(hd + m_(hd)[1:-1], ORANGE, SAME, 13, 3)
hm = s.mask(hp)
s.clip = hm
for sg in (-1, 1):
    for x, y, L, t, g in [
        (560, 1130, 240, 34, 30), (570, 1290, 230, 36, 10), (560, 1480, 200, 34, -20),
        (500, 1690, 150, 30, -30),
    ]:
        s.fill(
            [
                (cx + sg * (x + 90), y - t - g), (cx + sg * (x - L * 0.7), y + g),
                (cx + sg * (x + 90), y + t - g),
            ],
            BLACK, SAME, 0, 2,
        )
    s.fill([(cx + sg * 70, 640), (cx + sg * 130, 640), (cx + sg * 105, 790)], BLACK, SAME, 0, 1)
s.fill([(cx - 26, 630), (cx + 26, 630), (cx, 830)], BLACK, SAME, 0, 1)
s.clip = None
s.stroke(hp, 13, True)
# muzzle around the mouth
mz = [
    (cx, 1105), (cx - 190, 1090), (cx - 370, 1180), (cx - 430, 1350), (cx - 420, 1650), (cx - 400, 1900),
    (cx - 290, 2070), (cx, 2120),
]
s.fill(mz + m_(mz)[1:-1], CREAM, SAME, 11, 3)
mo = [
    (cx, 1290), (cx - 180, 1265), (cx - 320, 1350), (cx - 345, 1550), (cx - 330, 1800), (cx - 270, 1960),
    (cx, 2010),
]
mp = s.fill(mo + m_(mo)[1:-1], RED, SAME, 12, 3)
mi = [
    (cx, 1345), (cx - 165, 1325), (cx - 275, 1400), (cx - 295, 1560), (cx - 280, 1800), (cx - 220, 1910),
    (cx, 1940),
]
s.fill(mi + m_(mi)[1:-1], BLACK, SAME, 0, 3)
# eyes squeezed shut
for sg in (-1, 1):
    x = cx + sg * 255
    s.fill(
        [(x - 120, 985), (x - 60, 900), (x + 60, 900), (x + 120, 985), (x + 50, 1040), (x - 50, 1040)],
        CREAM, SAME, 0, 3,
    )
    arc_line(s, x, 1000, 86, 44, 195, 345, 14)
    for a in (210, 240, 270, 300, 330):
        t = np.radians(a)
        q = np.array([x + 86 * np.cos(t), 1000 + 44 * np.sin(t)])
        s.line([q, q + [np.cos(t) * 26, -24]], 6, n=0)
    s.fill(
        [(x + sg * 70, 1035), (x + sg * 105, 1090), (x + sg * 85, 1125), (x + sg * 55, 1100)],
        LIGHT_BLUE, SAME, 7, 2,
    )
    for d in (-1, 0, 1):
        s.line(
            [(cx + sg * 300, 1235 + d * 20), (cx + sg * 520, 1200 + d * 52), (cx + sg * 800, 1170 + d * 105)],
            5.5,
        )
s.fill([(cx - 95, 1060), (cx + 95, 1060), (cx + 55, 1140), (cx, 1172), (cx - 55, 1140)], PINK, SAME, 11, 2)
s.line([(cx, 1170), (cx, 1275)], 8, n=1)
for sg in (-1, 1):
    for x, y in [(150, 1190), (210, 1220), (140, 1235)]:
        s.ellipse(cx + sg * x, y, 9, 9, 0, BLACK, 0)
# fangs
for sg in (-1, 1):
    s.fill([(cx + sg * 150, 1290), (cx + sg * 245, 1310), (cx + sg * 205, 1470)], CREAM, SAME, 10, 1)
for x in (-75, -25, 25, 75):
    s.fill(
        [(cx + x - 23, 1300), (cx + x + 23, 1300), (cx + x + 18, 1356), (cx + x - 18, 1356)],
        CREAM, SAME, 7, 1,
    )
# tongue unrolled like a carpet
s.fill(
    [
        (cx - 185, 1800), (cx - 60, 1770), (cx + 60, 1770), (cx + 185, 1800), (cx + 215, 2000),
        (cx + 235, 2200), (cx + 190, 2300), (cx, 2325), (cx - 190, 2300), (cx - 235, 2200),
        (cx - 215, 2000),
    ],
    PINK, SAME, 11, 2,
)
s.line([(cx, 1960), (cx + 4, 2120), (cx, 2260)], 6)
for sg in (-1, 1):
    s.fill([(cx + sg * 215, 1985), (cx + sg * 285, 1970), (cx + sg * 255, 1840)], CREAM, SAME, 10, 1)
# knight at the door
M = MT(0.30, cx + 25, 1905, 3240, 2230)
for x in (3340, 3730):
    q = apply(M, [(x, 2235)])[0]
    s.ellipse(q[0], q[1], 36, 7, 0, BROWN, 0)
paste(s, knight(), M)
# --- princess and small dragon queue
MP = MT(0.50, 520, 2255, 640, 2370)
sh(s, 500, 2260, 230, 17)
paste(s, princess(), MP)
MD = MT(0.25, 985, 2285, 1450, 2240)
sh(s, 960, 2292, 200, 14)
paste(s, dragon(), MD)
h = apply(MP, [(690, 1612)])[0]
g = apply(MD, [(1330, 1700)])[0]
s.line([h, h + [60, 140], (h + g) / 2 + [-10, 120], g + [-50, 30], g], 5)
# --- shoes left at the edge
for i, x in enumerate((2700, 2845, 2990, 3135)):
    s.ellipse(x - 8, 2292, 72, 9, 0, BROWN, 0)
    s.fill(
        [
            (x - 20, 2130), (x + 44, 2130), (x + 46, 2230), (x + 48, 2290), (x - 70, 2290), (x - 84, 2262),
            (x - 62, 2236), (x - 22, 2222),
        ],
        BLUE, SAME, 9, 1,
    )
    s.fill([(x - 28, 2112), (x + 52, 2112), (x + 52, 2150), (x - 28, 2150)], CREAM, SAME, 8, 1)
    s.line([(x - 72, 2276), (x + 44, 2276)], 4, n=1)
print_sheet(s, "17c_tiger_rug", seed=19)
