import cv2
import numpy as np

from lunaire import *


def at(sc, ox, oy, rot=0):
    a = np.radians(rot)
    R_ = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
    return lambda p: np.asarray(p, float) @ R_ * sc + [ox, oy]


def shadow(s, x, y, rx, b=None):
    s.ellipse(x, y, rx, b or max(11, rx * 0.075), 0, BROWN, 0)


def roof(s, T, y0, y1, wt, wb, c, cd, k=1.0, ridge=None, n=9):
    """hipped roof, concave slopes and lifted corners"""
    h = y1 - y0
    e = lambda u: h * 0.02 + h * 0.30 * (1 - abs(u) ** 2.6)  # lower edge: corners up
    sl = lambda v: wt + (wb - wt) * (v**1.75)
    v = np.linspace(0, 1, 24)
    r = np.stack([sl(v), y0 + h * 0.80 * v], 1)
    r = np.vstack([r, [(wb * 1.07, y0 + h * 0.70)]])
    u = np.linspace(1, -1, 40)
    b = np.stack([u * wb, y0 + h * 0.78 + np.array([e(a) for a in u])], 1)
    s.fill(np.vstack([r, b, (r * [-1, 1])[::-1]]), c, T, 11 * k, 0)
    for i in range(1, n):
        a = -1 + 2 * i / n
        q = np.stack([a * sl(v), y0 + v * (h * 0.76 + e(a))], 1)
        s.stroke(T(q), 5 * k)
    # tile ends
    b2 = b - [0, h * 0.13]
    s.fill(np.vstack([b, b2[::-1]]), cd, T, 7 * k, 0)
    if ridge is not None:
        s.fill(
            [
                (-wt * 1.18, y0 - h * 0.16), (-wt * 0.9, y0 - h * 0.06), (wt * 0.9, y0 - h * 0.06),
                (wt * 1.18, y0 - h * 0.16), (wt * 1.12, y0 + h * 0.08), (-wt * 1.12, y0 + h * 0.08),
            ],
            ridge,
            T,
            9 * k,
            1,
        )


def box(s, T, x0, y0, x1, y1, c, lw):
    s.fill([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c, T, lw, 0)


def lattice(s, T, x, y, a, b, c, k):
    box(s, T, x - a, y - b, x + a, y + b, c, 8 * k)
    for u in (-0.33, 0.33):
        s.stroke(T([(x + u * a, y - b), (x + u * a, y + b)]), 4.5 * k)
    s.stroke(T([(x - a, y), (x + a, y)]), 4.5 * k)


def pagoda(s, T, k=1.0, tiers=3, wall=CREAM, cols=(GREEN, RED, GREEN), face="smile"):
    """base centre at (0,0), the ground floor carries the calm face"""
    W0 = 300
    y = 0
    box(s, T, -W0 * 1.14, -44, W0 * 1.14, 0, YELLOW, 10 * k)
    y = -44
    w = W0
    h = 300
    dk = {GREEN: DARK_GREEN, RED: ORANGE, PINK: PURPLE, PURPLE: PINK}
    for i in range(tiers):
        box(s, T, -w, y - h, w, y, wall, 10 * k)
        for sg in (-1, 1):
            box(
                s,
                T,
                sg * w - (24 if sg > 0 else 0),
                y - h,
                sg * w + (0 if sg > 0 else 24),
                y,
                RED if cols[i % 3] != RED else BLUE,
                7 * k,
            )
        if i == 0:

            class Q:
                pass

            q = Q()
            q.fill = lambda p, c, t, l, n=3: s.fill(p, c, T, l, n)
            q.ellipse = lambda a, b, r, r2, an, c, l: s.ellipse(a, b, r, r2, an, c, l, T)
            q.line = lambda p, wd, c=None, n=3: s.line(p, wd, T, c, n)
            sleeping_face(q, 0, y - h * 0.47, 235, 1.15 * k, mouth=face)
        else:
            for x in ((-0.45, 0.45) if w > 150 else (0,)):
                lattice(s, T, x * w, y - h * 0.42, w * 0.20, h * 0.24, YELLOW, k)
        rh = 190 - i * 22
        roof(
            s,
            T,
            y - h - rh + 52,
            y - h + 34,
            w * 0.66,
            w * 1.62,
            cols[i % 3],
            dk[cols[i % 3]],
            k,
            None,
            9 - i,
        )
        y = y - h - rh + 66
        w *= 0.66
        h *= 0.60
    # spire
    yy = y - 10
    for j, r_ in enumerate((46, 36, 26)):
        s.ellipse(0, yy - j * 44, r_, 20, 0, YELLOW, 8 * k, T)
    s.fill([(-12, yy - 110), (0, yy - 200), (12, yy - 110)], YELLOW, T, 8 * k, 1)
    return yy - 200


def birdleg(s, hip, knee, foot, w, k=1.0, raised=False, c=ORANGE, flip=1):
    P = [hip, knee, foot]
    hip, knee, foot = [np.array(p, float) for p in P]
    s.tube(
        [hip, hip * 0.5 + knee * 0.5, knee], [w * 1.15, w * 0.95, w * 0.85], c, None,
        lw=10 * k,
        cap=True,
        chunk=8,
    )
    s.tube(
        [knee, knee * 0.5 + foot * 0.5, foot], [w * 0.95, w * 0.72, w * 0.8], c, None,
        rings=w * 2.6,
        lw=10 * k,
        cap=True,
        chunk=8,
        ringw=4.5 * k,
    )
    s.ellipse(*knee, w * 1.25, w * 1.15, 0, c, 9 * k)
    toes = (
        [(-2.6, 0.5), (1.6, 1.7), (4.6, 1.25), (4.9, 0.15)]
        if not raised
        else [(-2.6, 0.2), (1.5, 3.0), (3.9, 2.9), (4.7, 1.5)]
    )
    for x, y in toes:
        e = foot + np.array([x * flip, y]) * w
        s.tube(
            [foot, foot * 0.45 + e * 0.55 + [0, -w * 0.35], e],
            [w * 0.75, w * 0.62, w * 0.5], c, None,
            lw=9 * k,
            cap=True,
            chunk=6,
        )
        dd = (e - foot) / np.hypot(*(e - foot))
        n_ = np.array([-dd[1], dd[0]])
        s.fill([e + n_ * w * 0.42, e + dd * w * 1.5, e - n_ * w * 0.42], CREAM, SAME, 7 * k, 0)
    s.ellipse(*foot, w * 0.95, w * 0.8, 0, c, 0)


def bloomers(s, x, y, w, h, c, k=1.0):
    s.fill(
        [
            (x - w, y - h * 0.2), (x + w, y - h * 0.2), (x + w * 1.15, y + h * 0.5), (x + w * 0.55, y + h),
            (x - w * 0.55, y + h), (x - w * 1.15, y + h * 0.5),
        ],
        c,
        SAME,
        10 * k,
        2,
    )
    for u in (-0.5, 0, 0.5):
        s.line(
            [(x + u * w, y + h * 0.1), (x + u * w * 1.1, y + h * 0.5), (x + u * w * 0.7, y + h * 0.9)], 5 * k
        )


def ground(s, GY, c=YELLOW, bow=0):
    hx = np.linspace(-200, 4040, 60)
    s.fill(
        np.vstack([np.stack([hx, GY + bow * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
        c, SAME, 11, 0,
    )


def eyecloud(s, cx, cy, sz, look=0):
    un = np.zeros((H, W), np.uint8)
    for x, y, r_ in [
        (-1.25, 0.12, 0.36), (-0.75, -0.22, 0.50), (0, -0.42, 0.66), (0.78, -0.18, 0.50),
        (1.28, 0.14, 0.34), (0, 0.12, 0.55), (-0.6, 0.18, 0.36), (0.65, 0.18, 0.36),
    ]:
        cv2.circle(
            un, (int((cx + x * sz) * 16), int((cy + y * sz) * 16)), int(r_ * sz * 16), 255, -1, cv2.LINE_AA, 4
        )
    for x0, x1, y_ in [(-0.9, -2.3, 0.40), (0.9, 2.5, 0.36)]:
        t = np.linspace(0, 1, 40)
        q = np.stack([cx + sz * (x0 + (x1 - x0) * t), cy + sz * (y_ + 0.05 * np.sin(t * 4))], 1)
        wv = (sz * 0.13 * (1 - t) ** 0.8)[:, None] * [[0, 1]]
        cv2.fillPoly(
            un, [np.round(np.vstack([q - wv, (q + wv)[::-1]]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4
        )
    s.ink(un.astype(np.float32) / 255, CREAM)
    s.lines = np.maximum(
        s.lines,
        blur(
            (
                cv2.morphologyEx(
                    (un > 127).astype(np.uint8),
                    cv2.MORPH_GRADIENT,
                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (12, 12)),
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
            7,
        )
    if look is None:
        return
    e = np.array(
        [
            (-0.62, -0.10), (-0.36, -0.38), (0, -0.50), (0.36, -0.38), (0.62, -0.10), (0.34, 0.10),
            (0, 0.17), (-0.34, 0.10),
        ]
    ) * sz + [cx, cy]
    s.fill(e, CREAM, SAME, 11, 3)
    s.ellipse(cx + look * sz, cy - 0.16 * sz, 0.27 * sz, 0.27 * sz, 0, BLUE, 9)
    s.ellipse(cx + look * sz, cy - 0.16 * sz, 0.13 * sz, 0.13 * sz, 0, BLACK, 0)
    s.ellipse(cx + look * sz - 0.08 * sz, cy - 0.25 * sz, 0.05 * sz, 0.05 * sz, 0, CREAM, 0)
    s.line(
        np.array([(-0.66, -0.22), (-0.34, -0.52), (0, -0.63), (0.34, -0.52), (0.66, -0.22)]) * sz + [cx, cy],
        8,
    )


def small_ink(f):
    for q_ in SHIFTS:
        SHIFTS[q_] = (SHIFTS[q_][0] * f, SHIFTS[q_][1] * f)
