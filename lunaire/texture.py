"""Noise and paper: everything that makes a print look printed."""

import cv2
import numpy as np


def smoothstep(a, b, x):
    """0 below a, 1 above b, a smooth ramp in between."""
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def blur(x, s):
    """Gaussian blur."""
    return cv2.GaussianBlur(x, (0, 0), s) if s > 0 else x


def noise(h, w, s, seed=0):
    """Smooth random field, features of about s pixels, mean 0 and deviation 1."""
    r = np.random.default_rng(seed)
    k = max(1, s / 3)
    n = r.standard_normal((int(h / k) + 8, int(w / k) + 8)).astype(np.float32)
    n = blur(n, 3 if s >= 3 else s)
    n = cv2.resize(n, (int(n.shape[1] * k), int(n.shape[0] * k)), interpolation=cv2.INTER_CUBIC)[:h, :w]
    return (n - n.mean()) / n.std()


def fbm(h, w, s, o=4, seed=0):
    """Several noises, from coarse to fine."""
    t = 0
    for i in range(o):
        t = t + noise(h, w, s / 2**i, seed + i) * 0.55**i
    return t / t.std()


def hex_color(s):
    """ "d62f1e" to the blue, green, red order of OpenCV, from 0 to 1."""
    s = s.lstrip("#")
    return np.array([int(s[i : i + 2], 16) for i in (4, 2, 0)], np.float32) / 255


def paper(h, w, col, seed=5, amt=0.03):
    """Paper: soft stains, grain and fibres."""
    n = fbm(h, w, 500, 3, seed) * 0.4 + noise(h, w, 2.2, seed + 9) * 0.5 + noise(h, w, 14, seed + 11) * 0.5
    fib = cv2.blur(
        np.random.default_rng(seed).standard_normal((h, w)).astype(np.float32), (23, 1)
    ) + cv2.blur(np.random.default_rng(seed + 1).standard_normal((h, w)).astype(np.float32), (1, 17))
    return np.clip(col[None, None] * (1 + amt * (n + fib * 1.2))[..., None], 0, 1)
