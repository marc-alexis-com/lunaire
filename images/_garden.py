import cv2
import numpy as np

from lunaire import *


def rotT(cx, cy, a, sc=1, mx=1):
    r = np.radians(a)
    c, d = np.cos(r), np.sin(r)
    return lambda p: (np.asarray(p, float) * [sc * mx, sc]) @ np.array([[c, d], [-d, c]]) + [cx, cy]


def petal(s, cx, cy, a, L, w, c, lw=10, tip=0.0, vein=True, ci=None):
    """rounded petal growing from (cx,cy) in direction a (0 = up); tip>0 makes it pointed"""
    T = rotT(cx, cy, a)
    P = (
        [
            (-w * 0.25, 0), (-w * 0.95, -L * 0.45), (-w * (0.85 - 0.45 * tip), -L * 0.88),
            (-w * 0.12, -L * (1.02 + 0.1 * tip)), (w * 0.12, -L * (1.02 + 0.1 * tip)),
            (w * (0.85 - 0.45 * tip), -L * 0.88), (w * 0.95, -L * 0.45), (w * 0.25, 0),
        ]
        if tip
        else [
            (-w * 0.25, 0), (-w * 0.9, -L * 0.45), (-w * 0.95, -L * 0.85), (-w * 0.5, -L * 1.04),
            (0, -L * 0.93), (w * 0.5, -L * 1.04), (w * 0.95, -L * 0.85), (w * 0.9, -L * 0.45),
            (w * 0.25, 0),
        ]
    )
    s.fill(P, c, T, lw, 3 if tip else 2)
    if ci is not None:
        s.tone(
            [(-w * 0.2, 0), (-w * 0.5, -L * 0.4), (0, -L * 0.72), (w * 0.5, -L * 0.4), (w * 0.2, 0)], ci, T, 3
        )
    if vein:
        for u in (-0.42, 0, 0.42):
            s.line(
                [
                    (u * w * 0.5, -L * 0.5), (u * w * 0.95, -L * 0.68),
                    (u * w * 1.1, -L * (0.84 if u else 0.80)),
                ],
                lw * 0.5,
                T,
            )


def leaf(s, x, y, a, L, w, c=GREEN, c2=DARK_GREEN, lw=10):
    T = rotT(x, y, a)
    s.fill(
        [
            (0, 0), (-w * 0.7, -L * 0.25), (-w, -L * 0.55), (-w * 0.4, -L * 0.88), (0, -L * 1.08),
            (w * 0.4, -L * 0.88), (w, -L * 0.55), (w * 0.7, -L * 0.25),
        ],
        c, T, lw, 2,
    )
    s.tone(
        [(0, 0), (w * 0.62, -L * 0.27), (w * 0.9, -L * 0.55), (w * 0.36, -L * 0.86), (0, -L * 1.0)], c2, T, 2
    )
    s.line([(0, 0), (L * 0.02, -L * 0.5), (0, -L * 0.95)], lw * 0.55, T)
    for v in (0.3, 0.5, 0.68):
        for g in (-1, 1):
            s.line(
                [(0, -L * v), (g * w * 0.35, -L * (v + 0.09)), (g * w * 0.62, -L * (v + 0.13))], lw * 0.38, T
            )


def eye(s, cx, cy, r, lx=0, ly=0, iris=BLUE, lw=10, rot=0, lash=True):
    """almond eye, half width r, looking towards (lx,ly) in -1..1"""
    T = rotT(cx, cy, rot, r)
    s.fill(
        [
            (-1, 0.06), (-0.58, -0.44), (0, -0.62), (0.58, -0.44), (1, 0.06), (0.55, 0.42), (0, 0.54),
            (-0.55, 0.42),
        ],
        CREAM, T, lw, 3,
    )
    old = s.clip
    m = s.mask(
        smooth(
            T(
                [
                    (-1, 0.06), (-0.58, -0.44), (0, -0.62), (0.58, -0.44), (1, 0.06), (0.55, 0.42),
                    (0, 0.54), (-0.55, 0.42),
                ]
            ),
            True,
            3,
        )
    )
    s.clip = m
    x, y = cx + lx * r * 0.36, cy - 0.03 * r + ly * r * 0.14
    s.ellipse(x, y, r * 0.40, r * 0.40, 0, iris, lw * 0.8)
    s.ellipse(x + lx * r * 0.04, y, r * 0.20, r * 0.20, 0, BLACK, 0)
    s.ellipse(x - r * 0.13, y - r * 0.15, r * 0.075, r * 0.075, 0, CREAM, 0)
    s.clip = old
    (
        s.fill(
            [
                (-1, 0.06), (-0.58, -0.44), (0, -0.62), (0.58, -0.44), (1, 0.06), (0.55, 0.42), (0, 0.54),
                (-0.55, 0.42),
            ],
            255, T, 0, 3,
        )
        if False
        else s.stroke(
            smooth(
                T(
                    [
                        (-1, 0.06), (-0.58, -0.44), (0, -0.62), (0.58, -0.44), (1, 0.06), (0.55, 0.42),
                        (0, 0.54), (-0.55, 0.42),
                    ]
                ),
                True,
                3,
            ),
            lw,
            True,
        )
    )
    s.line([(-1.02, -0.18), (-0.6, -0.64), (0, -0.82), (0.6, -0.64), (1.02, -0.18)], lw * 0.6, T)


def shadow(s, x, y, rx, ry=None, c=BROWN):
    s.ellipse(x, y, rx, ry or rx * 0.075, 0, c, 0)


def scallop(s, blobs, c, lw=12):
    un = np.zeros((H, W), np.uint8)
    for x, y, a, b in blobs:
        cv2.ellipse(
            un, (int(x * 16), int(y * 16)), (int(a * 16), int(b * 16)), 0, 0, 360, 255, -1, cv2.LINE_AA, 4
        )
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


def ground(s, gy, c, bow=60):
    hx = np.linspace(-200, 4040, 60)
    s.fill(
        np.vstack([np.stack([hx, gy + bow * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
        c, SAME, 11, 0,
    )


def mushroom(s, cx, top, wd, hd, foot, cap=RED, sw=0.17):
    """flat-topped toadstool; cap wd wide, hd high, stem down to foot"""
    shadow(s, cx + 20, foot + 4, wd * 0.42)
    s.fill(
        [
            (cx - wd * sw, top + hd * 0.8), (cx - wd * sw * 0.8, (top + foot) / 2),
            (cx - wd * sw * 1.25, foot - 10), (cx - wd * sw * 0.6, foot + 22),
            (cx + wd * sw * 0.6, foot + 22), (cx + wd * sw * 1.25, foot - 10),
            (cx + wd * sw * 0.8, (top + foot) / 2), (cx + wd * sw, top + hd * 0.8),
        ],
        CREAM, SAME, 11, 2,
    )
    for u in (-0.45, 0.05, 0.5):
        s.line(
            [
                (cx + u * wd * sw, top + hd * 1.35), (cx + u * wd * sw * 0.8, (top + foot) / 2 + 40),
                (cx + u * wd * sw * 1.0, foot - 50),
            ],
            5,
        )
    s.fill(
        [
            (cx - wd * 0.5, top + hd * 0.86), (cx - wd * 0.25, top + hd * 1.12),
            (cx + wd * 0.25, top + hd * 1.12), (cx + wd * 0.5, top + hd * 0.86),
            (cx + wd * 0.3, top + hd * 0.7), (cx - wd * 0.3, top + hd * 0.7),
        ],
        PALE, SAME, 10, 2,
    )
    for u in np.linspace(-0.4, 0.4, 13):
        s.line(
            [
                (cx + u * wd * 0.8, top + hd * 0.75),
                (cx + u * wd * 0.97, top + hd * (1.04 - 0.5 * abs(u) ** 2.2)),
            ],
            4,
            n=0,
        )
    p = [
        (cx - wd * 0.515, top + hd * 0.92), (cx - wd * 0.53, top + hd * 0.55),
        (cx - wd * 0.45, top + hd * 0.12), (cx - wd * 0.33, top), (cx + wd * 0.33, top),
        (cx + wd * 0.45, top + hd * 0.12), (cx + wd * 0.53, top + hd * 0.55),
        (cx + wd * 0.515, top + hd * 0.92), (cx + wd * 0.25, top + hd * 0.80),
        (cx - wd * 0.25, top + hd * 0.80),
    ]
    s.fill(p, cap, SAME, 11, 2)
    for u, v, r in [
        (-0.36, 0.45, 0.055), (-0.16, 0.42, 0.075), (0.09, 0.52, 0.05), (0.30, 0.36, 0.07),
        (0.43, 0.62, 0.04), (-0.45, 0.70, 0.03),
    ]:
        s.ellipse(cx + u * wd, top + v * hd, r * wd, r * wd * 0.62, 0, CREAM, 8)
