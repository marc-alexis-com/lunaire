import cv2
import numpy as np

from lunaire import *


def edge(s, un, c, lw=11):
    s.ink(un.astype(np.float32) / 255, c)
    s.lines = np.maximum(
        s.lines,
        blur(
            (
                cv2.morphologyEx(
                    (un > 127).astype(np.uint8),
                    cv2.MORPH_GRADIENT,
                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (lw + 1, lw + 1)),
                )
                > 0
            ).astype(np.float32),
            1.4,
        ),
    )


def pom(s, x, y, r, c=LIGHT_PINK, seed=0, n=None):
    n = n or max(7, int(r / 9))
    un = np.zeros((H, W), np.uint8)
    cv2.circle(un, (int(x * 16), int(y * 16)), int(r * 0.86 * 16), 255, -1, cv2.LINE_AA, 4)
    rr = r * 0.86 * np.pi / n * 1.12
    for i in range(n):
        a = seed + i * 2 * np.pi / n
        cv2.circle(
            un,
            (int((x + r * 0.80 * np.cos(a)) * 16), int((y + r * 0.80 * np.sin(a)) * 16)),
            int(rr * 16),
            255, -1, cv2.LINE_AA, 4,
        )
    edge(s, un, c, 10)
    for i in range(5):
        a = seed + i * 2 * np.pi / 5 + 0.4
        q = r * 0.50
        arc_line(
            s,
            x + q * np.cos(a),
            y + q * np.sin(a),
            r * 0.17,
            r * 0.17,
            np.degrees(a) - 80,
            np.degrees(a) + 80,
            max(3.2, min(5, r * 0.04)),
        )


def moon(s, x, y, r, sp=True, **k):
    s.ellipse(x, y, r, r, 0, CREAM, 12)
    if sp:
        for u, v, a, b in [
            (-0.5, -0.5, 0.17, 0.13), (0.5, -0.63, 0.11, 0.09), (0.72, 0.13, 0.09, 0.13),
            (-0.13, -0.78, 0.08, 0.06), (-0.76, 0.12, 0.07, 0.1), (0.3, 0.76, 0.15, 0.09),
        ]:
            s.ellipse(x + u * r, y + v * r, a * r, b * r, 20, PALE, 6)
    sleeping_face(s, x, y + r * 0.02, r * 0.95, max(0.5, min(1.1, r / 300)), **k)


def MT(sc, ox, oy, px, py, flip=False):
    a = -sc if flip else sc
    return np.array([[a, 0, ox - a * px], [0, sc, oy - sc * py]], float)


def sh(s, x, y, rx, ry=None):
    s.ellipse(x, y, rx, ry or max(10, rx * 0.09), 0, BROWN, 0)


def ground(s, y, c):
    s.fill([(-60, y), (3900, y), (3900, 2500), (-60, 2500)], c, SAME, 11, 0)


def tw(sc, ox, oy, rot=0, fx=1):
    r = np.radians(rot)
    R_ = np.array([[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]])
    return lambda p: (np.asarray(p, float) * [sc * fx, sc]) @ R_ + [ox, oy]
