import cv2
import numpy as np

from lunaire import *


def rotT(sc, ox, oy, a, px=0, py=0):
    M = place(sc, ox, oy, a, px, py)
    return lambda p: apply(M, p)


def eyecloud(s, cx, cy, sz, look=0):
    un = np.zeros((H, W), np.uint8)
    for x, y, r_ in [
        (-1.25, 0.12, 0.36), (-0.75, -0.22, 0.50), (0, -0.42, 0.66), (0.78, -0.18, 0.50),
        (1.28, 0.14, 0.34), (0, 0.12, 0.55), (-0.6, 0.18, 0.36), (0.65, 0.18, 0.36),
    ]:
        cv2.circle(
            un, (int((cx + x * sz) * 16), int((cy + y * sz) * 16)), int(r_ * sz * 16), 255, -1, cv2.LINE_AA, 4
        )
    for x0, x1, y_ in [(-0.9, -2.3, 0.40), (0.9, 2.5, 0.36)]:
        t = np.linspace(0, 1, 40)
        q = np.stack([cx + sz * (x0 + (x1 - x0) * t), cy + sz * (y_ + 0.05 * np.sin(t * 4))], 1)
        wv = (sz * 0.13 * (1 - t) ** 0.8)[:, None] * [[0, 1]]
        cv2.fillPoly(
            un, [np.round(np.vstack([q - wv, (q + wv)[::-1]]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4
        )
    s.ink(un.astype(np.float32) / 255, CREAM)
    s.lines = np.maximum(
        s.lines,
        blur(
            (
                cv2.morphologyEx(
                    (un > 127).astype(np.uint8),
                    cv2.MORPH_GRADIENT,
                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (12, 12)),
                )
                > 0
            ).astype(np.float32),
            1.4,
        ),
    )
    for x, y, r_, fl in [(-1.22, 0.10, 0.22, 1), (1.25, 0.12, 0.21, -1)]:
        tt = np.linspace(0, 1, 44)
        an = 1.2 + tt * 8.2
        s.stroke(
            np.stack(
                [
                    cx + x * sz + fl * r_ * sz * (1 - 0.85 * tt) * np.cos(an),
                    cy + y * sz + r_ * sz * (1 - 0.85 * tt) * np.sin(an),
                ],
                1,
            ),
            7,
        )
    e = np.array(
        [
            (-0.62, -0.10), (-0.36, -0.38), (0, -0.50), (0.36, -0.38), (0.62, -0.10), (0.34, 0.10),
            (0, 0.17), (-0.34, 0.10),
        ]
    ) * sz + [cx, cy]
    s.fill(e, CREAM, SAME, 11, 3)
    s.ellipse(cx + look * sz, cy - 0.16 * sz, 0.27 * sz, 0.27 * sz, 0, BLUE, 9)
    s.ellipse(cx + look * sz, cy - 0.16 * sz, 0.13 * sz, 0.13 * sz, 0, BLACK, 0)
    s.ellipse(cx + look * sz - 0.08 * sz, cy - 0.25 * sz, 0.05 * sz, 0.05 * sz, 0, CREAM, 0)
    s.line(
        np.array([(-0.66, -0.22), (-0.34, -0.52), (0, -0.63), (0.34, -0.52), (0.66, -0.22)]) * sz + [cx, cy],
        8,
    )


def key(s, x, y, sc, a, c=RED, cd=ORANGE, sky=YELLOW, lw=12, L=420):
    """toy key: the shaft starts at (x,y) and leaves along angle a; the bow is a butterfly"""
    T = rotT(sc, x, y, a)
    q = lambda p, c, n=3, w=lw: s.fill(p, c, T, w, n)
    q([(-30, -42), (L, -42), (L, 42), (-30, 42)], c, 0)
    s.tone([(-30, 12), (L, 12), (L, 38), (-30, 38)], cd, T, 0)
    for sg in (-1, 1):
        q(
            [
                (L - 10, sg * 10), (L + 20, sg * 150), (L - 120, sg * 300), (L - 130, sg * 470),
                (L + 20, sg * 590), (L + 190, sg * 560), (L + 260, sg * 400), (L + 210, sg * 200),
                (L + 130, sg * 10),
            ],
            c,
        )
        q(
            [
                (L + 45, sg * 250), (L - 30, sg * 350), (L - 20, sg * 450), (L + 60, sg * 490),
                (L + 145, sg * 440), (L + 150, sg * 330),
            ],
            sky,
        )
        s.line([(L + 215, sg * 280), (L + 225, sg * 400), (L + 165, sg * 520)], 6, T, c=cd)
    q([(L - 40, -95), (L + 130, -95), (L + 130, 95), (L - 40, 95)], cd, 2)


def moon(s, mx, my, mr, **k):
    s.ellipse(mx, my, mr, mr, 0, CREAM, 12)
    for x, y, a, b in [
        (-0.50, -0.50, 0.17, 0.13), (0.50, -0.63, 0.11, 0.09), (0.76, 0.13, 0.09, 0.13),
        (-0.13, -0.80, 0.08, 0.055), (-0.78, 0.10, 0.07, 0.10), (0.30, 0.74, 0.15, 0.085),
    ]:
        s.ellipse(mx + x * mr, my + y * mr, a * mr, b * mr, 20, PALE, 6)
    sleeping_face(s, mx, my, mr * 0.95, mr / 300, **k)


def soft(q=0.7):
    for k in SHIFTS:
        SHIFTS[k] = (SHIFTS[k][0] * q, SHIFTS[k][1] * q)


def mirror(sc, x, y, px, py):
    return np.float32([[-sc, 0, x + sc * px], [0, sc, y - sc * py]])
