import numpy as np

from lunaire import *


def circ(cx, cy, a, b=None, t0=0, t1=360, n=300):
    t = np.radians(np.linspace(t0, t1, n))
    return np.stack([cx + a * np.cos(t), cy + (a if b is None else b) * np.sin(t)], 1)


def mir(sc, ox, oy, px, py):
    return np.array([[-sc, 0, ox + sc * px], [0, sc, oy - sc * py]], float)


def shadow(s, x, y, rx, r=0.10):
    s.ellipse(x, y, rx, rx * r, 0, BROWN, 0)


def stars(s, pts, c=CREAM):
    for x, y, r in pts:
        if r < 14:
            s.ellipse(x, y, r, r, 0, c, 0)
        else:
            q = []
            for i in range(8):
                a = i * np.pi / 4 - np.pi / 2
                k = r if i % 2 == 0 else r * 0.30
                q.append((x + k * np.cos(a), y + k * np.sin(a)))
            s.fill(q, c, SAME, 0, 0)


def moonball(s, x, y, r, c=CREAM, lw=11, fl=1.0, **k):
    s.ellipse(x, y, r, r, 0, c, lw)
    for u, v, a, b in [
        (-0.50, -0.52, 0.15, 0.11), (0.45, -0.62, 0.11, 0.08), (0.74, 0.10, 0.09, 0.13),
        (-0.10, -0.80, 0.08, 0.055), (-0.76, 0.08, 0.07, 0.10), (0.30, 0.78, 0.15, 0.08),
    ]:
        s.ellipse(x + u * r, y + v * r, a * r, b * r, 20, PALE, max(4, lw * 0.55))
    sleeping_face(s, x, y + 0.02 * r, r * 0.92, fl, **k)


def pot(s, T, lw=1.0):
    s.fill(
        [(-215, -40), (-262, -120), (-330, -150), (-352, -128), (-300, -70), (-250, 40), (-180, 90)],
        CREAM,
        T,
        10 * lw,
        2,
    )
    t = np.linspace(-1.5, 1.5, 16)
    s.tube(
        np.stack([122 + 186 * np.cos(t), -6 + 104 * np.sin(t)], 1) @ np.eye(2),
        [17 * lw] * 4,
        CREAM,
        None,
        lw=9 * lw,
        T=T,
        cap=False,
        chunk=8,
    )
    s.fill(
        [
            (-150, -105), (-205, -30), (-205, 60), (-140, 125), (0, 145), (140, 125), (205, 60),
            (205, -30), (150, -105), (0, -125),
        ],
        CREAM,
        T,
        11 * lw,
        3,
    )
    s.fill([(-125, -112), (-100, -160), (0, -182), (100, -160), (125, -112), (0, -98)], BLUE, T, 10 * lw, 2)
    s.fill(circ(0, -198, 24), CREAM, T, 9 * lw, 0)
    s.line([(-170, 85), (-60, 112), (60, 112), (170, 85)], 5, T, c=BLUE)
    for x in (-85, 35):
        s.line([(x - 34, -8), (x - 10, 10), (x + 16, 8), (x + 36, -10)], 5.5 * lw, T)
        s.line([(x - 34, -42), (x, -56), (x + 34, -42)], 4.5 * lw, T)
    s.line([(-28, -4), (-44, 34), (-26, 42)], 4.5 * lw, T)
    s.fill([(-52, 66), (-22, 58), (8, 66), (-20, 80)], RED, T, 0, 1)
    s.fill(circ(-112, 40, 24, 15), LIGHT_PINK, T, 0, 0)
    s.fill(circ(72, 40, 24, 15), LIGHT_PINK, T, 0, 0)


def suitcase(s, x, y, w, h, c=ORANGE, lw=9):
    """x centre, y bottom"""
    s.stroke(
        smooth(
            [
                (x - w * 0.16, y - h), (x - w * 0.16, y - h * 1.22), (x + w * 0.16, y - h * 1.22),
                (x + w * 0.16, y - h),
            ],
            False,
            2,
        ),
        lw * 2.6,
    )
    s.fill([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], c, SAME, lw, 1)
    for u in (-0.27, 0.27):
        s.fill(
            [
                (x + u * w - w * 0.05, y - h + 2), (x + u * w + w * 0.05, y - h + 2),
                (x + u * w + w * 0.05, y - 2), (x + u * w - w * 0.05, y - 2),
            ],
            BROWN,
            SAME,
            lw * 0.6,
            0,
        )
        s.fill(
            [
                (x + u * w - w * 0.075, y - h * 0.62), (x + u * w + w * 0.075, y - h * 0.62),
                (x + u * w + w * 0.075, y - h * 0.42), (x + u * w - w * 0.075, y - h * 0.42),
            ],
            YELLOW,
            SAME,
            lw * 0.6,
            0,
        )
