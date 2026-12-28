import numpy as np

from _weather import *

s = Sheet(YELLOW)
GY = 1890
ground(s, GY, RED)
K = knight()


def horse(x, y, sc, r, mir=False):
    M, _ = rot(sc, x, y, r, *KC, mir)
    paste(s, K, M, kw=5 if sc < 0.3 else 3)
    return M


# half out of the cloud
horse(1690, 350, 0.33, 100)
horse(3390, 300, 0.34, -75, True)
# the cloud they fall from
rg = np.random.default_rng(3)
xs = [-60, 260, 620, 960, 1330, 1720, 2120, 2520, 2880, 3240, 3560, 3880]
rs = [230, 270, 210, 250, 220, 300, 330, 290, 220, 260, 210, 260]
cloud(
    s,
    [(x, -10 + (0 if i % 2 else 24), r) for i, (x, r) in enumerate(zip(xs, rs))],
    polys=[[(-60, -60), (3900, -60), (3900, 130), (-60, 130)]],
)
sleeping_face(s, 2120, 110, 250, 1.1, mouth="o")
for x, y, r, f in [(640, 100, 70, 1), (3240, 130, 80, -1), (1290, 110, 60, -1)]:
    curl(s, x, y, r, f)
# falling
for a in [
    (215, 1330, 0.24, -35), (1960, 830, 0.33, 28), (2560, 900, 0.36, -120, True),
    (1900, 1440, 0.27, 160, True),
]:
    horse(*a)
# dragon catches one on its tongue
s.tube(
    [(3130, 2600), (3120, 2330), (3230, 2130), (3420, 2000), (3540, 1850), (3540, 1680), (3470, 1560)],
    [180, 170, 155, 142, 132, 122, 112],
    GREEN,
    shade=DARK_GREEN,
    belly=YELLOW,
    rings=60,
    scales=62,
    lw=11,
    ringw=5,
    side=-1,
)
hr = np.radians(-88)
R_ = np.array([[np.cos(hr), np.sin(hr)], [-np.sin(hr), np.cos(hr)]])
HT = lambda p: ((np.asarray(p, float) - [250, 300]) @ R_ * 0.68) * [-1, 1] + [3450, 1500]
dragon_head(s, HT, 1.05)
horse(3130, 800, 0.26, 200)
# head first into a puddle
s.ellipse(2520, 2150, 330, 62, 0, LIGHT_BLUE, 11)
s.ellipse(2520, 2154, 215, 34, 0, CREAM, 5)
s.ellipse(2520, 2154, 195, 27, 0, LIGHT_BLUE, 0)
s.clip = None
M = place(0.40, 2520, 2150, 10, 3230, 1180, -1)
o = Sheet(NOTHING)
paste(o, K, M, kw=3)
cut = Y > 2150 + 34 * np.sqrt(np.clip(1 - ((X - 2520) / 215) ** 2, 0, 1))
o.color[cut] = NOTHING
o.lines[cut] = 0
paste(s, o, np.float32([[1, 0, 0], [0, 1, 0]]))
for x, y, r in [(2190, 2020, 22), (2860, 2010, 26), (2790, 1910, 16)]:
    drop(s, x, y, r)
# princess and umbrella
P_ = princess(True)
MP = place(0.86, 900, 2200, 0, 600, 2360)
s.ellipse(790, 2212, 390, 26, 0, BROWN, 0)
px = apply(MP, [(716, 1590)])[0][0]
hy = apply(MP, [(716, 1590)])[0][1]
top = 690
rim = 1010
s.tube(
    [
        (px, top - 60), (px, 1200), (px, hy + 110), (px + 20, hy + 175), (px + 75, hy + 180),
        (px + 92, hy + 130),
    ],
    [11] * 6,
    BROWN,
    None,
    lw=9,
)
paste(s, P_, MP)
hw = 660
t = np.linspace(np.pi, 0, 60)
arc = np.stack([px + hw * np.cos(t), rim - (rim - top) * np.sin(t) ** 0.85], 1)


def ribx(u, y):
    return px + hw * u


us = [-1, -0.62, -0.22, 0.22, 0.62, 1]
bot = []
for a, b in zip(us[:-1], us[1:]):
    v = np.linspace(0, 1, 16)
    bot.append(
        np.stack(
            [px + hw * (a + (b - a) * v), rim - 46 * np.sin(np.pi * v) + 18 * (1 - abs(a + (b - a) * v))], 1
        )
    )
s.fill(np.vstack([arc] + [q for q in bot[::-1] for q in [q[::-1]]]), CREAM, SAME, 0, 0)


def rib(u):
    v = np.linspace(0, 1, 24)
    return np.stack(
        [
            px + hw * u * np.sin(v * np.pi / 2),
            rim + 18 * (1 - abs(u)) - (rim + 18 * (1 - abs(u)) - top) * np.cos(v * np.pi / 2) ** 0.9,
        ],
        1,
    )


for i in range(5):
    q = np.vstack([rib(us[i]), bot[i], rib(us[i + 1])[::-1]])
    s.fill(q, [PURPLE, CREAM, PURPLE, CREAM, PURPLE][i], SAME, 9, 0)
s.stroke(arc, 12)
s.fill([(px - 12, top), (px - 8, top - 62), (px + 8, top - 62), (px + 12, top)], BROWN, SAME, 8, 1)
# one that landed well
M = place(0.20, px + 190, top + 38, 8, 3480, 2195)
paste(s, K, M, kw=5)
print_sheet(s, "11a_raining_horses", seed=3)
