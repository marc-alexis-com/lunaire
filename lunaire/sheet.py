"""A sheet: one array of inks, one array of black lines, and the tools to draw on both."""

from pathlib import Path

import cv2
import numpy as np

from .palette import *
from .texture import blur, smoothstep

W, H = 3840, 2400
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)

# The three characters, cut out of the painting: a mask (m), the black lines (k) and the inks (lab) of each
with np.load(Path(__file__).with_name("cast.npz")) as _file:
    CUTOUTS = {k: _file[k].astype(np.float32) / 255 if k[1:] == "k" else _file[k] for k in _file.files}


def smooth(p, closed=True, n=3):
    """Chaikin curve: cut every corner, n times."""
    p = np.array(p, float)
    for _ in range(n):
        a, b = (p, np.roll(p, -1, 0)) if closed else (p[:-1], p[1:])
        q = np.empty((2 * len(a), 2))
        q[0::2] = 0.75 * a + 0.25 * b
        q[1::2] = 0.25 * a + 0.75 * b
        p = q if closed else np.vstack([p[:1], q, p[-1:]])
    return p


def resample(p, step):
    """The same line with evenly spaced points, and the position (0 to 1) of each."""
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    n = max(2, int(d[-1] / step))
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], 1), t / d[-1]


def scale_and_move(sx, ox, oy, sy=None):
    """A map to give as T: every shape can be drawn through it."""
    sy = sx if sy is None else sy
    return lambda p: np.asarray(p, float) * [sx, sy] + [ox, oy]


SAME = scale_and_move(1, 0, 0)


class Sheet:
    """color holds the number of an ink for every pixel, lines the black key lines from 0 to 1."""

    def __init__(s, c):
        s.color = np.full((H, W), c, np.uint8)
        s.lines = np.zeros((H, W), np.float32)
        s.clip = None

    def mask(s, p):
        """The inside of a closed line, from 0 to 1."""
        m = np.zeros((H, W), np.uint8)
        cv2.fillPoly(m, [np.round(np.clip(p, -3e4, 3e4) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        m = m.astype(np.float32) / 255
        return m if s.clip is None else m * s.clip

    def stroke(s, p, lw, closed=False):
        """A plain black line through the points."""
        q = np.zeros((H, W), np.uint8)
        cv2.polylines(
            q,
            [np.round(np.clip(p, -3e4, 3e4) * 16).astype(np.int32)],
            closed,
            255,
            max(1, int(round(lw))),
            cv2.LINE_AA,
            4,
        )
        q = q.astype(np.float32) / 255
        s.lines = np.maximum(s.lines, q if s.clip is None else q * s.clip)

    def ink(s, m, c, erase=True):
        """Lay ink c where m is, and cover the lines below."""
        s.color[m > 0.5] = c
        if erase:
            s.lines = s.lines * (1 - m)

    def fill(s, p, c, T=SAME, lw=10, n=3):
        """A closed shape: ink c, then its outline (lw=0 for none). n is how much its corners are rounded."""
        p = T(p)
        p = smooth(p, True, n) if n else p
        s.ink(s.mask(p), c)
        if lw:
            s.stroke(p, lw, True)
        return p

    def tone(s, p, c, T=SAME, n=3):
        """Change the ink inside a shape, the lines stay."""
        p = T(p)
        s.color[s.mask(smooth(p, True, n) if n else p) > 0.5] = c

    def line(s, p, wd=4.5, T=SAME, c=None, n=3):
        """A line that swells in the middle, black or in ink c."""
        p = smooth(T(p), False, n)
        d = np.gradient(p, axis=0)
        d /= np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-6
        nn = np.stack([-d[:, 1], d[:, 0]], 1)
        t = np.linspace(0, 1, len(p))
        w = (wd * np.sin(np.pi * np.clip(t * 0.9 + 0.05, 0, 1)) ** 0.6)[:, None]
        m = s.mask(np.vstack([p + nn * w, (p - nn * w)[::-1]]))
        if c is None:
            s.lines = np.maximum(s.lines, m)
        else:
            s.ink(m, c)

    def ellipse(s, cx, cy, a, b, ang, c, lw=8, T=SAME):
        """An ellipse: center, radii, angle, ink."""
        t = np.linspace(0, 2 * np.pi, max(60, int(max(a, b) * 0.8)))[:-1]
        an = np.radians(ang)
        p = np.stack(
            [
                cx + a * np.cos(t) * np.cos(an) - b * np.sin(t) * np.sin(an),
                cy + a * np.cos(t) * np.sin(an) + b * np.sin(t) * np.cos(an),
            ],
            1,
        )
        s.fill(p, c, T, lw, 0)

    def tube(
        s, sp, rad, c,
        shade=None,
        rings=0,
        lw=10,
        scales=0,
        belly=None,
        side=1,
        T=SAME,
        cap=True,
        chunk=10,
        ringw=3.0,
    ):
        """a body along a spine, laid down piece by piece so it can pass over itself"""
        p, t = resample(smooth(T(sp), False, 4), 9.0)
        r = np.interp(t, np.linspace(0, 1, len(rad)), rad)
        r = cv2.GaussianBlur(r[None].astype(np.float32), (0, 0), 6, borderType=cv2.BORDER_REPLICATE)[0]
        d = np.gradient(p, axis=0)
        d = np.stack(
            [cv2.GaussianBlur(d[:, i][None], (0, 0), 2, borderType=cv2.BORDER_REPLICATE)[0] for i in (0, 1)],
            1,
        )
        d /= np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-9
        nn = np.stack([-d[:, 1], d[:, 0]], 1) * side
        at = lambda i, u: p[i] + nn[i] * (r[i] * u)[..., None] if np.ndim(i) else p[i] + nn[i] * r[i] * u
        N = len(p)
        row = 0
        acc = 0.0
        dl = 9.0
        for a in range(0, N - 1, chunk):
            i = np.arange(max(0, a - 1), min(N, a + chunk + 2))
            L_, R_ = at(i, np.ones(len(i))), at(i, -np.ones(len(i)))
            s.ink(s.mask(np.vstack([L_, R_[::-1]])), c)
            if shade is not None:
                s.color[s.mask(np.vstack([at(i, np.full(len(i), 0.45)), L_[::-1]])) > 0.5] = shade
            if belly is not None:
                q = at(i, np.full(len(i), -0.42))
                s.ink(s.mask(np.vstack([q, R_[::-1]])), belly)
                s.stroke(q, lw * 0.6)
            j = np.arange(max(0, a - 2), min(N, a + chunk + 2))
            s.stroke(at(j, np.ones(len(j))), lw)
            s.stroke(at(j, -np.ones(len(j))), lw)
            for b in range(a, min(N - 1, a + chunk)):
                acc += dl
                if rings and acc >= rings * (0.4 + 0.6 * r[b] / r.max()):
                    acc = 0
                    u = np.linspace(-1, 1 if belly is None else -0.42, 18)
                    an = u if belly is None else (u + 1) / 0.29 - 1
                    q = (
                        np.array([at(b, v) for v in u])
                        + d[b]
                        * (np.sqrt(np.clip(1 - an**2, 0, 1)) * r[b] * (0.30 if belly is None else 0.10))[
                            :, None
                        ]
                    )
                    s.stroke(q, ringw)
            s.rows = None
        if belly is not None:
            i = np.arange(N)
            s.color[s.mask(np.vstack([at(i, np.full(N, -0.42)), at(i, -np.ones(N))[::-1]])) > 0.5] = belly
        if scales:  # overlapping scales, following the spine
            lo = -0.40 if belly is not None else -0.93
            q = 0.0
            row = 0
            vis = None
            while q < t[-1] * N - 3:
                i = int(q)
                if i >= N - 2:
                    break
                rr = r[i]
                n_ = max(3, int(rr * (0.95 - lo) / scales))
                w = (0.95 - lo) / n_
                for m in range(-1, n_ + 1):
                    u0 = lo + w * (m + 0.5 * (row % 2))
                    u1 = u0 + w
                    uu = np.linspace(u0, u1, 12)
                    if u1 < lo + 0.02 or u0 > 0.93:
                        continue
                    ok = (uu >= lo) & (uu <= 0.96)
                    h_ = np.sqrt(np.clip(1 - ((uu - u0) / w * 2 - 1) ** 2, 0, 1)) * scales * 0.62
                    if ok.sum() > 2:
                        s.stroke((np.array([at(i, v) for v in uu]) + d[i] * h_[:, None])[ok], ringw)
                q += scales * 0.62 / dl
                row += 1
        if cap:
            e_ = N - 1
            an = np.linspace(0, np.pi, 24)
            q = np.array([p[e_] + nn[e_] * r[e_] * np.cos(v) + d[e_] * r[e_] * np.sin(v) for v in an])
            s.ink(s.mask(q), c)
            s.stroke(q, lw)
        return p, d, nn, r

    def stamp(s, nm, sc=1.0, ox=0, oy=0, remap=None, sub=None, kw=0.0):
        """a figure from the separated painting; one mask per colour keeps the edges clean at any size"""
        M = np.float32([[sc, 0, ox], [0, sc, oy]])
        fl = cv2.INTER_LINEAR
        m0 = CUTOUTS[nm + "m"] if sub is None else CUTOUTS[nm + "m"] & sub
        g = lambda x: cv2.warpAffine(
            blur(x.astype(np.float32), 0.45 / sc if sc < 0.9 else 0), M, (W, H), flags=fl
        )
        m = g(m0)
        lb = CUTOUTS["lab" + nm]
        best = np.full((H, W), 0.0, np.float32)
        ci = np.zeros((H, W), np.uint8)
        for c in np.unique(lb[m0]):
            v = g(m0 & (lb == c))
            v = blur(v, 1.2) if sc < 0.9 else v
            u = v > best
            best[u] = v[u]
            ci[u] = c if remap is None else remap.get(int(c), int(c))
        k = CUTOUTS[nm + "k"] * (1 if sub is None else sub)
        if kw:
            k = cv2.dilate(k, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kw, kw)))
        k = cv2.warpAffine(blur(k, 0.35 / sc if sc < 0.9 else 0), M, (W, H), flags=fl)
        al = smoothstep(0.4, 0.6, m)
        s.color = np.where(al > 0.5, ci, s.color)
        s.lines = np.maximum(s.lines * (1 - smoothstep(0.1, 0.5, m)), k)
        return m
