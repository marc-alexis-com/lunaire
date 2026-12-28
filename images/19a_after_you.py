import numpy as np

from lunaire import *

S0 = Sheet(LIGHT_BLUE)
GY = 1850
SY = 1960
S0.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], LIGHT_PINK, SAME, 11, 0)
s = Sheet(NOTHING)
P = lambda p, c, lw=10: s.fill(p, c, SAME, lw, 0)
x0, x1, yt = 1990, 2500, 900  # the opening
# shadow of the frame, then the frame itself
s.ellipse(2260, SY + 6, 420, 24, 0, BROWN, 0)
P([(x0 - 80, yt - 90), (x1 + 80, yt - 90), (x1 + 80, SY + 14), (x0 - 80, SY + 14)], RED, 12)
P([(x0 - 120, yt - 140), (x1 + 120, yt - 140), (x1 + 95, yt - 78), (x0 - 95, yt - 78)], RED, 12)
s.line([(x0 - 40, yt - 20), (x0 - 40, SY - 10)], 5, n=0)
s.line([(x1 + 40, yt - 20), (x1 + 40, SY - 10)], 5, n=0)
op = np.array([(x0, yt), (x1, yt), (x1, SY + 14), (x0, SY + 14)], float)
P(op, NAVY, 11)
for x, y, r in [(2075, 985, 12), (2130, 1130, 8), (2060, 1290, 9)]:
    s.ellipse(x, y, r, r, 0, CREAM, 0)
# the tail: down out of the dark, over the sill, away to the right
ins = s.mask(op)
s.clip = np.maximum(ins, ((Y > SY + 14) | (X > x1 + 86)).astype(np.float32))
s.clip = None
s.ellipse(2790, 2268, 640, 34, 0, BROWN, 0)
s.clip = np.maximum(ins, ((Y > SY + 14) | (X > x1 + 86)).astype(np.float32))
sp = [
    (3330, 1500), (3240, 1440), (3140, 1500), (3150, 1650), (3290, 1760), (3400, 1900), (3330, 2090),
    (3080, 2150), (2780, 2120), (2480, 2130), (2290, 2040), (2235, 1850), (2265, 1640), (2345, 1430),
    (2385, 1200), (2370, 950), (2370, 700),
]
s.tube(
    sp, [10, 20, 30, 42, 56, 70, 84, 98, 112, 128, 146, 166, 180, 184, 186, 188, 190], GREEN, DARK_GREEN,
    belly=YELLOW,
    rings=56,
    scales=60,
    lw=11,
    ringw=4.6,
    side=1,
    cap=False,
)
s.clip = ((X > 3050) & (Y < 1640)).astype(np.float32)
s.ellipse(3331, 1501, 13, 13, 0, DARK_GREEN, 11)
s.tube(
    sp, [10, 20, 30, 42, 56, 70, 84, 98, 112, 128, 146, 166, 180, 184, 186, 188, 190], GREEN, DARK_GREEN,
    belly=YELLOW,
    rings=0,
    scales=0,
    lw=11,
    ringw=4.6,
    side=1,
    cap=False,
)
s.clip = None
# the open leaf, swung towards us
L = [(x0 - 66, yt), (1590, yt - 110), (1590, SY + 130), (x0 - 66, SY + 14)]
s.fill([(1600, SY + 120), (1990, SY + 10), (2010, SY + 34), (1640, SY + 160)], BROWN, SAME, 0, 0)
P(L, RED, 12)
P([(1590, yt - 110), (1562, yt - 104), (1562, SY + 122), (1590, SY + 130)], ORANGE, 10)


def q(u, v):
    a = np.array(L[1]) * (1 - u) + np.array(L[0]) * u
    b = np.array(L[2]) * (1 - u) + np.array(L[3]) * u
    return tuple(a * (1 - v) + b * v)


for v0, v1 in [(0.08, 0.42), (0.56, 0.92)]:
    P([q(0.2, v0), q(0.82, v0), q(0.82, v1), q(0.2, v1)], PINK, 8)
for v in (0.14, 0.84):
    P([q(0.95, v), q(1.02, v), q(1.02, v + 0.05), q(0.95, v + 0.05)], YELLOW, 7)
# knob, in her hand
MP = place(0.80, 1430, 2130, 0, 560, 2360)
h = apply(MP, [(742, 1590)])[0]
print("hand", h)
s.ellipse(h[0] + 34, h[1] + 2, 34, 34, 0, YELLOW, 9)
s.ellipse(1400, 2134, 340, 22, 0, BROWN, 0)
paste(s, princess(True), MP)
S0.ellipse(0, 0, 1, 1, 0, LIGHT_BLUE, 0)
paste(S0, s, place(0.84, 2620, 2150, 0, 2260, 2200))
s = S0
for k in SHIFTS:
    SHIFTS[k] = (SHIFTS[k][0] * 0.7, SHIFTS[k][1] * 0.7)
print_sheet(s, "19a_after_you", seed=3)
