import numpy as np

from lunaire import *

A_ = dict(shade=DARK_GREEN, belly=YELLOW, rings=60, scales=62, lw=11, ringw=5.0)


def Tm(sc, ox, oy, px, py):
    return np.float32([[-sc, 0, ox + sc * px], [0, sc, oy - sc * py]])


def loc(sc, ox, oy, m=1):
    return lambda p: np.asarray(p, float) * [sc * m, sc] + [ox, oy]


def head(s, T, lw=1.1, tongue=True):
    for q in [
        [(900, 600), (800, 520), (700, 560), (600, 500), (740, 430), (880, 470)],
        [(930, 720), (820, 700), (740, 790), (620, 780), (750, 650), (890, 600)],
        [(980, 500), (900, 400), (790, 380), (730, 280), (880, 290), (1010, 400)],
        [(1120, 430), (1070, 310), (970, 240), (960, 130), (1090, 200), (1200, 350)],
        [(1260, 430), (1250, 310), (1180, 230), (1210, 120), (1310, 230), (1350, 390)],
    ]:
        q = T((np.array(q, float) - [870, 380]) / 0.92)
        s.fill(q, YELLOW, SAME, 11, 2)
        s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 5)
    dragon_head(s, T, lw, tongue=tongue)


def note(s, x, y, z, c, rot=0, double=False):
    r = np.radians(rot)
    T = lambda p: np.asarray(p, float) @ np.array([[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]]) * z + [
        x,
        y,
    ]
    if double:
        s.fill([(28, -210), (210, -250), (210, -190), (28, -150)], c, T, 9, 0)
        for a in (0, 182):
            dy = -40 * (a > 0)
            s.fill([(a + 28, -200 + dy), (a + 46, -200 + dy), (a + 46, dy), (a + 28, dy)], c, T, 8, 0)
            s.ellipse(a, dy + 4, 50, 36, -20, c, 9, T)
    else:
        s.fill(
            [
                (28, -220), (46, -220), (70, -160), (120, -120), (112, -40), (92, -95), (46, -130),
                (46, 0), (28, 0),
            ],
            c, T, 8, 1,
        )
        s.ellipse(0, 4, 50, 36, -20, c, 9, T)


def rot(x, y, z, a):
    r = np.radians(a)
    return lambda p: np.asarray(p, float) @ np.array(
        [[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]]
    ) * z + [x, y]


def small(s, f=0.6):
    for q in SHIFTS:
        SHIFTS[q] = (SHIFTS[q][0] * f, SHIFTS[q][1] * f)
