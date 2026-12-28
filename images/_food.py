import numpy as np

from lunaire import *

A = np.array


def el(cx, cy, a, b, a0=0, a1=360, n=90):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([cx + a * np.cos(t), cy + b * np.sin(t)], 1)


def shadow(s, x, y, rx, q=0.09):
    s.ellipse(x, y, rx, rx * q, 0, BROWN, 0)


def bar(s, a, b, wa, wb, c, lw=10):
    a, b = A(a, float), A(b, float)
    v = (b - a) / np.hypot(*(b - a))
    n = A([-v[1], v[0]])
    s.fill([a - n * wa, a + n * wa, b + n * wb, b - n * wb], c, SAME, lw, 0)
    return v, n


def headT(sc, ox, oy, rot=0, flip=False, piv=(150, 250)):
    a = np.radians(rot)
    R_ = A([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.diag([-sc if flip else sc, sc])
    return lambda p: (R_ @ (A(p, float) - piv).T).T + [ox, oy]


def crest(s, H):  # yellow fins behind the head, in head coordinates
    for q in [
        [(33, 239), (-76, 152), (-185, 196), (-293, 130), (-141, 54), (11, 98)],
        [(65, 369), (-54, 348), (-141, 446), (-272, 435), (-130, 293), (22, 239)],
        [(120, 130), (33, 22), (-87, 0), (-152, -109), (11, -98), (152, 22)],
        [(272, 54), (217, -76), (109, -152), (98, -272), (239, -196), (359, -33)],
        [(424, 54), (413, -76), (337, -163), (370, -283), (478, -163), (522, 11)],
    ]:
        q = H(A(q, float))
        s.fill(q, YELLOW, SAME, 10, 2)
        s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 5)


def mirror(M):  # flip a figure left-right about its own pivot: compose with x -> -x
    return M @ np.vstack([np.diag([-1.0, 1.0, 1.0])])


def Tm(sc, ox, oy, rot=0, px=0, py=0):
    a = np.radians(rot)
    R_ = A([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.diag([-sc, sc])
    return np.c_[R_, A([ox, oy]) - R_ @ A([px, py])]
