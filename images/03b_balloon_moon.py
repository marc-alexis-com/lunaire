import cv2
import numpy as np

from _giants import *

s = Sheet(RED)
GY = 1990
# moon balloon
mx, my_, mr = 2700, 700, 440
s.fill(
    [
        (mx - 20, my_ + mr - 20), (mx + 40, my_ + mr - 20), (mx + 62, my_ + mr + 58),
        (mx + 10, my_ + mr + 44), (mx - 42, my_ + mr + 58),
    ],
    CREAM, SAME, 10, 1,
)
s.ellipse(mx, my_, mr, mr, 0, CREAM, 12)
for x, y, a, b in [
    (-210, -270, 74, 52), (120, -340, 50, 34), (300, -180, 40, 54), (-350, 40, 36, 50), (300, 215, 56, 42),
    (120, 345, 56, 30), (-230, 290, 46, 32),
]:
    s.ellipse(mx + x, my_ + y, a, b, 20, PALE, 7)
sleeping_face(s, mx, my_ + 10, mr * 0.92, 1.25, mouth="smile")
for cx, w, h, c in [
    (1560, 420, 250, PURPLE), (3700, 520, 330, PURPLE), (3000, 460, 270, BLUE), (60, 420, 260, BLUE),
]:
    mount(s, cx, GY + 10, w, h, c)
for cx, w, h, c in [(1900, 520, 340, BLUE), (2360, 400, 220, DARK_GREEN), (3340, 560, 380, DARK_GREEN)]:
    mount(s, cx, GY + 14, w, h, c)
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
s.ellipse(780, 2296, 900, 34, 0, BROWN, 0)
P = princess(True)
P.lines = cv2.erode(P.lines, np.ones((3, 3)))
MP = place(1.62, 935, 2290, 0, 600, 2375)
paste(s, P, MP)
# Saturn hangs from her ear
e = apply(MP, [(558, 1178)])[0]
s.line([e, e + [-14, 50]], 5, n=0)
x, y = e + [-14, 84]
s.ellipse(x, y, 34, 34, 0, ORANGE, 9)
s.line([(x - 62, y + 20), (x - 30, y + 24), (x + 30, y - 2), (x + 62, y - 26)], 11, n=1)
s.line([(x - 56, y + 18), (x - 30, y + 21), (x + 30, y - 4), (x + 56, y - 23)], 5, c=CREAM, n=1)
# string
h = apply(MP, [(712, 1583)])[0]
k = (mx + 10, my_ + mr + 46)
s.line(
    [
        h + [-18, 16],
        h + [20, 60],
        h + [150, 250],
        h + [560, 330],
        (2350, 1430), (2640, 1420), (2740, 1290), k,
    ],
    7,
)
s.line([h + [-26, -22], h + [6, -30], h + [20, 6], h + [-12, 22]], 7)
cloud(s, 560, 1270, 200)
# the knight charges the shoe
K = knight()
MK = place(0.16, 1760, 2300, 0, 3400, 2200)
s.ellipse(1760, 2304, 130, 12, 0, BROWN, 0)
a, b = apply(MK, [(2850, 925)])[0], apply(MP, [(735, 2378)])[0]
a2 = a + (a - b) * 0.12
v = (b - a) / np.hypot(*(b - a))
n = np.array([-v[1], v[0]]) * 13
s.fill([a2 - n, a2 + n, b + n * 0.7, b - n * 0.7], YELLOW, SAME, 7, 0)
paste(s, K, MK, kw=5)
soft(0.7)
print_sheet(s, "03b_balloon_moon", seed=5)
