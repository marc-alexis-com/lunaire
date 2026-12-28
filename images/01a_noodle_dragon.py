import numpy as np

from _food import *

s = Sheet(RED)
GY = 1800
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
# fried egg for a sun
ex, ey = 930, 430
s.fill(
    [
        (ex + x, ey + y)
        for x, y in [
            (-390, -20), (-330, -190), (-150, -210), (-40, -300), (140, -250), (230, -150), (390, -110),
            (410, 60), (270, 130), (200, 250), (20, 210), (-120, 270), (-270, 190), (-300, 90),
        ]
    ],
    CREAM, SAME, 12, 3,
)
s.ellipse(ex, ey - 15, 168, 168, 0, YELLOW, 11)
sleeping_face(s, ex, ey - 10, 150, 0.75, mouth="smile")
# the bowl, back half
bx, by, rx, ry = 2560, 1330, 930, 150
shadow(s, bx + 30, 2160, 760, 0.07)
s.ellipse(bx, by, rx, ry, 0, CREAM, 12)
s.ellipse(bx, by + 14, rx - 50, ry - 34, 0, ORANGE, 8)
K = dict(shade=DARK_GREEN, belly=YELLOW, rings=48, scales=52, lw=10, ringw=4.0)
# chopsticks from the sky
bar(s, (3560, -260), (1950, 585), 44, 20, YELLOW, 11)
tail = [
    (2700, 1620), (2860, 1260), (3040, 1130), (3300, 1120), (3530, 1290), (3580, 1550), (3490, 1800),
    (3560, 2010), (3700, 2050), (3760, 1940),
]
tr = [100, 102, 100, 92, 78, 60, 42, 26, 8]
R_ = 112
s.tube(
    [
        (1750, 1420), (1800, 1230), (2050, 1160), (2350, 1200), (2650, 1240), (2950, 1220), (3200, 1250),
        (3330, 1420),
    ],
    [R_] * 6,
    GREEN,
    side=-1,
    **K
)
s.tube(tail, tr, GREEN, side=-1, **K)
s.tube(
    [(3150, 1480), (3120, 1200), (2900, 1060), (2620, 1110), (2350, 1230), (2180, 1330), (2100, 1520)],
    [R_] * 6,
    GREEN,
    side=1,
    **K
)
s.tube(
    [
        (2020, 1500), (2120, 1230), (2400, 1110), (2640, 1010), (2700, 760), (2620, 450), (2420, 260),
        (2180, 290), (2050, 480), (2010, 720), (1890, 880), (1720, 900),
    ],
    [R_] * 8 + [108, 104, 104],
    GREEN,
    side=-1,
    **K
)
bar(s, (3900, -120), (1935, 599), 46, 20, YELLOW, 11)
for a_, b_ in [((3900, -120), (1935, 599))]:
    a_, b_ = A(a_, float), A(b_, float)
    for t in (0.66, 0.69, 0.72):
        w = 46 - 26 * t
        v = (b_ - a_) / np.hypot(*(b_ - a_))
        n = A([-v[1], v[0]])
        p = a_ + (b_ - a_) * (0.45 + (t - 0.66))
        s.fill([p - n * w, p + n * w, p + n * w + v * 32, p - n * w + v * 32], BLUE, SAME, 7, 0)
# the bowl, front
fr = el(bx, by, rx, ry, 180, 0, 80)
body = np.vstack(
    [
        fr,
        [
            (bx + rx - 20, by + 170), (bx + rx - 150, by + 430), (bx + rx - 420, by + 640),
            (bx + 380, by + 720), (bx - 380, by + 720), (bx - rx + 420, by + 640),
            (bx - rx + 150, by + 430), (bx - rx + 20, by + 170),
        ],
    ]
)
bot = smooth(
    [
        (bx + rx, by), (bx + rx - 10, by + 200), (bx + rx - 170, by + 480), (bx + rx - 470, by + 690),
        (bx - rx + 470, by + 690), (bx - rx + 170, by + 480), (bx - rx + 10, by + 200), (bx - rx, by),
    ],
    False,
    3,
)
s.fill(
    [(bx - 370, by + 660), (bx + 370, by + 660), (bx + 330, by + 835), (bx - 330, by + 835)],
    BLUE, SAME, 11, 0,
)
body = np.vstack([fr, bot])
bm = s.mask(body)
s.ink(bm, CREAM)
old = s.clip
s.clip = bm
for dy, w, c in [(95, 20, BLUE), (150, 8, BLUE)]:
    s.line(el(bx, by + dy, rx + 30, ry + 10, 182, -2, 60), w, c=c, n=0)
for i, x in enumerate(range(bx - 900, bx + 901, 150)):  # wave scales, blue on cream
    u = (x - bx) / rx
    yy = by + 400 + 150 * np.sqrt(max(0, 1 - u * u)) - 20
    for r_, c in [(105, BLUE), (76, CREAM), (48, BLUE), (22, CREAM)]:
        s.ellipse(x, yy, r_ * (1 - 0.35 * abs(u)), r_, 0, c, 6)
s.ink(
    s.mask(
        np.vstack(
            [
                el(bx, by + 420, rx + 30, ry + 10, 182, -2, 60),
                [(bx + rx + 90, by + 900), (bx - rx - 90, by + 900)],
            ]
        )
    ),
    BLUE,
)
s.line(el(bx, by + 420, rx + 30, ry + 10, 182, -2, 60), 6, n=0)
s.clip = old
s.stroke(fr, 12)
s.stroke(bot, 12)
s.clip = ((Y > by - 10) & (bm < 0.5) | ((X > 3330) & (Y > 1290))).astype(np.float32)
s.tube(tail, tr, GREEN, side=-1, **K)
s.clip = None
# head
H_ = headT(0.80, 1830, 900, 8, True, (150, 250))
crest(s, H_)
dragon_head(s, H_, 1.05)
# princess with her own little bowl
P_ = princess()
MP = place(0.92, 560, 2210, 0, 560, 2360)
shadow(s, 520, 2215, 400, 0.06)
paste(s, P_, MP)
h = apply(MP, [(735, 1562)])[0]
cx, cy = h + [62, -62]
s.ellipse(cx, cy - 62, 120, 24, 0, ORANGE, 9)
fb = np.vstack(
    [
        el(cx, cy - 62, 120, 24, 180, 0, 30),
        smooth(
            [
                (cx + 120, cy - 62), (cx + 105, cy + 10), (cx + 45, cy + 62), (cx - 45, cy + 62),
                (cx - 105, cy + 10), (cx - 120, cy - 62),
            ],
            False,
            3,
        ),
    ]
)
s.fill(fb, CREAM, SAME, 9, 0)
s.line([(cx - 104, cy - 20), (cx, cy + 4), (cx + 104, cy - 20)], 8, c=BLUE)
f = lambda p: apply(MP, A(p, float))
s.fill(f([(700, 1575), (745, 1580), (800, 1572), (806, 1586), (752, 1600), (712, 1600)]), CREAM, SAME, 6, 2)
print_sheet(s, "01a_noodle_dragon", seed=3)
