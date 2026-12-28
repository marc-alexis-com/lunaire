import numpy as np

from _games import *

s = Sheet(LIGHT_PINK)
GY = 1880
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], ORANGE, SAME, 11, 0)
A = dict(shade=DARK_GREEN, belly=YELLOW, rings=62, scales=66, lw=11, ringw=5.0)
s.ellipse(1500, 2150, 1300, 30, 0, BROWN, 0)
s.ellipse(3330, 2185, 330, 22, 0, BROWN, 0)


# posts
def post(x, y0, y1, w=30):
    s.fill([(x - w, y0), (x + w, y0), (x + w, y1), (x - w, y1)], RED, SAME, 11, 0)
    s.fill(
        [(x - w - 26, y1 - 34), (x + w + 26, y1 - 34), (x + w + 26, y1 + 14), (x - w - 26, y1 + 14)],
        YELLOW, SAME, 10, 1,
    )


post(1500, 980, 2140)
post(2230, 1380, 2140)
# tail on the ground, body climbs, then the long slide
sp = [
    (250, 1640), (180, 1760), (110, 1960), (300, 2110), (620, 2080), (800, 1800), (800, 1400), (800, 1050),
    (850, 800), (1060, 730), (1350, 830), (1750, 1060), (2200, 1290), (2620, 1430), (2980, 1480),
]
tb = s.tube(sp, [12, 30, 55, 85, 115, 135, 145, 150, 152, 155, 155, 150, 145, 140, 135], GREEN, side=1, **A)
p_, d_, nn_, rr_ = tb


def top(x):
    m = p_[:, 0] > 1000
    e = np.where((nn_[:, 1] < 0)[:, None], p_ + nn_ * rr_[:, None], p_ - nn_ * rr_[:, None])[m]
    return float(np.interp(x, e[:, 0], e[:, 1]))


# ladder along the climbing side
for x in (360, 600):
    s.fill([(x - 17, 610), (x + 17, 610), (x + 17 + 0, 2150), (x - 17, 2150)], RED, SAME, 10, 0)
for y in range(700, 2120, 140):
    s.fill([(350, y - 13), (610, y - 13), (610, y + 13), (350, y + 13)], YELLOW, SAME, 9, 0)
# head and mane
H_ = scale_and_move(0.86, 2830, 1330)
for q in [[(900, 600), (800, 520), (700, 560), (600, 500), (740, 430), (880, 470)]]:
    pass
MN = lambda q: np.asarray(q, float) * 0.8 + [1980, 970]
for q in [
    [(1120, 430), (1070, 310), (970, 240), (960, 130), (1090, 200), (1200, 350)],
    [(1230, 430), (1220, 310), (1150, 230), (1180, 120), (1280, 230), (1320, 390)],
    [(1050, 560), (940, 480), (840, 490), (770, 400), (910, 390), (1070, 470)],
]:
    q = np.array(q, float)
    s.fill(q, YELLOW, MN, 11, 2)
    s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 5, MN)
dragon_head(s, H_, 1.15, tongue=False)
tg = [tuple(H_([(500, 610)])[0]), (3330, 1960), (3420, 2070), (3560, 2110), (3720, 2110), (3900, 2110)]
s.tube(tg, [34, 44, 52, 56, 56, 56], LIGHT_PINK, None, lw=11, cap=True, chunk=10)
s.line(smooth(np.array(tg, float), False, 3)[4:-3], 6, n=0)
f = lambda p, c, w=5.0, n=3: s.fill(p, c, H_, w * 2.4 if w else 0, n)
f([(478, 705), (520, 680), (490, 610), (535, 650), (545, 715), (515, 752)], CREAM, 3.6, 2)
f([(612, 690), (648, 680), (630, 600), (664, 640), (668, 705), (630, 730)], CREAM, 3.6, 2)


def ride(fig, sc, x, px, py, span, mir, dy=0):
    y1, y2 = top(x - span), top(x + span)
    a = np.degrees(np.arctan2(y2 - y1, 2 * span))
    M = (Tm if mir else place)(sc, x, (y1 + y2) / 2 + dy, a, px, py)
    paste(s, fig, M, kw=0 if sc > 0.6 else 3)
    return M


ride(knight(), 0.56, 2000, 3400, 2205, 120, True)
P_ = princess(True)
paste(s, P_, place(0.40, 1090, top(1090) + 8, 0, 560, 2385), kw=3)


# planets queue on the ladder
def planet(x, y, r, c, cr, ring=None):
    if ring is not None:
        s.ellipse(x, y, r * 1.55, r * 0.36, -14, ring, 9)
    moon(s, x, y, r, c=c, cr=cr, lw=9)
    if ring is not None:
        t = np.linspace(0.05, np.pi - 0.05, 40)
        a = np.radians(-14)
        pr = lambda A_, B_: np.stack(
            [
                x + A_ * np.cos(t) * np.cos(a) - B_ * np.sin(t) * np.sin(a),
                y + A_ * np.cos(t) * np.sin(a) + B_ * np.sin(t) * np.cos(a),
            ],
            1,
        )
        s.fill(
            np.vstack([pr(r * 1.55, r * 0.36 + r * 0.12), pr(r * 1.12, r * 0.20 + r * 0.1)[::-1]]),
            ring, SAME, 8, 0,
        )


planet(480, 770, 120, CREAM, PALE)
planet(480, 1160, 120, BLUE, GREEN)
planet(480, 1550, 112, YELLOW, ORANGE, RED)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.8, SHIFTS[q_][1] * 0.8)
print_sheet(s, "12c_dragon_slide", seed=5)
