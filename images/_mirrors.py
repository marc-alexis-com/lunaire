import numpy as np

from lunaire import *


def mir(M, px):
    """mirror the figure round its own column x=px, then apply M"""
    M = np.asarray(M, float)
    return np.c_[-M[:, 0], M[:, 1], M[:, 2] + M[:, 0] * 2 * px]


def ground(s, GY, b=70):
    hx = np.linspace(-200, 4040, 60)
    s.fill(
        np.vstack([np.stack([hx, GY + b * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
        YELLOW, SAME, 11, 0,
    )


def moon(s, mx, my, mr, lw=12, face=True, rot=0, **kw):
    s.ellipse(mx, my, mr, mr, 0, CREAM, lw)
    for x, y, a, b in [
        (-0.50, -0.55, 0.15, 0.11), (0.42, -0.66, 0.11, 0.08), (0.74, 0.02, 0.09, 0.13),
        (-0.12, -0.80, 0.08, 0.05), (-0.76, 0.0, 0.07, 0.10), (0.40, 0.72, 0.15, 0.09),
        (-0.42, 0.70, 0.09, 0.06),
    ]:
        s.ellipse(mx + x * mr, my + y * mr, a * mr, b * mr, 20, PALE, lw * 0.55)


def pot(s, T, face=False):
    s.fill(
        [(-215, -40), (-262, -120), (-330, -150), (-352, -128), (-300, -70), (-250, 40), (-180, 90)],
        CREAM, T, 10, 2,
    )
    t = np.linspace(-1.5, 1.5, 16)
    s.tube(
        np.stack([122 + 186 * np.cos(t), -6 + 104 * np.sin(t)], 1),
        [17] * 4 if not hasattr(T, "r") else [17 * T.r] * 4,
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
    (
        s.ellipse(
            0,
            -198,
            24 * (T.r if hasattr(T, "r") else 1),
            24 * (T.r if hasattr(T, "r") else 1),
            0, CREAM, 9, SAME,
        )
        if False
        else None
    )
    s.line([(-170, 85), (-60, 112), (60, 112), (170, 85)], 5, T, c=BLUE)
    s.line([(-165, -70), (-50, -92), (60, -92), (165, -70)], 5, T, c=BLUE)


class TT:
    def __init__(t, sc, ox, oy, rot=0, fx=1):
        t.M = place(sc, ox, oy, rot)
        t.M[:, 0] *= fx
        t.r = sc

    def __call__(t, p):
        return apply(t.M, p)
