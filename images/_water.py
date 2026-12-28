import cv2
import numpy as np

from lunaire import *


def outline(s, un, lw=11):
    s.lines = np.maximum(
        s.lines,
        blur(
            (
                cv2.morphologyEx(
                    (un > 0.5).astype(np.uint8),
                    cv2.MORPH_GRADIENT,
                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (lw, lw)),
                )
                > 0
            ).astype(np.float32),
            1.4,
        ),
    )


def fan(s, r1, r2, t1, t2, c, bul=0.12, n=6, lw=11, tipc=None, T=SAME):
    """a fin: root r1-r2, outer edge t1-t2 bulging outwards, scalloped, with rays"""
    r1, r2, t1, t2 = [np.array(v, float) for v in (r1, r2, t1, t2)]
    mid = (t1 + t2) / 2 - (r1 + r2) / 2
    u = np.linspace(0, 1, n + 1)
    e = lambda v: t1 + (t2 - t1) * v + mid * bul * 4 * v * (1 - v)
    g = lambda v: r1 + (r2 - r1) * v
    q = [r1, (r1 + t1) / 2 + (r1 - r2) * 0.06]
    for i in range(n):
        q += [e(u[i])] if i == 0 else []
        q += [e((u[i] + u[i + 1]) / 2) + mid * 0.05, e(u[i + 1]) - (mid * 0.03 if i < n - 1 else 0)]
    q += [(r2 + t2) / 2 + (r2 - r1) * 0.06, r2]
    s.fill(q, c, T, lw, 2)
    if tipc is not None:
        v = np.linspace(0, 1, 14)
        a = [e(x) * 0.80 + g(x) * 0.20 for x in v]
        b = [e(x) * 0.55 + g(x) * 0.45 for x in v]
        m = s.mask(T(np.vstack([a, b[::-1]])))
        s.color[(m > 0.5) & (s.lines < 0.5)] = tipc
    for i in range(1, n):
        s.line(
            [
                g(u[i]) * 0.92 + e(u[i]) * 0.08,
                (g(u[i]) + e(u[i])) / 2 + (t1 - t2) * 0.01,
                e(u[i]) * 0.95 + g(u[i]) * 0.05,
            ],
            5,
            T,
        )


HH = [
    (1080, 850), (900, 880), (730, 960), (580, 1090), (490, 1190), (462, 1250), (500, 1300), (470, 1360),
    (530, 1430), (680, 1535), (880, 1610), (1080, 1620), (1190, 1460), (1215, 1240), (1175, 1000),
]


def koihead(s, T, c=CREAM, patch=RED, lw=1.0, asleep=False):
    # barbels behind and in front
    f = lambda p, c, w=11, n=3: s.fill(p, c, T, w * lw, n)
    f(HH, c)
    old = s.clip
    s.clip = s.mask(smooth(T(HH), True, 3))
    s.tone(
        [(1300, 760), (860, 820), (760, 960), (850, 1080), (1010, 1060), (1090, 1180), (1300, 1160)], patch, T
    )
    s.tone([(420, 1130), (560, 1040), (620, 1120), (590, 1200), (430, 1250)], patch, T)
    s.clip = old
    s.stroke(smooth(T(HH), True, 3), 11 * lw, True)
    f([(560, 1290), (480, 1285), (430, 1255), (445, 1205), (500, 1200), (560, 1235)], LIGHT_PINK, 10)
    f([(560, 1300), (490, 1300), (440, 1330), (455, 1385), (520, 1400), (575, 1360)], LIGHT_PINK, 10)
    s.line([(480, 1293), (580, 1296), (680, 1330)], 8 * lw, T)
    ex, ey = 800, 1180
    if asleep:
        a = np.radians(np.linspace(10, 170, 20))
        s.line(np.stack([ex + 88 * np.cos(a), ey - 20 + 58 * np.sin(a)], 1), 9 * lw, T, n=0)
        for q in (30, 60, 90, 120, 150):
            q = np.radians(q)
            p = np.array([ex + 88 * np.cos(q), ey - 20 + 58 * np.sin(q)])
            s.line([p, p + [np.cos(q) * 26, 32]], 5.5 * lw, T, n=0)
    else:
        s.ellipse(ex, ey, 92, 92, 0, YELLOW, 11 * lw, T)
        s.ellipse(ex - 8, ey + 14, 48, 50, 0, BLACK, 0, T)
        s.ellipse(ex - 26, ey - 2, 14, 14, 0, CREAM, 0, T)
        a = np.radians(np.linspace(182, 358, 24))
        s.fill(
            np.r_[
                np.stack([ex + 94 * np.cos(a), ey + 94 * np.sin(a)], 1),
                [(ex + 94, ey - 12), (ex - 94, ey - 12)],
            ],
            LIGHT_PINK,
            T,
            9 * lw,
            0,
        )
    s.ellipse(790, 1370, 70, 42, 0, LIGHT_PINK, 0, T)
    s.line([(1040, 960), (1110, 1120), (1105, 1330), (1010, 1520)], 7 * lw, T)
    s.line([(600, 1130), (625, 1105), (650, 1120)], 6 * lw, T)
    for b in (
        [(560, 1400), (520, 1500), (560, 1600), (500, 1690), (420, 1670)],
        [(660, 1470), (650, 1580), (710, 1660), (670, 1760), (590, 1760)],
    ):
        s.line(b, 17 * lw, T)
        s.line(b, 8 * lw, T, c=YELLOW)


def koibody(s, sp, rad, c=CREAM, patch=RED, spots=(), scales=74, shade=None):
    tb = s.tube(sp, rad, c, shade, scales=scales, lw=11, ringw=5.0, side=1, cap=False)
    p, d, nn, r = tb
    m = np.zeros((H, W), np.float32)
    for a in range(0, len(p) - 1, 6):
        j = slice(a, a + 8)
        m = np.maximum(m, s.mask(np.vstack([(p + nn * r[:, None])[j], (p - nn * r[:, None])[j][::-1]])))
    old = s.clip
    s.clip = m
    for f_, u, a, b, sd in spots:
        i = int(f_ * (len(p) - 1))
        g = np.random.default_rng(sd)
        t = np.linspace(0, 2 * np.pi, 11)[:-1]
        w = 1 + 0.22 * g.standard_normal(10)
        q = (
            p[i]
            + nn[i] * r[i] * u
            + d[i] * (a * w * np.cos(t))[:, None]
            + nn[i] * (b * w * np.sin(t))[:, None]
        )
        s.tone(q, patch)
    s.clip = old
    return tb


def bubbles(s, l, c=CREAM):
    for x, y, r in l:
        s.ellipse(x, y, r, r, 0, c, 8)
        arc_line(s, x, y, r * 0.6, r * 0.6, 190, 260, 4)
