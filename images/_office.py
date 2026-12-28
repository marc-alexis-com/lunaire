import cv2
import numpy as np

from lunaire import *


def mir(sc, ox, oy, px, py):
    return np.float32([[-sc, 0, ox + sc * px], [0, sc, oy - sc * py]])


def rot(T0, a, cx=0, cy=0):
    r = np.radians(a)
    A = np.array([[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]])
    return lambda p: T0((np.asarray(p, float) - [cx, cy]) @ A + [cx, cy])


def at(x, y, sc=1.0, a=0, fx=1):
    r = np.radians(a)
    A = np.array([[np.cos(r), np.sin(r)], [-np.sin(r), np.cos(r)]])
    return lambda p: (np.asarray(p, float) * [sc * fx, sc]) @ A + [x, y]


def box(s, x0, y0, x1, y1, c, lw=11):
    s.fill([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c, SAME, lw, 0)


def cloud(s, cx, cy, sz, look=0, eye=True, tails=True):
    un = np.zeros((H, W), np.uint8)
    for x, y, r_ in [
        (-1.25, 0.12, 0.36), (-0.75, -0.22, 0.50), (0, -0.42, 0.66), (0.78, -0.18, 0.50),
        (1.28, 0.14, 0.34), (0, 0.12, 0.55), (-0.6, 0.18, 0.36), (0.65, 0.18, 0.36),
    ]:
        cv2.circle(
            un, (int((cx + x * sz) * 16), int((cy + y * sz) * 16)), int(r_ * sz * 16), 255, -1, cv2.LINE_AA, 4
        )
    if tails:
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
    if not eye:
        sleeping_face(s, cx, cy - 0.12 * sz, 0.62 * sz, 0.9, mouth="smile")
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


def eyeball(s, x, y, r, dx=0, dy=0, lid=PINK, lw=11, half=0.38):
    """a round calm eye with a heavy lid"""
    s.ellipse(x, y, r, r, 0, CREAM, lw)
    X0, Y0 = x + dx * r, y + dy * r
    s.ellipse(X0, Y0, 0.52 * r, 0.52 * r, 0, BLUE, lw * 0.8)
    for a in np.linspace(0, 2 * np.pi, 17)[:-1]:
        c_ = np.array([np.cos(a), np.sin(a)])
        s.stroke(np.array([[X0, Y0] + c_ * 0.33 * r, [X0, Y0] + c_ * 0.45 * r]), lw * 0.5)
    s.ellipse(X0, Y0, 0.26 * r, 0.26 * r, 0, BLACK, 0)
    s.ellipse(X0 - 0.16 * r, Y0 + 0.02 * r, 0.085 * r, 0.085 * r, 0, CREAM, 0)
    t0 = np.arcsin(half)
    t = np.linspace(np.pi + t0, 2 * np.pi - t0, 60)
    top = np.stack([x + r * np.cos(t), y + r * np.sin(t)], 1)
    u = np.linspace(-1, 1, 40)
    xe = r * np.cos(t0)
    s.fill(
        np.vstack([top, np.stack([x - u * xe, y - half * r + (1 - u**2) * r * 0.16], 1)]), lid, SAME, lw, 0
    )
    arc_line(s, x, y - half * r - 0.42 * r, 0.52 * r, 0.16 * r, 25, 155, lw * 0.55)


def shoe(s, x, y, sc, c=BLUE, fx=1, lw=9):
    s.fill([(-34, -52), (26, -52), (34, -22), (92, -12), (104, 16), (-36, 18)], c, at(x, y, sc, 0, fx), lw, 2)


def limb(s, p, r, c=CREAM, lw=9):
    s.tube(p, [r] * 6, c, None, lw=lw, cap=False, chunk=8)


def stamp(s, x, y, r, kind, c=RED, a=0):
    T = at(x, y, r, a)
    an = np.linspace(0, 2 * np.pi, 40)[:-1]
    circ = lambda q, ox=0: np.stack([q * np.cos(an) + ox, q * np.sin(an)], 1)
    s.tone(circ(1.0), c, T, 0)
    s.tone(circ(0.80), CREAM, T, 0)
    if kind == "moon":
        s.tone(circ(0.56), c, T, 0)
        s.tone(circ(0.50, 0.28), CREAM, T, 0)
    elif kind == "star":
        b = np.arange(10) * np.pi / 5 - np.pi / 2
        q = np.where(np.arange(10) % 2, 0.26, 0.62)
        s.tone(np.stack([q * np.cos(b), q * np.sin(b)], 1), c, T, 0)
    else:
        s.tone([(-0.66, 0), (0, -0.5), (0.66, 0), (0, 0.5)], c, T, 2)
        s.tone(circ(0.2), CREAM, T, 0)


def papers(s, cx, y0, y1, w, seed=1, h=36, lean=0, taper=0):
    """a stack of files seen from the side, from y0 up to y1"""
    g = np.random.default_rng(seed)
    y = y0
    dr = 0
    i = 0
    while y > y1:
        hh = h * g.uniform(0.7, 1.5)
        dr = 0.75 * dr + g.uniform(-26, 26)
        f = (y0 - y) / max(1, y0 - y1)
        ww = (w * (1 - taper * f) + g.uniform(-24, 24)) / 2
        x = cx + dr + lean * f
        c = [CREAM, CREAM, PALE, CREAM, LIGHT_PINK, CREAM, LIGHT_BLUE][int(g.integers(7))]
        t = g.uniform(-4, 4)
        s.fill([(x - ww, y - hh + t), (x + ww, y - hh - t), (x + ww + 3, y), (x - ww - 3, y)], c, SAME, 7, 0)
        for m in range(1, int(hh // 13)):
            s.line([(x - ww + 20, y - m * 13), (x + ww * g.uniform(-0.2, 0.8), y - m * 13)], 2.2, n=0)
        if i % 9 == 5:  # a sheet slips out, with its stamp
            sd = 1 if g.random() < 0.5 else -1
            X0 = x + sd * ww
            s.fill(
                [
                    (X0 - sd * 70, y - hh), (X0 + sd * 50, y - hh + 4), (X0 + sd * 66, y + 74),
                    (X0 - sd * 54, y + 66),
                ],
                CREAM, SAME, 7, 0,
            )
            stamp(s, X0 + sd * 8, y + 22, 27, ["moon", "star", "eye"][i // 9 % 3])
        y -= hh
        i += 1
    return y


def horizon(s, GY, b=60):
    hx = np.linspace(-200, 4040, 60)
    s.fill(
        np.vstack([np.stack([hx, GY + b * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
        YELLOW, SAME, 11, 0,
    )


MANE = [
    [(900, 600), (800, 520), (700, 560), (600, 500), (740, 430), (880, 470)],
    [(930, 720), (820, 700), (740, 790), (620, 780), (750, 650), (890, 600)],
    [(980, 500), (900, 400), (790, 380), (730, 280), (880, 290), (1010, 400)],
    [(1120, 430), (1070, 310), (970, 240), (960, 130), (1090, 200), (1200, 350)],
    [(1260, 430), (1250, 310), (1180, 230), (1210, 120), (1310, 230), (1350, 390)],
]


def mane(s, T, sc=1.0):
    """T : frame of the head (the one given to dragon_head)"""
    for q in MANE:
        q = (np.array(q, float) - [870, 380]) / 0.92
        s.fill(q, YELLOW, T, 11 * sc, 2)
        s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 5 * sc, T)
