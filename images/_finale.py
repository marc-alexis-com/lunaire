import cv2
import numpy as np

from lunaire import *


def TT(k, x, y, rot=0, mir=1):
    r = np.radians(rot)
    A = np.array([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]]) @ np.diag([k * mir, k])
    return lambda p: np.asarray(p, float) @ A.T + [x, y]


def shadow(s, x, y, rx, ry=None):
    s.ellipse(x, y, rx, ry or max(14, rx * 0.075), 0, BROWN, 0)


def ground(s, GY, c, bow=0):
    hx = np.linspace(-200, 4040, 60)
    s.fill(
        np.vstack([np.stack([hx, GY + bow * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
        c, SAME, 11, 0,
    )


def eyecloud(s, cx, cy, sz, look=0, shut=False, iris=BLUE):
    un = np.zeros((H, W), np.uint8)
    for x, y, r_ in [
        (-1.25, 0.12, 0.36), (-0.75, -0.22, 0.50), (0, -0.42, 0.66), (0.78, -0.18, 0.50),
        (1.28, 0.14, 0.34), (0, 0.12, 0.55), (-0.6, 0.18, 0.36), (0.65, 0.18, 0.36),
    ]:
        cv2.circle(
            un, (int((cx + x * sz) * 16), int((cy + y * sz) * 16)), int(r_ * sz * 16), 255, -1, cv2.LINE_AA, 4
        )
    um = un.astype(np.float32) / 255
    um = um if s.clip is None else um * s.clip
    s.ink(um, CREAM)
    s.lines = np.maximum(
        s.lines,
        blur(
            (
                cv2.morphologyEx(
                    (um > 0.5).astype(np.uint8),
                    cv2.MORPH_GRADIENT,
                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)),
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
            6,
        )
    if shut:
        sleeping_face(s, cx, cy - 0.1 * sz, sz * 0.8, 0.8, mouth="smile")
        return
    e = np.array(
        [
            (-0.62, -0.10), (-0.36, -0.38), (0, -0.50), (0.36, -0.38), (0.62, -0.10), (0.34, 0.10),
            (0, 0.17), (-0.34, 0.10),
        ]
    ) * sz + [cx, cy]
    s.fill(e, CREAM, SAME, 9, 3)
    s.ellipse(cx + look * sz, cy - 0.16 * sz, 0.27 * sz, 0.27 * sz, 0, iris, 7)
    s.ellipse(cx + look * sz, cy - 0.16 * sz, 0.13 * sz, 0.13 * sz, 0, BLACK, 0)
    s.ellipse(cx + look * sz - 0.08 * sz, cy - 0.25 * sz, 0.05 * sz, 0.05 * sz, 0, CREAM, 0)


def eyeball(s, x, y, r, lx=0, ly=0, iris=BLUE, lid=None, lw=10):
    s.ellipse(x, y, r, r, 0, CREAM, lw)
    ix, iy = x + lx * r, y + ly * r
    s.ellipse(ix, iy, r * 0.50, r * 0.50, 0, iris, lw * 0.8)
    s.ellipse(ix, iy, r * 0.25, r * 0.25, 0, BLACK, 0)
    s.ellipse(ix - r * 0.16, iy - r * 0.18, r * 0.09, r * 0.09, 0, CREAM, 0)
    if lid is not None:
        t = np.linspace(np.pi, 2 * np.pi, 40)
        p = np.vstack(
            [
                np.stack([x + r * np.cos(t), y + r * np.sin(t)], 1),
                np.stack([x + r * np.cos(t[::-1]), y - r * 0.12 + r * 0.22 * np.sin(-t[::-1]) * -1], 1),
            ]
        )
        s.fill(p, lid, SAME, lw, 0)


def pot(s, T, k=1.0, knob=False):
    s.fill(
        [(-215, -40), (-262, -120), (-330, -150), (-352, -128), (-300, -70), (-250, 40), (-180, 90)],
        CREAM, T, 10, 2,
    )
    t = np.linspace(-1.5, 1.5, 16)
    s.tube(
        np.stack([122 + 186 * np.cos(t), -6 + 104 * np.sin(t)], 1),
        [17 * k] * 4,
        CREAM,
        None,
        lw=10,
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
    if knob:
        s.ellipse(0, -198, 26, 26, 0, CREAM, 10, T)
    s.line([(-170, 85), (-60, 112), (60, 112), (170, 85)], 5 * k, T, c=BLUE)
    s.line([(-165, -70), (-50, -92), (60, -92), (165, -70)], 5 * k, T, c=BLUE)
    for x in (-85, 35):
        s.line([(x - 34, -8), (x - 10, 10), (x + 16, 8), (x + 36, -10)], 4.5 * k, T)
        s.line([(x - 34, -42), (x, -56), (x + 34, -42)], 3.8 * k, T)
    s.line([(-28, -4), (-44, 34), (-26, 42)], 3.8 * k, T)
    s.fill([(-52, 66), (-22, 58), (8, 66), (-20, 80)], RED, T, 0, 1)
    s.ellipse(-112, 40, 24, 15, 0, LIGHT_PINK, 0, T)
    s.ellipse(72, 40, 24, 15, 0, LIGHT_PINK, 0, T)


def limb(s, p, r, c, shade=None, lw=10):
    s.tube(p, r, c, shade, lw=lw, cap=True, chunk=8)


def shoe(s, x, y, d, k, c=BLACK):
    """foot under a leg; d=+1 points right; y = sole"""
    s.fill(
        [(-34, -70), (26, -70), (44, -44), (110, -34), (128, -8), (118, 0), (-38, 0), (-44, -30)],
        c,
        TT(k, x, y, 0, d),
        10,
        2,
    )


def dhead(s, T, lw=1.2, tongue=True):
    for q in [
        [(900, 600), (800, 520), (700, 560), (600, 500), (740, 430), (880, 470)],
        [(930, 720), (820, 700), (740, 790), (620, 780), (750, 650), (890, 600)],
        [(980, 500), (900, 400), (790, 380), (730, 280), (880, 290), (1010, 400)],
        [(1120, 430), (1070, 310), (970, 240), (960, 130), (1090, 200), (1200, 350)],
        [(1260, 430), (1250, 310), (1180, 230), (1210, 120), (1310, 230), (1350, 390)],
    ]:
        q = (np.array(q, float) - [870, 380]) / 0.92
        s.fill(q, YELLOW, T, 9 * lw, 2)
        s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 4 * lw, T)
    dragon_head(s, T, lw, tongue=tongue)


def soft(k=0.6):
    for q_ in SHIFTS:
        SHIFTS[q_] = (SHIFTS[q_][0] * k, SHIFTS[q_][1] * k)
