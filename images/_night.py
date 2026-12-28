import cv2
import numpy as np

from lunaire import *


def ground(s, c, gy, b=70):
    hx = np.linspace(-200, 4040, 60)
    s.fill(
        np.vstack([np.stack([hx, gy + b * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
        c, SAME, 11, 0,
    )


def star(s, x, y, r, c=YELLOW):
    a = np.arange(8) * np.pi / 4 - np.pi / 2
    q = np.where(np.arange(8) % 2, 0.34, 1.0) * r
    s.fill(np.stack([x + q * np.cos(a), y + q * np.sin(a)], 1), c, SAME, 0, 0)


def stars(s, big, small):
    for x, y, r in big:
        star(s, x, y, r)
    for x, y in small:
        s.ellipse(x, y, 8, 8, 0, CREAM, 0)


def union(s, draw, c, lw=12):
    un = np.zeros((H, W), np.uint8)
    draw(un)
    m = un.astype(np.float32) / 255
    s.ink(m, c)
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


def mir(sc, ox, oy):
    return lambda p: np.asarray(p, float) * [-sc, sc] + [ox, oy]


def rotT(sc, ox, oy, deg, mx=1):
    a = np.radians(deg)
    A = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.diag([sc * mx, sc])
    return lambda p: (A @ np.asarray(p, float).T).T + [ox, oy]


def frill(s, T, lw=11):
    for q in [
        [(130, 60), (40, -60), (-60, -90), (-110, -170), (20, -170), (170, -40)],
        [(250, 0), (200, -120), (110, -190), (100, -290), (220, -220), (330, -60)],
        [(100, 220), (-10, 170), (-90, 220), (-190, 190), (-80, 110), (90, 120)],
        [(130, 400), (30, 390), (-40, 470), (-150, 460), (-30, 340), (110, 290)],
    ]:
        q = np.array(q, float)
        s.fill(q, YELLOW, T, lw, 2)
        s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 5, T)


def shut_eye(s, T, w=9):
    s.fill(
        [(262, 225), (285, 180), (335, 160), (388, 185), (402, 240), (355, 276), (290, 270)], GREEN, T, 0, 3
    )
    t = np.radians(np.linspace(10, 170, 20))
    s.line(np.stack([332 + 62 * np.cos(t), 215 + 34 * np.sin(t)], 1), w, T, n=0)
    for a in (25, 55, 90, 125, 155):
        a = np.radians(a)
        p = np.array([332 + 62 * np.cos(a), 215 + 34 * np.sin(a)])
        s.line([p, p + [20 * np.cos(a), 24]], w * 0.55, T, n=0)


def pot(s, T):
    s.fill(
        [(-215, -40), (-262, -120), (-330, -150), (-352, -128), (-300, -70), (-250, 40), (-180, 90)],
        CREAM, T, 10, 2,
    )
    t = np.linspace(-1.5, 1.5, 16)
    s.tube(
        np.stack([122 + 186 * np.cos(t), -6 + 104 * np.sin(t)], 1),
        [13] * 4,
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
    s.ellipse(0, -198, 24, 24, 0, CREAM, 9, T)
    s.line([(-170, 85), (-60, 112), (60, 112), (170, 85)], 5, T, c=BLUE)
    for x in (-85, 35):
        s.line([(x - 34, -8), (x - 10, 10), (x + 16, 8), (x + 36, -10)], 5.5, T)
    s.line([(-28, -4), (-44, 34), (-26, 42)], 4.5, T)
    s.fill([(-52, 66), (-22, 58), (8, 66), (-20, 80)], RED, T, 0, 1)
    s.ellipse(-112, 40, 24, 15, 0, LIGHT_PINK, 0, T)
    s.ellipse(72, 40, 24, 15, 0, LIGHT_PINK, 0, T)


def crescent(s, cx, cy, r, c=YELLOW, rot=0, lw=10):
    t = np.radians(np.linspace(60, 300, 60))
    a = np.stack([np.cos(t), np.sin(t)], 1)
    u = np.radians(np.linspace(300, 60, 50))
    # inner arc through the same two horns
    h = np.sin(np.radians(60))
    R2 = 0.95
    x0 = 0.5 + np.sqrt(R2**2 - h * h)
    w = np.arcsin(h / R2)
    v = np.linspace(np.pi + w, np.pi - w, 50)
    b = np.stack([x0 + R2 * np.cos(v), R2 * np.sin(v)], 1)
    A = np.radians(rot)
    M = np.array([[np.cos(A), -np.sin(A)], [np.sin(A), np.cos(A)]])
    s.fill((np.vstack([a, b]) * r) @ M.T + [cx, cy], c, SAME, lw, 0)


def softer(f=0.6):
    for q in SHIFTS:
        SHIFTS[q] = (SHIFTS[q][0] * f, SHIFTS[q][1] * f)
