import cv2
import numpy as np

from _weather import *

s = Sheet(LIGHT_BLUE)
GY = 1960
ground(s, GY, YELLOW)
# --- the wind
cx, cy = 430, 800
cloud(
    s,
    [
        (cx - 420, cy + 40, 250), (cx - 300, cy - 260, 290), (cx, cy - 380, 300),
        (cx + 260, cy - 230, 260), (cx - 330, cy + 330, 270), (cx, cy + 390, 250),
        (cx + 210, cy + 250, 260), (cx, cy, 420), (cx + 270, cy + 90, 235),
    ],
    polys=[],
)
curl(s, cx - 270, cy - 330, 120, 1)
curl(s, cx - 130, cy + 440, 95, -1)
curl(s, cx + 60, cy - 480, 80, -1)
r = 430
ex = cx + 60
ey = cy - 60
for x in (-190, 170):  # brows and stern shut eyes
    arc_line(s, ex + x, ey - 40, 88, 56, 12, 168, 10)
    for a in (35, 62, 90, 118, 145):
        t = np.radians(a)
        p = np.array([ex + x + 88 * np.cos(t), ey - 40 + 56 * np.sin(t)])
        s.line([p, p + np.array([np.cos(t) * 24, 26])], 6, n=0)
    s.fill(
        [
            (ex + x - 105, ey - 120), (ex + x - 30, ey - 178), (ex + x + 70, ey - 168),
            (ex + x + 112, ey - 110), (ex + x + 40, ey - 138), (ex + x - 30, ey - 140),
        ],
        PALE, SAME, 9, 2,
    )
s.line([(ex + 30, ey - 20), (ex + 90, ey + 80), (ex + 80, ey + 118), (ex + 10, ey + 112)], 9)
s.ellipse(ex - 110, ey + 210, 165, 125, 0, LIGHT_PINK, 9)
arc_line(s, ex - 110, ey + 210, 118, 84, 190, 265, 6)
mx, my = ex + 190, ey + 235
s.ellipse(mx, my, 74, 68, 0, RED, 10)
s.ellipse(mx + 6, my, 34, 34, 0, BLACK, 0)
# --- its breath
for q, w in [
    (
        [
            (mx + 45, my - 20), (1000, 900), (1400, 700), (2000, 560), (2500, 640), (2660, 540),
            (2560, 430), (2450, 500), (2520, 560),
        ],
        15,
    ),
    ([(mx + 45, my), (1000, 985), (1180, 960), (1330, 900), (1290, 830), (1225, 860)], 13),
    (
        [
            (mx + 45, my + 20), (980, 1080), (1250, 1240), (1500, 1380), (2350, 1540), (2900, 1440),
            (3080, 1560), (2980, 1680), (2880, 1600), (2950, 1550),
        ],
        15,
    ),
]:
    s.line(q, w + 7)
    s.line(q, w, c=CREAM)
# --- princess faces it
P_ = princess(True)


def lift(o):
    dy = 520 * np.clip((440 - X) / 440, 0, 1) ** 1.4
    my_ = Y + dy * smoothstep(1250, 1700, Y + dy)
    n = Sheet(NOTHING)
    cc = np.full((H, W), NOTHING, np.uint8)
    best = np.zeros((H, W), np.float32)
    for c in np.unique(o.color):
        if c == NOTHING:
            continue
        v = blur(cv2.remap((o.color == c).astype(np.float32), X, my_, cv2.INTER_LINEAR), 0.8)
        u_ = (v > best) & (v > 0.4)
        best[u_] = v[u_]
        cc[u_] = c
    n.color = cc
    n.lines = cv2.remap(o.lines, X, my_, cv2.INTER_LINEAR)
    return n


MP, F = rot(1.0, 1640, 2250, 0, 620, 2360, True)
s.ellipse(1650, 2262, 300, 26, 0, BROWN, 0)
paste(s, lift(P_), MP)
nk = F([(572, 1270)])[0]
print("neck", nk)
A = dict(shade=DARK_GREEN, belly=YELLOW, rings=60, scales=60, lw=11, ringw=5)
# --- the scarf: tail end, wrap, long end
s.tube(
    [tuple(nk + [10, 20]), (1850, 1290), (2010, 1400), (2190, 1390), (2330, 1480), (2470, 1450)],
    [70, 72, 66, 52, 34, 12],
    GREEN,
    **A
)
s.tube(
    [
        tuple(nk + [60, -10]),
        (1880, 1080), (2120, 960), (2420, 1010), (2620, 1180), (2850, 1190), (3010, 1040), (3080, 900),
    ],
    [78, 92, 108, 118, 122, 120, 112, 104],
    GREEN,
    **A
)
s.tube(
    [tuple(nk + [110, -30]), tuple(nk + [50, 30]), tuple(nk + [-30, 34]), tuple(nk + [-95, -20])],
    [66, 72, 70, 56],
    GREEN,
    **A
)
for x, y in [(-128, -42), (-128, -2), (-104, -22), (-104, 18), (-104, -60), (-80, -42), (-80, 0)]:
    arc_line(s, nk[0] + x, nk[1] + y, 24, 20, 90, 270, 4)
HT = lambda p: (np.asarray(p, float) - [150, 300]) * 0.72 + [3060, 890]
for q in [
    [(200, 120), (60, 60), (-60, 90), (-190, 40), (-60, 0), (120, 20)],
    [(180, 20), (60, -60), (-40, -60), (-150, -130), (0, -150), (150, -70)],
]:
    s.fill(q, YELLOW, HT, 10, 2)
dragon_head(s, HT, 1.05)
# --- the knight, a kite
K = knight()
MK, G = rot(0.32, 3480, 330, -14, *KC, True)
tt = HT([(560, 730)])[0]
b = G([(3392, 2005)])[0]
s.line([b, tuple(b + [60, 90]), (3760, 820), (3770, 1180), tuple(tt + [150, 130]), tuple(tt)], 5.5)
a0 = G([(3420, 2000)])[0]
paste(s, K, MK, kw=3)
# --- the moon rolls by like tumbleweed
s.ellipse(2960, 2232, 190, 20, 0, BROWN, 0)
o = Sheet(NOTHING)
o.ellipse(1000, 1000, 175, 175, 0, CREAM, 11)
for x, y, a, b_ in [(-90, -95, 30, 22), (85, -110, 20, 15), (120, 30, 16, 24), (50, 130, 26, 14)]:
    o.ellipse(1000 + x, 1000 + y, a, b_, 20, PALE, 6)
sleeping_face(o, 1000, 1004, 165, 0.75, mouth="smile")
paste(s, o, place(1, 2960, 2060, 68, 1000, 1000))
for y, x0, x1 in [(2060, 2400, 2700), (2160, 2520, 2740)]:
    s.line([(x0, y), ((x0 + x1) / 2, y - 8), (x1, y)], 6)
print_sheet(s, "11b_dragon_scarf", seed=5)
