import numpy as np

from _weather import *

s = Sheet(PURPLE)
GY = 1840
ground(s, GY, YELLOW)


def leg(top, wd, knees, foot, c=CREAM, c2=PALE):
    q = smooth(np.array([top] + knees + [foot], float), False, 3)
    q, t = resample(q, 10.0)
    rr = wd * (0.46 + 0.54 * np.exp(-t * 4))
    for k_ in knees:
        i = int(np.argmin(np.hypot(*(q - np.array(k_)).T)))
        rr = rr + wd * 0.16 * np.exp(-(((np.arange(len(q)) - i) * 10 / 50.0) ** 2))
    dd = np.gradient(q, axis=0)
    dd /= np.hypot(dd[:, 0], dd[:, 1])[:, None]
    nn = np.stack([-dd[:, 1], dd[:, 0]], 1)
    A, B = q + nn * rr[:, None], q - nn * rr[:, None]
    s.ink(s.mask(np.vstack([A, B[::-1]])), c)
    s.color[s.mask(np.vstack([q + nn * rr[:, None] * 0.3, A[::-1]])) > 0.5] = c2
    s.stroke(A, 11)
    s.stroke(B, 11)
    x, y = foot
    s.fill(
        [
            (x - 44, y - 60), (x + 44, y - 60), (x + 66, y + 14), (x + 60, y + 28), (x - 72, y + 28),
            (x - 66, y + 8),
        ],
        BLUE, SAME, 10, 1,
    )
    s.line([(x + 4, y - 20), (x + 6, y + 24)], 6)


cx, cy = 2330, 800
FT = [(1760, 1950), (2830, 1960), (1570, 2060), (3040, 2110)]
for x, y in FT:
    s.ellipse(x + 10, y + 30, 150, 20, 0, BROWN, 0)
for (x, y), tx in zip(FT[:2], (1800, 2800)):
    leg((tx, 1100), 92, [(x + (14), 1560)], (x, y), PALE, PALE)
# lightning for a tail
s.fill(
    [
        (1700, 700), (1560, 560), (1420, 640), (1330, 480), (1190, 560), (1050, 330), (1160, 430),
        (1200, 400), (1330, 370), (1420, 520), (1540, 440), (1760, 600),
    ],
    YELLOW, SAME, 11, 0,
)
# udder
U = [
    (x + 130, y)
    for x, y in [
        (1950, 1130), (1955, 1290), (2010, 1375), (2150, 1395), (2290, 1390), (2400, 1350), (2440, 1270),
        (2440, 1130),
    ]
]
teats = [(2290, 1385), (2410, 1380), (2515, 1335)]
bx, by = 2290, 2090
s.ellipse(bx + 10, by + 10, 190, 24, 0, BROWN, 0)
s.ellipse(bx, by - 230, 150, 38, 0, BROWN, 10)
s.ellipse(bx, by - 222, 132, 28, 0, LIGHT_BLUE, 6)
s.fill(
    [(2150, 1540), (2174, 1540), (2240, 1690), (2285, 1868), (2235, 1868), (2205, 1700)],
    LIGHT_BLUE, SAME, 8, 2,
)
s.line([(2170, 1570), (2222, 1700), (2258, 1850)], 4, c=CREAM)
q = [(bx + 150 * np.cos(t), by - 230 + 38 * np.sin(t)) for t in np.linspace(np.pi, 0, 30)]
s.fill(
    np.array(q + [(bx + 118 * np.cos(t), by - 8 + 28 * np.sin(t)) for t in np.linspace(0, np.pi, 30)]),
    RED, SAME, 11, 0,
)
for d, h in [(-160, 26), (-60, 24)]:
    w = 150 - 32 * (230 + d) / 222.0
    s.line(
        [(bx + w * np.cos(t), by + d + h + 34 * np.sin(t) - 26) for t in np.linspace(np.pi, 0, 20)],
        11,
        c=CREAM,
    )
for x, y, r in [(2130, 1800, 16), (2370, 1770, 18), (2330, 1690, 12)]:
    drop(s, x, y, r)
s.fill(
    [(2110, 1320), (2116, 1440), (2136, 1545), (2160, 1562), (2186, 1545), (2196, 1440), (2200, 1320)],
    PINK, SAME, 10, 2,
)
for x, y in teats:
    s.fill(
        [
            (x - 38, y - 30), (x - 32, y + 70), (x - 22, y + 104), (x + 22, y + 104), (x + 32, y + 70),
            (x + 38, y - 30),
        ],
        PINK, SAME, 10, 2,
    )
s.fill(U, LIGHT_PINK, SAME, 11, 3)
for (x, y), tx in zip(FT[2:], (1640, 2960)):
    leg((tx, 960 if tx < 2000 else 1120), 98, [(x - 10, 1620)], (x, y))
# the cloud
cs = [
    (1700, 860, 230), (1790, 640, 240), (2050, 500, 280), (2380, 460, 290), (2700, 520, 270),
    (2900, 720, 260), (2870, 930, 250), (2600, 1010, 250), (2280, 1040, 240), (1960, 1020, 250),
    (2200, 760, 420), (2560, 760, 380),
]
cloud(s, cs)
s.clip = cloud(Sheet(NOTHING), [(x, y, r - 7) for x, y, r in cs])
for q in [
    [(1840, 560), (2010, 470), (2160, 560), (2130, 720), (1980, 800), (1830, 740)],
    [(2380, 840), (2560, 800), (2680, 900), (2600, 1040), (2440, 1060), (2330, 960)],
    [(2380, 130), (2560, 120), (2650, 280), (2560, 400), (2400, 360), (2320, 250)],
    [(1420, 850), (1560, 830), (1640, 930), (1590, 1080), (1450, 1120)],
]:
    s.fill(q, LIGHT_BLUE, SAME, 9, 3)
s.clip = None
curl(s, 1700, 900, 95, 1)
curl(s, 2240, 980, 80, -1)
curl(s, 2280, 600, 85, -1)
# head : moon horns, ears, calm face
hx, hy = 3180, 640
s.fill(
    [
        (hx - 210, hy - 150), (hx - 250, hy - 330), (hx - 170, hy - 470), (hx - 172, hy - 340),
        (hx - 90, hy - 230), (hx, hy - 205), (hx + 90, hy - 230), (hx + 172, hy - 340),
        (hx + 170, hy - 470), (hx + 250, hy - 330), (hx + 210, hy - 150), (hx, hy - 90),
    ],
    YELLOW, SAME, 11, 2,
)
for g in (-1, 1):
    s.fill(
        [
            (hx + g * 200, hy - 90), (hx + g * 330, hy - 170), (hx + g * 430, hy - 110),
            (hx + g * 380, hy - 10), (hx + g * 220, hy + 10),
        ],
        CREAM, SAME, 11, 2,
    )
    s.fill(
        [(hx + g * 250, hy - 70), (hx + g * 330, hy - 120), (hx + g * 385, hy - 90), (hx + g * 340, hy - 35)],
        LIGHT_PINK, SAME, 7, 2,
    )
cloud(
    s,
    [
        (hx - 150, hy - 90, 130), (hx, hy - 150, 140), (hx + 150, hy - 90, 130), (hx - 150, hy + 80, 120),
        (hx + 150, hy + 80, 120), (hx, hy, 190),
    ],
)
s.fill(
    [
        (hx - 150, hy + 110), (hx - 230, hy + 200), (hx - 170, hy + 310), (hx, hy + 340),
        (hx + 170, hy + 310), (hx + 230, hy + 200), (hx + 150, hy + 110), (hx, hy + 85),
    ],
    LIGHT_PINK, SAME, 11, 3,
)
for g in (-1, 1):
    s.ellipse(hx + g * 75, hy + 190, 22, 30, g * 20, BLACK, 0)
    arc_line(s, hx + g * 120, hy - 20, 62, 40, 12, 168, 9)
    for a in (35, 62, 90, 118, 145):
        t = np.radians(a)
        p = np.array([hx + g * 120 + 62 * np.cos(t), hy - 20 + 40 * np.sin(t)])
        s.line([p, p + np.array([np.cos(t) * 18, 20])], 5, n=0)
arc_line(s, hx, hy + 240, 70, 34, 20, 160, 8)
# bell
s.line([(3000, 900), (3080, 1010), (3180, 1030), (3290, 1000)], 26, c=RED) if False else None
# princess milks
sc = 0.90
MP = place(sc, 2160 - (728 - 600) * sc, 0, 0, 600, 0)
MP[1, 2] = 1478 - 1585 * sc
P_ = princess(True)
yb = apply(MP, [(600, 2360)])[0]
print(yb)
s.ellipse(yb[0] - 110, yb[1] + 10, 400, 26, 0, BROWN, 0)
paste(s, P_, MP)
# the cat of the house
MD = place(0.44, 700, 2130, 0, 1450, 2240)
s.ellipse(690, 2142, 390, 22, 0, BROWN, 0)
n = apply(MD, [(1640, 2215)])[0]
s.ellipse(n[0] + 60, n[1] + 10, 190, 40, 0, CREAM, 10)
s.ellipse(n[0] + 60, n[1] + 4, 150, 25, 0, LIGHT_BLUE, 6)
paste(s, dragon(), MD, kw=3)
print_sheet(s, "11c_cloud_cow", seed=9)
