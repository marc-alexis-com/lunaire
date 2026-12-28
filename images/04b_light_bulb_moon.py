import numpy as np

from _night import *

s = Sheet(NAVY)
stars(
    s,
    [(380, 380, 44), (980, 760, 30), (1330, 260, 26), (3480, 330, 36), (3640, 1040, 24)],
    [
        (200, 900), (620, 620), (760, 240), (1130, 460), (1560, 620), (1780, 190), (3230, 170),
        (3690, 640), (480, 1180), (1050, 1240), (3330, 1180), (160, 1450),
    ],
)
ground(s, YELLOW, 1890, 50)
mx, my, mr = 2480, 930, 480
# rays
for a in np.arange(-40, 221, 20):
    if a in (0, 20, 40, 180, 200, 160):
        continue
    t = np.radians(a)
    u = np.array([np.cos(t), np.sin(t)])
    lo, hi = (mr + 70, mr + 150) if (a // 20) % 2 else (mr + 70, mr + 200)
    s.fill(
        [u * lo + [mx, my] + np.array([-u[1], u[0]]) * g for g in (-9, 9)]
        + [u * hi + [mx, my] + np.array([-u[1], u[0]]) * g for g in (9, -9)],
        YELLOW, SAME, 0, 1,
    )
# the bulb: cord, socket, thread, moon
s.fill([(mx - 11, -40), (mx + 11, -40), (mx + 11, 150), (mx - 11, 150)], CREAM, SAME, 7, 0)
s.fill([(mx - 185, 560), (mx - 150, 410), (mx + 150, 410), (mx + 185, 560)], YELLOW, SAME, 11, 0)
for i, y in enumerate((300, 345, 390, 435)):
    s.fill(
        [
            (mx - 128, y + 12), (mx - 140, y - 8), (mx - 118, y - 24), (mx + 122, y - 42),
            (mx + 140, y - 24), (mx + 128, y - 6),
        ],
        ORANGE if i % 2 else YELLOW,
        SAME, 9, 2,
    )
s.fill(
    [(mx - 150, 300), (mx - 150, 190), (mx - 90, 130), (mx + 90, 130), (mx + 150, 190), (mx + 150, 300)],
    RED, SAME, 11, 1,
)
s.line([(mx - 105, 260), (mx - 105, 200), (mx - 75, 170)], 8, c=LIGHT_PINK)
s.ellipse(mx, my, mr, mr, 0, CREAM, 12)
for x, y, a, b in [
    (-210, -300, 62, 42), (250, -270, 44, 32), (-390, 60, 34, 52), (390, 90, 42, 60), (260, 330, 70, 46),
    (-190, 370, 46, 30), (60, -400, 30, 20),
]:
    s.ellipse(mx + x, my + y, a, b, 20, PALE, 7)
sleeping_face(s, mx, my + 10, mr * 0.92, 1.3, mouth="smile")
# it turns
for y, w in ((330, 250), (420, 300)):
    for g in (-1, 1):
        q = [
            (mx + g * (w - 40), y + 34), (mx + g * w, y + 14), (mx + g * (w + 22), y - 24),
            (mx + g * (w - 12), y - 56),
        ]
        s.line(q, 9, c=CREAM)


# ladder
def rail(a, b, w=17, c=RED):
    a, b = np.array(a, float), np.array(b, float)
    v = (b - a) / np.hypot(*(b - a))
    n = np.array([-v[1], v[0]]) * w
    s.fill([a - n, a + n, b + n, b - n], c, SAME, 9, 0)


s.ellipse(1850, 2178, 430, 26, 0, BROWN, 0)
rail((1990, 1270), (2170, 2110), 14, ORANGE)
rail((1900, 1270), (2010, 2110), 14, ORANGE)
rail((1975, 1820), (2110, 1820), 10, ORANGE)
for i in range(7):
    t = (i + 0.75) / 7.4
    y = 1270 + t * 890
    rail((1735 - 170 * t, y), (1935 - 35 * t, y), 13, CREAM)
rail((1735, 1270), (1565, 2170))
rail((1935, 1270), (1900, 2170))
s.fill([(1680, 1232), (2030, 1232), (2030, 1282), (1680, 1282)], RED, SAME, 11, 0)
paste(s, princess(True), place(0.52, 1902, 1238, 0, 560, 2360))
# crate of spare moons
s.ellipse(2790, 2212, 320, 28, 0, BROWN, 0)
crescent(s, 2660, 1820, 115, YELLOW, -65)
s.ellipse(2810, 1800, 112, 112, 0, LIGHT_PINK, 10)
sleeping_face(s, 2810, 1790, 105, 0.6, mouth="o", cheeks=False)
crescent(s, 2965, 1835, 92, CREAM, -115)
for i in range(3):
    s.fill(
        [(2560, 1905 + i * 98), (3030, 1905 + i * 98), (3030, 1997 + i * 98), (2560, 1997 + i * 98)],
        ORANGE, SAME, 10, 0,
    )
    s.line([(2650, 1955 + i * 98), (2790, 1945 + i * 98), (2940, 1958 + i * 98)], 4)
for x in (2560, 2986):
    s.fill([(x, 1890), (x + 44, 1890), (x + 44, 2212), (x, 2212)], BROWN, SAME, 9, 0)
# dragon steadies the ladder
MD = place(0.60, 1545, 1838 + 70, 0, 1625, 1838)
f_ = apply(MD, [(1350, 2262)])[0]
s.ellipse(f_[0], f_[1] - 8, 390, 26, 0, BROWN, 0)
paste(s, dragon(), MD)
# knight waiting with the next one on his lance
MK = place(0.50, 3580, 2200, 0, 3560, 2195)
s.ellipse(3500, 2198, 260, 24, 0, BROWN, 0)
h = apply(MK, [(2850, 925)])[0]
e = np.array([3135, 1080])
rail(h, e, 8, YELLOW)
paste(s, knight(), MK)
star(s, 3130, 1060, 130, YELLOW)
softer()
print_sheet(s, "04b_light_bulb_moon", seed=5)
