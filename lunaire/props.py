"""Things that keep coming back: calm faces, craters, flowers."""

import numpy as np

from .palette import *
from .sheet import SAME


def arc_line(s, cx, cy, rx, ry, a0, a1, wd, c=None, rot=0):
    """A stroke along an ellipse, from angle a0 to a1."""
    t = np.radians(np.linspace(a0, a1, 30))
    r = np.radians(rot)
    x, y = rx * np.cos(t), ry * np.sin(t)
    s.line(
        np.stack([cx + x * np.cos(r) - y * np.sin(r), cy + x * np.sin(r) + y * np.cos(r)], 1), wd, c=c, n=0
    )


def sleeping_face(s, cx, cy, r, lw=1.0, one_open=False, mouth="o", cheeks=True):
    """The calm face that everything wears: closed eyes, small nose, cheeks."""
    for sg in (-1, 1):
        x, y = cx + sg * r * 0.36, cy - r * 0.05
        if one_open and sg == -1:
            s.fill(
                [
                    (x - r * 0.19, y), (x - r * 0.10, y - r * 0.10), (x, y - r * 0.13),
                    (x + r * 0.11, y - r * 0.09), (x + r * 0.19, y + r * 0.01),
                    (x + r * 0.09, y + r * 0.07), (x - r * 0.09, y + r * 0.07),
                ],
                CREAM,
                SAME,
                11 * lw,
                2,
            )
            s.ellipse(x - r * 0.03, y - r * 0.02, r * 0.075, r * 0.075, 0, BLACK, 0)
            s.line(
                [(x - r * 0.21, y - r * 0.10), (x - r * 0.02, y - r * 0.20), (x + r * 0.20, y - r * 0.09)],
                7 * lw,
            )
        else:
            arc_line(s, x, y - r * 0.04, r * 0.19, r * 0.12, 12, 168, 8 * lw)
            for a in (35, 62, 90, 118, 145):
                t = np.radians(a)
                p = np.array([x + r * 0.19 * np.cos(t), y - r * 0.04 + r * 0.12 * np.sin(t)])
                s.line([p, p + np.array([np.cos(t) * 0.055 * r, 0.06 * r])], 4.5 * lw, n=0)
        arc_line(s, x, y - r * 0.20, r * 0.20, r * 0.08, 200, 340, 6.5 * lw)
        if cheeks:
            s.ellipse(cx + sg * r * 0.52, cy + r * 0.24, r * 0.13, r * 0.085, 0, LIGHT_PINK, 0)
    s.line(
        [
            (cx + r * 0.02, cy - r * 0.08), (cx - r * 0.06, cy + r * 0.14), (cx - r * 0.02, cy + r * 0.21),
            (cx + r * 0.06, cy + r * 0.19),
        ],
        6.5 * lw,
    )
    if mouth == "o":
        s.ellipse(cx + r * 0.02, cy + r * 0.45, r * 0.11, r * 0.085, 0, BLACK, 9 * lw)
    elif mouth:
        arc_line(s, cx, cy + r * 0.36, r * 0.17, r * 0.07, 20, 160, 7 * lw)


def crater(s, x, y, rx, c=ORANGE, lw=9):
    """A hole in the ground of the moon."""
    s.ellipse(x, y, rx, rx * 0.30, 0, c, lw)
    s.fill(
        [
            (x - rx * 0.80, y + rx * 0.05), (x - rx * 0.35, y + rx * 0.20), (x + rx * 0.35, y + rx * 0.20),
            (x + rx * 0.80, y + rx * 0.05), (x + rx * 0.3, y + rx * 0.10), (x - rx * 0.3, y + rx * 0.10),
        ],
        CREAM, SAME, 0, 2,
    )


def blossom(s, cx, cy, r, rot, c, cc=YELLOW, lw=6):
    """A five-petal flower."""
    q = []
    for i in range(5):
        a = rot + i * 2 * np.pi / 5
        s.ellipse(
            cx + r * 0.58 * np.cos(a), cy + r * 0.58 * np.sin(a), r * 0.46, r * 0.42, np.degrees(a), c, lw
        )
    s.ellipse(cx, cy, r * 0.30, r * 0.30, 0, cc, 0)
    for i in range(7):
        a = rot + i * 2 * np.pi / 7 + 0.2
        s.stroke(
            np.array(
                [
                    [cx + r * 0.14 * np.cos(a), cy + r * 0.14 * np.sin(a)],
                    [cx + r * 0.46 * np.cos(a), cy + r * 0.46 * np.sin(a)],
                ]
            ),
            max(2, lw * 0.5),
        )
