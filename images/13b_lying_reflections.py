import numpy as np

from _mirrors import *

s = Sheet(RED)
WY = 1200
s.fill([(-60, WY), (3900, WY), (3900, 2500), (-60, 2500)], BLUE, SAME, 12, 0)


def water(l):
    for x, y, w in l:
        s.line([(x - w, y), (x - w * 0.4, y - 10), (x + w * 0.3, y + 8), (x + w, y - 3)], 6, c=LIGHT_BLUE)


water(
    [
        (1700, 1290, 150), (3560, 1330, 130), (1500, 1420, 90), (200, 1300, 110), (1860, 1560, 120),
        (3640, 1620, 90),
    ]
)
# the moon sleeps, its reflection does not
moon(s, 1950, 420, 235)
sleeping_face(s, 1950, 425, 220, 0.9, mouth="smile")
moon(s, 1950, 2400 - 420, 235)


def open_eyes(cx, cy, r):
    for sg in (-1, 1):
        x, y = cx + sg * r * 0.36, cy + r * 0.05
        s.ellipse(x, y, r * 0.21, r * 0.21, 0, CREAM, 9)
        s.ellipse(x + r * 0.05, y, r * 0.09, r * 0.09, 0, BLACK, 0)
        arc_line(s, x, y + r * 0.10, r * 0.24, r * 0.22, 20, 160, 6.5)
        s.ellipse(cx + sg * r * 0.55, cy - r * 0.26, r * 0.13, r * 0.085, 0, LIGHT_PINK, 0)
    s.line([(cx, cy + r * 0.04), (cx - r * 0.07, cy - r * 0.16), (cx + r * 0.05, cy - r * 0.20)], 6.5)
    s.ellipse(cx, cy - r * 0.48, r * 0.10, r * 0.12, 0, BLACK, 8)


open_eyes(1950, 1975, 220)
D, Pp, K = dragon(), princess(), knight()
# princess and her reflection
sc = 0.76
MP = place(sc, 560, WY - 4, 0, 560, 2362)
MQ = place(sc, 560, WY + 4, 0, 560, 2362, fy=-1)
paste(s, Pp, MP)
paste(s, Pp, MQ)
h = apply(MP, [(760, 1562)])[0]
g = apply(MQ, [(760, 1562)])[0]
# above: she pours. below: she catches it, cup on its head
T = TT(0.70, h[0] + 105, h[1] - 20, 22, -1)
pot(s, T)
sp = T([(-340, -138)])[0]
cp = np.array([sp[0] - 55, g[1] - 95])
q = cp
w_ = sp[0] + 4
for r_ in (62, 105):
    arc_line(s, w_, WY + 26, r_, r_ * 0.2, 0, 180, 6, c=LIGHT_BLUE)
s.fill(
    [
        (sp[0] - 22, sp[1] - 4),
        (sp[0] + 14, sp[1] - 14),
        (w_ + 26, sp[1] + 130),
        (w_ + 24, q[1]),
        (w_ - 24, q[1]),
        (w_ - 14, sp[1] + 130),
    ],
    ORANGE, SAME, 9, 2,
)
t = np.linspace(1.2, 5.1, 16)
s.tube(
    np.stack([q[0] - 160 + 146 * np.cos(t), q[1] + 88 + 66 * np.sin(t)], 1),
    [15] * 4,
    CREAM,
    None,
    lw=9,
    cap=False,
    chunk=8,
)
s.fill(
    [q + [-190, 0], q + [190, 0], q + [172, 130], q + [80, 215], q + [-80, 215], q + [-172, 130]],
    CREAM, SAME, 11, 2,
)
s.fill([q + [-62, 205], q + [62, 205], q + [74, 240], q + [-74, 240]], BLUE, SAME, 9, 1)
s.line([q + [-165, 110], q + [-60, 160], q + [60, 160], q + [165, 110]], 8, c=BLUE)
s.ellipse(q[0], q[1], 186, 34, 0, ORANGE, 10)
arc_line(s, w_, q[1], 40, 12, 0, 180, 5)
n = Sheet(NOTHING)
draw_hands(n)
n.color[:, :695] = NOTHING
n.lines[:, :695] = 0
paste(s, n, MP)
paste(s, n, MQ)
# horse above, dragon below
MK = place(0.69, 2960, WY - 4, 0, 3200, 2195)
paste(s, K, MK)
MD = place(0.72, 2890, WY + 4, 0, 1400, 2235, fy=-1)
paste(s, D, MD)
print_sheet(s, "13b_lying_reflections")
