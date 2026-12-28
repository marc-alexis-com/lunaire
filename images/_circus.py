import numpy as np

from lunaire import *


def pot(s, T):
    s.fill(
        [(-215, -40), (-262, -120), (-330, -150), (-352, -128), (-300, -70), (-250, 40), (-180, 90)],
        CREAM, T, 10, 2,
    )  # spout
    t = np.linspace(-1.5, 1.5, 16)
    s.tube(
        np.stack([122 + 186 * np.cos(t), -6 + 104 * np.sin(t)], 1),
        [17] * 4,
        CREAM,
        None,
        lw=9,
        T=T,
        cap=False,
        chunk=8,
    )
    s.fill(
        [
            (-150, -105), (-205, -30), (-205, 60), (-140, 125), (0, 145), (140, 125), (205, 60),
            (205, -30), (150, -105), (0, -125),
        ],
        CREAM, T, 11, 3,
    )
    s.fill([(-125, -112), (-100, -160), (0, -182), (100, -160), (125, -112), (0, -98)], BLUE, T, 10, 2)
    s.ellipse(0, -198, 24, 24, 0, CREAM, 9, T)
    s.line([(-170, 85), (-60, 112), (60, 112), (170, 85)], 5, T, c=BLUE)
    s.line([(-165, -70), (-50, -92), (60, -92), (165, -70)], 5, T, c=BLUE)
    # the same calm face as before, painted on the porcelain
    for x in (-85, 35):
        s.line([(x - 34, -8), (x - 10, 10), (x + 16, 8), (x + 36, -10)], 5.5, T)
        s.line([(x - 34, -42), (x, -56), (x + 34, -42)], 4.5, T)
    s.line([(-28, -4), (-44, 34), (-26, 42)], 4.5, T)
    s.fill([(-52, 66), (-22, 58), (8, 66), (-20, 80)], RED, T, 0, 1)
    s.ellipse(-112, 40, 24, 15, 0, LIGHT_PINK, 0, T)
    s.ellipse(72, 40, 24, 15, 0, LIGHT_PINK, 0, T)


def fr(x, y, sc, rot=0, px=0, py=0, mir=1):
    a = np.radians(rot)
    A = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.diag([sc * mir, sc])
    return lambda p: (A @ (np.asarray(p, float) - [px, py]).T).T + [x, y]


def ground(s, gy):
    s.fill([(-60, gy), (3900, gy), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)


def shad(s, x, y, a, b=22):
    s.ellipse(x, y, a, b, 0, BROWN, 0)


def moon(s, x, y, r, mouth="smile", rot=0, lw=12):
    s.ellipse(x, y, r, r, 0, CREAM, lw)
    for a, b, c, d in [
        (-0.5, -0.5, 0.17, 0.13), (0.5, -0.63, 0.11, 0.09), (0.70, 0.10, 0.10, 0.13),
        (-0.12, -0.78, 0.08, 0.055), (-0.74, 0.08, 0.07, 0.10), (0.30, 0.72, 0.15, 0.09),
    ]:
        s.ellipse(x + a * r, y + b * r, c * r, d * r, 20, PALE, max(4, lw * 0.5))
    sleeping_face(s, x, y + 0.02 * r, r * 0.95, r / 310, mouth=mouth)


def cup(s, T, c=CREAM, band=BLUE, mir=1, lw=9, saucer=CREAM, h=True):
    """cup on its saucer: foot at (0,0), 92 high, axis = -y"""
    if h:
        t = np.linspace(-1.5, 1.5, 14)
        s.tube(
            np.stack([mir * (54 + 42 * np.cos(t)), -52 + 26 * np.sin(t)], 1),
            [9] * 4,
            c,
            None,
            lw=lw * 0.8,
            T=T,
            cap=False,
            chunk=6,
        )
    s.fill(
        [(-72, -94), (-72, -62), (-56, -30), (-30, -12), (30, -12), (56, -30), (72, -62), (72, -94)],
        c, T, lw, 2,
    )
    s.fill([(-67, -70), (67, -70), (62, -52), (-62, -52)], band, T, 0, 1)
    s.fill(
        [(-88, -20), (-60, -4), (-34, 4), (34, 4), (60, -4), (88, -20), (40, -13), (-40, -13)],
        saucer, T, lw, 2,
    )


def rim(s, T, c=CREAM, tea=BROWN, lw=9):
    s.ellipse(0, -92, 72, 15, 0, c, lw, T)
    s.ellipse(0, -90, 56, 9, 0, tea, 0, T)


def steam(s, x, y, k=1):
    for d in (0, 1):
        s.line(
            np.array(
                [(0 - 26 * d, 0), (-50 * (1 - d) - 30 * d, -70), (10 - 40 * d, -140), (-40 - 30 * d, -215)]
            )
            * k
            + [x, y],
            5.5,
            c=CREAM,
        )


def lance(s, a, b, w0=11, w1=9, lw=9, c=YELLOW):
    a, b = np.array(a, float), np.array(b, float)
    v = (b - a) / np.hypot(*(b - a))
    n = np.array([-v[1], v[0]])
    s.fill([a - n * w0, a + n * w0, b + n * w1, b - n * w1], c, SAME, lw, 0)


def stripes_post(s, x, y0, y1, w, cs=(CREAM, PINK)):
    s.fill([(x - w, y0), (x + w, y0), (x + w, y1), (x - w, y1)], cs[0], SAME, 0, 0)
    m = s.mask(np.array([(x - w, y0), (x + w, y0), (x + w, y1), (x - w, y1)], float))
    o = s.clip
    s.clip = m
    for y in range(int(y0) - 100, int(y1) + 100, 150):
        s.fill([(x - w, y + 50), (x + w, y), (x + w, y + 75), (x - w, y + 125)], cs[1], SAME, 5, 0)
    s.clip = o
    s.stroke(np.array([(x - w, y0), (x + w, y0), (x + w, y1), (x - w, y1)], float), 11, True)


def fins(s, H, k=2):
    for q in [
        [(900, 600), (800, 520), (700, 560), (600, 500), (740, 430), (880, 470)],
        [(930, 720), (820, 700), (740, 790), (620, 780), (750, 650), (890, 600)],
        [(980, 500), (900, 400), (790, 380), (730, 280), (880, 290), (1010, 400)],
        [(1120, 430), (1070, 310), (970, 240), (960, 130), (1090, 200), (1200, 350)],
        [(1260, 430), (1250, 310), (1180, 230), (1210, 120), (1310, 230), (1350, 390)],
    ]:
        q = (np.array(q, float) - [870, 380]) / 0.92 + ([-10, k] if q[0][0] == 900 and k > 2 else [0, 0])
        s.fill(q, YELLOW, H, 10, 2)
        s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 5, H)


SKIN = dict(shade=DARK_GREEN, belly=YELLOW, lw=11, ringw=4.5)
