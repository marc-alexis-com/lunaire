import cv2
import numpy as np

from lunaire import *


def outline(s, un, c, lw=12):
    s.ink(un.astype(np.float32) / 255, c)
    s.lines = np.maximum(
        s.lines,
        blur(
            (
                cv2.morphologyEx(
                    (un > 127).astype(np.uint8),
                    cv2.MORPH_GRADIENT,
                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (lw, lw)),
                )
                > 0
            ).astype(np.float32),
            1.4,
        ),
    )


def cloud(s, cx, cy, sz, fl=1):
    un = np.zeros((H, W), np.uint8)
    for x, y, r in [
        (-1.0, 0.08, 0.30), (-0.5, -0.14, 0.42), (0.15, -0.24, 0.50), (0.75, -0.02, 0.36), (0, 0.10, 0.36),
        (0.4, 0.12, 0.32), (-0.6, 0.12, 0.30),
    ]:
        cv2.circle(
            un,
            (int((cx + fl * x * sz) * 16), int((cy + y * sz) * 16)),
            int(r * sz * 16),
            255, -1, cv2.LINE_AA, 4,
        )
    for x0, x1, y_ in [(-0.7, -2.2, 0.30), (0.6, 2.3, 0.32)]:
        t = np.linspace(0, 1, 40)
        q = np.stack([cx + fl * sz * (x0 + (x1 - x0) * t), cy + sz * (y_ + 0.04 * np.sin(t * 4))], 1)
        wv = (sz * 0.12 * (1 - t) ** 0.8)[:, None] * [[0, 1]]
        cv2.fillPoly(
            un, [np.round(np.vstack([q - wv, (q + wv)[::-1]]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4
        )
    outline(s, un, CREAM)
    for x, y, r, d in [(-0.95, 0.08, 0.19, 1), (0.12, -0.22, 0.26, 1), (0.76, 0.0, 0.2, -1)]:
        tt = np.linspace(0, 1, 44)
        an = 1.2 + tt * 8.2
        s.stroke(
            np.stack(
                [
                    cx + fl * (x * sz + d * r * sz * (1 - 0.85 * tt) * np.cos(an)),
                    cy + y * sz + r * sz * (1 - 0.85 * tt) * np.sin(an),
                ],
                1,
            ),
            7,
        )


def mount(s, cx, by, w, h, c, lw=10, k=0):
    """one cone with a dripping snow cap"""
    f = lambda p: [(cx + x * w, by - y * h) for x, y in p]
    s.fill(
        f([(-0.5, -0.03), (-0.24, 0.45), (-0.08, 0.90), (0, 1), (0.09, 0.92), (0.26, 0.46), (0.5, -0.03)]),
        c, SAME, lw, 2,
    )
    s.fill(
        f(
            [
                (-0.17, 0.64), (-0.08, 0.90), (0, 1), (0.09, 0.92), (0.185, 0.64), (0.12, 0.70),
                (0.08, 0.56), (0.03, 0.68), (-0.03, 0.54), (-0.09, 0.69),
            ]
        ),
        CREAM,
        SAME,
        lw * 0.8,
        1,
    )
    s.line(f([(0.16, 0.42), (0.24, 0.25), (0.30, 0.10)]), lw * 0.45)
    s.line(f([(-0.1, 0.40), (-0.15, 0.24), (-0.22, 0.12)]), lw * 0.45)


def soft(k):
    for q in SHIFTS:
        SHIFTS[q] = (SHIFTS[q][0] * k, SHIFTS[q][1] * k)
