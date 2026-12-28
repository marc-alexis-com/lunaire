import cv2
import numpy as np

from lunaire import *

KC = (3200, 1430)


def edge(s, un, lw=12):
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


def cloud(s, cs, col=CREAM, polys=(), lw=12):
    un = np.zeros((H, W), np.uint8)
    for x, y, r in cs:
        cv2.circle(un, (int(x * 16), int(y * 16)), int(r * 16), 255, -1, cv2.LINE_AA, 4)
    for q in polys:
        cv2.fillPoly(un, [np.round(np.array(q, float) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    s.ink(un.astype(np.float32) / 255, col)
    edge(s, un, lw)
    return un.astype(np.float32) / 255


def curl(s, x, y, r, fl=1, w=7, a0=1.2, c=None):
    t = np.linspace(0, 1, 44)
    an = a0 + t * 8.2
    q = np.stack([x + fl * r * (1 - 0.85 * t) * np.cos(an), y + r * (1 - 0.85 * t) * np.sin(an)], 1)
    if c is None:
        s.stroke(q, w)
    else:
        s.line(q, w, c=c, n=0)


def rot(sc, ox, oy, deg, px=0, py=0, mir=False):
    M = place(-sc if mir else sc, ox, oy, deg, px, py, -1 if mir else 1)
    return M, (lambda p: apply(M, p))


def ground(s, GY, c):
    s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], c, SAME, 11, 0)


def drop(s, x, y, r, c=LIGHT_BLUE):
    s.fill(
        [
            (x, y - r * 1.9), (x + r, y), (x + r * 0.7, y + r), (x, y + r * 1.2), (x - r * 0.7, y + r),
            (x - r, y),
        ],
        c, SAME, 8, 2,
    )


def grain(k):
    for q in SHIFTS:
        SHIFTS[q] = (SHIFTS[q][0] * k, SHIFTS[q][1] * k)
