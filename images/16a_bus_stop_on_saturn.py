import numpy as np

from _travel import *

s = Sheet(PURPLE)
cx, cy, r = 1790, 1130, 640
stars(
    s,
    [
        (240, 300, 40), (620, 170, 9), (1010, 390, 11), (2700, 210, 44), (3190, 420, 10), (3560, 250, 9),
        (3680, 620, 34), (420, 2050, 10), (980, 2190, 46), (1500, 2010, 9), (2130, 2230, 11),
        (2620, 2040, 9), (3060, 2190, 38), (3520, 1960, 10), (180, 1830, 8), (1330, 190, 8),
        (2350, 150, 9), (3400, 2290, 8), (560, 2290, 8),
    ],
)
RA, RB, IA, IB = 1730, 600, 1110, 318


def ring(a0, a1):
    for u, v, c in [(0, 0.34, ORANGE), (0.34, 0.74, CREAM), (0.74, 1, LIGHT_PINK)]:
        A = lambda q: (RA + (IA - RA) * q, RB + (IB - RB) * q)
        o, i = circ(cx, cy, *A(u), a0, a1), circ(cx, cy, *A(v), a0, a1)
        s.ink(s.mask(np.vstack([o, i[::-1]])), c)
    for u, w in [(0, 12), (0.34, 7), (0.54, 4), (0.74, 7), (1, 12)]:
        s.stroke(circ(cx, cy, RA + (IA - RA) * u, RB + (IB - RB) * u, a0, a1), w)


ring(180, 360)
# the dragon bus: tail half, behind the planet
el = lambda t, up=0: np.array([cx + 1430 * np.cos(np.radians(t)), cy + 462 * np.sin(np.radians(t)) - up])
A = dict(shade=DARK_GREEN, belly=YELLOW, rings=58, scales=58, lw=10, ringw=4.0, side=-1)
sp = [el(t, 105) for t in np.linspace(262, 119, 20)]
rad = [60] * 3 + [95, 115] + [128] * 11
tb = s.tube(sp, rad, GREEN, **A)
cy0 = cy
cy = cy - 65
s.ellipse(cx, cy, r, r, 0, YELLOW, 12)
s.clip = s.mask(circ(cx, cy, r - 4))
for q in [
    [
        (-700, -470), (-200, -400), (300, -420), (700, -500), (700, -400), (250, -320), (-250, -300),
        (-700, -370),
    ],
    [(-700, 330), (-100, 420), (700, 330), (700, 430), (0, 530), (-700, 440)],
]:
    s.tone(np.array(q) + [cx, cy], ORANGE)
    s.line(np.array(q[:4] if q[0][1] < 0 else q[:3]) + [cx, cy], 5)
s.clip = None
s.stroke(circ(cx, cy, r), 12, True)
sleeping_face(s, cx, cy - 150, r * 0.80, 1.3, one_open=True, mouth="flat")
cy = cy0
ring(0, 180)
# front half once more, over the ring
p, d, nn, rr = tb
k = int(np.argmin(np.abs(p[:, 0] - p[:, 0].min())))
s.clip = ((X < cx - r - 10) | (Y > cy)).astype(np.float32)
s.tube(sp, rad, GREEN, **A)
s.clip = None
# windows with passengers
N = len(p)
for j, i in enumerate(np.linspace(N * 0.40, N * 0.90, 7).astype(int)):
    x, y = p[i] + nn[i] * rr[i] * 0.22
    R_ = min(66, rr[i] * 0.55)
    s.ellipse(x, y, R_, R_, 0, [LIGHT_BLUE, YELLOW][0], 10)
    if j in (1, 3, 6):
        s.ellipse(x, y, R_ * 0.80, R_ * 0.80, 0, CREAM, 6)
        sleeping_face(s, x, y, R_ * 0.78, 0.55, mouth="smile")
    elif j == 4:
        s.fill(
            [
                (x - R_ * 0.5, y + R_ * 0.1), (x, y - R_ * 0.5), (x + R_ * 0.5, y + R_ * 0.1),
                (x, y + R_ * 0.4),
            ],
            CREAM, SAME, 6, 3,
        )
        s.ellipse(x, y - R_ * 0.03, R_ * 0.2, R_ * 0.2, 0, BLACK, 0)
hd = p[-1]
HT = scale_and_move(0.62, hd[0] - 150, hd[1] - 290)
for q in [
    [(150, 300), (60, 220), (-40, 240), (-120, 160), (20, 120), (170, 190)],
    [(150, 420), (40, 400), (-50, 470), (-130, 440), (0, 340), (130, 330)],
    [(190, 160), (130, 60), (30, 20), (-20, -60), (120, -40), (240, 70)],
]:
    s.fill(q, YELLOW, HT, 10, 2)
dragon_head(s, HT, 0.95)
# the stop
px = 2560
py = 1500
shadow(s, px, py + 4, 90)
s.fill([(px - 13, 640), (px + 13, 640), (px + 13, py), (px - 13, py)], CREAM, SAME, 10, 0)
s.fill([(px - 62, py + 10), (px - 50, py - 24), (px + 50, py - 24), (px + 62, py + 10)], BLACK, SAME, 8, 1)
s.ellipse(px, 560, 150, 150, 0, RED, 12)
s.ellipse(px, 560, 112, 112, 0, CREAM, 8)
s.fill(
    np.vstack([circ(px - 6, 560, 80, None, 60, 300, 60), circ(px + 46, 560, 71.3, None, 255.4, 104.6, 60)]),
    BLUE, SAME, 7, 0,
)
s.fill([(px - 72, 960), (px + 72, 960), (px + 72, 1170), (px - 72, 1170)], YELLOW, SAME, 9, 0)
for y in (1005, 1050, 1095, 1135):
    s.line([(px - 45, y), (px + 45, y)], 5, n=0)
# the queue
MK = place(0.50, 3080, 1490, 0, 3560, 2195)
shadow(s, 3010, 1482, 190)
paste(s, knight(), MK)


def legs(x, y, h, w, c=RED):
    for sg in (-1, 1):
        s.fill(
            [
                (x + sg * w - 14, y - h), (x + sg * w + 14, y - h), (x + sg * w + 14, y - 20),
                (x + sg * w - 14, y - 20),
            ],
            CREAM, SAME, 8, 0,
        )
        s.fill(
            [
                (x + sg * w + 20, y - 46), (x + sg * w + 20, y), (x + sg * w - 62, y),
                (x + sg * w - 58, y - 24), (x + sg * w - 20, y - 46),
            ],
            c, SAME, 8, 2,
        )


shadow(s, 3262, 1396, 88)
legs(3270, 1396, 130, 42)
moonball(s, 3270, 1184, 118, lw=10, fl=0.62)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.6, SHIFTS[q_][1] * 0.6)
print_sheet(s, "16a_bus_stop_on_saturn", seed=3)
