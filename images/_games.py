import cv2
import numpy as np

from lunaire import *


def Tm(sc, ox, oy, rot=0, px=0, py=0):
    a = np.radians(rot)
    A = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.diag([-sc, sc])
    return np.c_[A, np.array([ox, oy]) - A @ np.array([px, py])]


def moon(s, x, y, r, rot=0, c=CREAM, cr=PALE, lw=12, mouth="smile", one=False):
    a = np.radians(rot)
    s.ellipse(x, y, r, r, 0, c, lw)
    for u, v, p, q in [
        (-0.50, -0.50, 0.17, 0.13), (0.48, -0.62, 0.11, 0.085), (0.72, 0.10, 0.09, 0.13),
        (-0.10, -0.78, 0.08, 0.055), (-0.76, 0.16, 0.07, 0.10), (0.34, 0.74, 0.15, 0.085),
        (-0.36, 0.70, 0.08, 0.05),
    ]:
        s.ellipse(
            x + r * (u * np.cos(a) - v * np.sin(a)),
            y + r * (u * np.sin(a) + v * np.cos(a)),
            p * r,
            q * r,
            20 + rot,
            cr,
            lw * 0.55,
        )
    if not rot:
        sleeping_face(s, x, y + r * 0.02, r * 0.95, lw / 12, mouth=mouth, one_open=one)
    else:
        o = Sheet(NOTHING)
        sleeping_face(o, 1920, 1200, r * 0.95, lw / 12, mouth=mouth)
        M = place(1, x, y, rot, 1920, 1200)
        o.color[(o.color == NOTHING) & ((X - 1920) ** 2 + (Y - 1200) ** 2 < (r * 0.85) ** 2)] = c
        paste_keep(s, o, M)


def paste_keep(s, o, M):
    """ink and cheeks only"""
    M = np.float32(M)
    k = cv2.warpAffine(o.lines, M, (W, H))
    ch = cv2.warpAffine((o.color == LIGHT_PINK).astype(np.float32), M, (W, H))
    s.color[ch > 0.5] = LIGHT_PINK
    bl = cv2.warpAffine((o.color == BLACK).astype(np.float32), M, (W, H))
    s.color[bl > 0.5] = BLACK
    s.lines = np.maximum(s.lines, k)


def turned(s, cx, y, sz, prof, col, shade, rings, lw=11, T=None):
    """lathe-turned wood: prof = (half width, height above ground) from top to foot"""
    p = np.array(prof, float)
    R_ = smooth(np.stack([p[:, 0], -p[:, 1]], 1), False, 3)
    foot = np.linspace(0, np.pi, 24)
    b = np.stack([p[-1, 0] * np.cos(foot), -p[-1, 1] + 0.16 * p[-1, 0] * np.sin(foot)], 1)
    T = T or (lambda q: np.asarray(q, float) * sz + [cx, y])
    L_ = R_ * [-1, 1]
    s.fill(np.vstack([R_, b, L_[::-1]]), col, T, lw, 0)
    s.tone(np.vstack([R_, b[:12], R_[::-1] * [0.45, 1] + [0, 0.02]]), shade, T, 0)
    s.stroke(T(np.vstack([R_, b, L_[::-1]])), lw, True)
    for w, h in rings:
        t = np.linspace(0, np.pi, 24)
        s.stroke(T(np.stack([w * np.cos(t), -h + 0.16 * w * np.sin(t)], 1)), lw * 0.6)
