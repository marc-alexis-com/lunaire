"""The printing press: shaky lines, shifted inks, missing ink, paper grain."""

import os
from pathlib import Path

import cv2
import numpy as np

from .palette import *
from .sheet import H, W, X, Y
from .texture import blur, fbm, hex_color, noise, paper, smoothstep

# How far each ink lands from its place, in pixels
SHIFTS = {
    PINK: (7, -5),
    RED: (-6, 6),
    YELLOW: (6, 7),
    GREEN: (-7, -4),
    DARK_GREEN: (5, -7),
    BLUE: (-5, -6),
    PURPLE: (8, 4),
    PALE: (3, 5),
    LIGHT_PINK: (-7, 3),
    LIGHT_BLUE: (6, -6),
    ORANGE: (-4, 8),
    NAVY: (4, 6),
    BROWN: (3, -4),
}


def print_sheet(s, name, seed=0):
    """Print the sheet badly, on purpose, into out/<name>.png. With DRAFT=1: flat colors, small and fast."""
    out = Path(os.environ.get("OUT", "out"))
    out.mkdir(parents=True, exist_ok=True)
    if os.environ.get("DRAFT"):
        inks = np.array([hex_color(q) for q in PALETTE] + [[1, 0, 1]] * 241, np.float32)
        flat = inks[s.color] * (1 - s.lines[..., None]) + hex_color(INK) * s.lines[..., None]
        cv2.imwrite(
            str(out / f"{name}_draft.png"),
            (cv2.resize(flat, (1000, 625), interpolation=cv2.INTER_AREA) * 255).astype(np.uint8),
        )
        return
    # the knife wavers: same small wobble for the drawn and the photographed lines
    dx = noise(H, W, 34, 501) * 1.5 + noise(H, W, 9, 502) * 0.75
    dy = noise(H, W, 34, 503) * 1.5 + noise(H, W, 9, 504) * 0.75
    k = cv2.remap(s.lines, X + dx, Y + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    c = cv2.remap(s.color, X + dx, Y + dy, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    k = smoothstep(0.22, 0.74, blur(k, 1.5) + 0.045 * noise(H, W, 5, 505))
    pap = paper(H, W, hex_color("f1e2c1"), amt=0.03)
    o = pap.copy()
    for i in [
        YELLOW, LIGHT_PINK, LIGHT_BLUE, PALE, ORANGE, PINK, GREEN, RED, PURPLE, BLUE, BROWN, DARK_GREEN,
        NAVY, BLACK,
    ]:
        if not (c == i).any():
            continue
        m = blur(cv2.dilate((c == i).astype(np.uint8), np.ones((5, 5))).astype(np.float32), 1.3)
        a, b = SHIFTS.get(i, (0, 0))
        m = cv2.warpAffine(m, np.float32([[1, 0, a], [0, 1, b]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
        g = cv2.resize(noise(H, W // 24 + 8, 3.2, 20 + i + seed), (W, H), interpolation=cv2.INTER_CUBIC)
        ed = blur(m, 9)
        cov = m * np.clip(
            0.93
            + 0.05 * g
            + 0.045 * fbm(H, W, 260, 3, 30 + i + seed)
            + 0.05 * (ed < 0.8)
            - 0.5 * (noise(H, W, 3, 70 + i + seed) > 2.5),
            0,
            1,
        )
        ink = hex_color(PALETTE[i])
        o = o * (1 - cov[..., None]) + cov[..., None] * (
            ink * (0.80 + 0.20 * o / pap.mean((0, 1))) if i not in (BLACK, NAVY) else ink
        )
    kk = k * np.clip(0.97 + 0.02 * noise(H, W, 3, 90) - 0.6 * (noise(H, W, 2.4, 91) > 2.3), 0, 1)
    o = o * (1 - kk[..., None]) + hex_color(INK) * kk[..., None]
    o = o * (0.985 + 0.02 * fbm(H, W, 700, 3, 99))[..., None]
    dither = np.random.default_rng(0).random(o.shape[:2])[..., None] * 0.99
    cv2.imwrite(
        str(out / f"{name}.png"),
        (np.clip(o, 0, 1) * 255 + dither).astype(np.uint8),
        [cv2.IMWRITE_PNG_COMPRESSION, 6],
    )
