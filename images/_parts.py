import cv2
import numpy as np

from lunaire import *


def disc_tube(un, pts, rad):
    p, t = resample(smooth(np.array(pts, float), False, 4), 6.0)
    r = np.interp(t, np.linspace(0, 1, len(rad)), rad)
    for (x, y), q in zip(p, r):
        cv2.circle(un, (int(x * 16), int(y * 16)), int(q * 16), 255, -1, cv2.LINE_AA, 4)


def union(s, parts, c, lw=12):
    un = np.zeros((H, W), np.uint8)
    for pts, rad in parts:
        disc_tube(un, pts, rad)
    g = blur(un.astype(np.float32) / 255, 7)
    un = (smoothstep(0.42, 0.58, g) * 255).astype(np.uint8)  # soft webs between fingers
    s.ink(un.astype(np.float32) / 255, c)
    e = cv2.morphologyEx(
        (un > 127).astype(np.uint8),
        cv2.MORPH_GRADIENT,
        cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (lw, lw)),
    )
    s.lines = np.maximum(s.lines, blur((e > 0).astype(np.float32), 1.4))
    return un > 127


def rot(sc, ox, oy, a=0, fx=1):
    a = np.radians(a)
    A = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) * sc
    return lambda p: (np.asarray(p, float) * [fx, 1]) @ A.T + [ox, oy]


def shoe(s, x, y, k, c=RED, fx=1, a=0):
    """side view, (x,y) = ankle, sole about 95k lower"""
    T = rot(k, x, y, a, fx)
    s.fill(
        [(-52, -30), (48, -30), (66, 22), (150, 36), (212, 62), (222, 96), (-62, 96), (-66, 30)], c, T, 11, 2
    )
    s.fill([(-66, 84), (224, 84), (226, 106), (-20, 106), (-22, 122), (-68, 122)], BLACK, T, 0, 0)
    s.line([(40, -6), (92, 26)], 5, T)
    s.line([(64, -14), (112, 20)], 5, T)
    s.line([(120, 48), (160, 56), (188, 74)], 6, T, c=CREAM)


def moustache(s, x, y, k, a=0, up=1.0, c=NAVY):
    """a pair of whiskers beating like wings"""
    for fx in (-1, 1):
        T = rot(k, x, y, a, fx)
        u = up
        s.fill(
            [
                (-6, -20), (60, -62 * u - 10), (150, -74 * u - 6), (235, -30 * u), (300, -34 * u),
                (338, -84 * u), (318, -124 * u), (352, -134 * u), (388, -76 * u), (352, 8), (262, 44),
                (150, 34), (60, 52), (-6, 34),
            ],
            c, T, 9, 3,
        )
        s.line([(40, -8), (130, -28 * u), (220, 2), (300, -2)], 4, T, c=LIGHT_BLUE)
        s.line([(50, 20), (130, 6), (200, 18)], 3.5, T, c=LIGHT_BLUE)


def ear(s, T, lw=9, c=LIGHT_PINK):
    s.fill(
        [
            (10, 40), (20, -60), (70, -150), (160, -180), (230, -130), (235, -40), (190, 30), (165, 95),
            (110, 130), (60, 110),
        ],
        c, T, lw, 3,
    )
    s.line([(45, -30), (75, -110), (150, -140), (200, -95), (192, -25), (150, 30)], lw * 0.65, T)
    s.line([(80, 40), (75, -40), (120, -85), (155, -50), (130, 0), (105, 30), (122, 70)], lw * 0.65, T)
    s.fill([(92, 20), (100, -20), (122, -30), (120, 5), (105, 32)], PINK, T, 0, 2)


def earfly(s, x, y, k, a=0, sq=0.8, c=LIGHT_PINK):
    for fx in (-1, 1):
        T0 = rot(k, x, y, a)
        T = lambda p, fx=fx: T0(np.asarray(p, float) * [fx * sq, 1.0])
        ear(s, T, 9 if k > 0.7 else 6, c)
    T0 = rot(k, x, y, a)
    s.fill([(-14, -60), (14, -60), (17, 30), (0, 110), (-17, 30)], NAVY, T0, 8, 2)
    for fx in (-1, 1):
        s.line([(fx * 5, -60), (fx * 22, -120), (fx * 58, -150), (fx * 66, -128)], 5, T0)


def cloudlet(s, cx, cy, k, c=CREAM):
    un = np.zeros((H, W), np.uint8)
