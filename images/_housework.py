import cv2
import numpy as np

from lunaire import *


def cutfig(s, poly, n=0):
    """keep only what lies inside poly"""
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.int32(smooth(np.array(poly, float), True, n) if n else poly)], 1)
    s.color[m == 0] = NOTHING
    s.lines[m == 0] = 0
    return s


def horsehead():
    s = knight()
    cutfig(
        s,
        [
            (2715, 1090), (2775, 1052), (2880, 1045), (2925, 1070), (2950, 1130), (2966, 1200),
            (2952, 1262), (2925, 1290), (2935, 1400), (2926, 1440), (2890, 1468), (2815, 1450),
            (2790, 1380), (2730, 1230),
        ],
    )
    s.color[np.isin(s.color, [RED, BLUE, YELLOW])] = PALE
    return s


def knight_figure():
    s = knight()
    cutfig(
        s,
        [
            (2815, 600), (3020, 585), (3130, 650), (3160, 715), (3320, 740), (3440, 870), (3450, 960),
            (3425, 1010), (3405, 1165), (3215, 1170), (3205, 1060), (3120, 1020), (3085, 880), (3020, 822),
            (2850, 860),
        ],
    )
    s.color[np.isin(s.color, [PALE, RED])] = BLUE
    return s


def moon(s, x, y, r, face=True, mouth="smile", c=CREAM, seed=0):
    s.ellipse(x, y, r, r, 0, c, 11)
    for a, b, u, v in [
        (-0.52, -0.50, 0.17, 0.13), (0.48, -0.62, 0.11, 0.09), (0.72, 0.12, 0.09, 0.13),
        (-0.72, 0.10, 0.07, 0.10), (0.30, 0.74, 0.15, 0.09), (-0.36, 0.72, 0.08, 0.06),
    ]:
        s.ellipse(x + a * r, y + b * r, u * r, v * r, 20, PALE, 6)
    if face:
        sleeping_face(s, x, y, r * 0.95, max(0.55, min(1.1, r / 300)), mouth=mouth)


def star(s, x, y, r, c=YELLOW, lw=8, rot=0, k=0.5):
    a = np.radians(rot - 90) + np.arange(10) * np.pi / 5
    q = np.where(np.arange(10) % 2, r * k, r)
    s.fill(np.stack([x + q * np.cos(a), y + q * np.sin(a)], 1), c, SAME, lw, 1)


def puff(s, x, y, sz, c=CREAM, lw=10, curl=True):
    un = np.zeros((H, W), np.uint8)
    for a, b, r in [
        (-0.85, 0.12, 0.38), (-0.35, -0.25, 0.5), (0.35, -0.18, 0.46), (0.9, 0.14, 0.34), (0, 0.2, 0.45),
    ]:
        cv2.circle(
            un, (int((x + a * sz) * 16), int((y + b * sz) * 16)), int(r * sz * 16), 255, -1, cv2.LINE_AA, 4
        )
    s.ink(un.astype(np.float32) / 255, c)
    e = cv2.morphologyEx(
        (un > 127).astype(np.uint8),
        cv2.MORPH_GRADIENT,
        cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (lw + 1, lw + 1)),
    )
    s.lines = np.maximum(s.lines, blur((e > 0).astype(np.float32), 1.4))
    if curl:
        t = np.linspace(0, 1, 44)
        an = 1.2 + t * 8
        s.stroke(
            np.stack(
                [
                    x - 0.45 * sz + 0.24 * sz * (1 - 0.85 * t) * np.cos(an),
                    y - 0.1 * sz + 0.24 * sz * (1 - 0.85 * t) * np.sin(an),
                ],
                1,
            ),
            6,
        )


def bubbles(s, x, y, sz, seed=0, n=16, flat=0.45):
    r = np.random.default_rng(seed)
    q = sorted(
        [
            (
                y + flat * sz * r.uniform(-1, 0.6) * np.sqrt(max(0, 1 - u * u)),
                x + sz * u,
                sz * r.uniform(0.14, 0.26),
            )
            for u in np.linspace(-1, 1, n)
        ]
    )
    for b, a, c in q:
        s.ellipse(a, b, c, c, 0, CREAM, 8)
        arc_line(s, a, b, c * 0.6, c * 0.6, 190, 260, 4)


def scaleson(s, m, x0, x1, y0, y1, p=58, lw=4):
    old = s.clip
    s.clip = m
    for j, y in enumerate(np.arange(y0, y1, p * 0.6)):
        for x in np.arange(x0 + p / 2 * (j % 2), x1, p):
            t = np.linspace(0, np.pi, 14)
            s.stroke(np.stack([x + p * 0.47 * np.cos(t), y + p * 0.47 * np.sin(t)], 1), lw)
    s.clip = old


def paste_mir(s, o, sc, x, y, px, py):
    paste(s, o, np.float32([[-sc, 0, x + sc * px], [0, sc, y - sc * py]]))
