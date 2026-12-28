import numpy as np

from _animals import *

s = Sheet(LIGHT_BLUE)
GY = 1880
ground(s, GY, YELLOW)


# --- legs
def cleg(top, knee, foot):
    s.tube([top, knee, foot], [30, 24, 22], PINK, lw=10, cap=False, chunk=8)
    s.ellipse(knee[0], knee[1], 36, 42, 0, PINK, 10)
    x, y = foot
    for dx, dy in [(-90, 16), (130, 34), (150, -6)]:
        s.tube([(x, y - 8), (x + dx * 0.5, y + dy * 0.4), (x + dx, y + dy)], [17, 15, 10], PINK, lw=9)
    s.tube([(x, y - 90), (x, y - 8)], [22, 20], PINK, lw=9, cap=True)


sh(s, 720, 2215, 260, 18)
sh(s, 440, 2145, 200, 15)
cleg((640, 1420), (560, 1760), (440, 2110)) if False else None
cleg((610, 1430), (565, 1770), (450, 2115))
cleg((740, 1430), (730, 1800), (700, 2180))
# --- neck in a bow
NK = lambda p, r, cap=False: s.tube(p, r, CREAM, PALE, lw=12, cap=cap, chunk=6)
cx, cy = 1840, 640
NK(
    [(870, 1200), (1000, 1090), (1010, 930), (1090, 800), (1300, 790), (1500, 860), (1700, 800), (cx, cy)],
    [104, 88, 72, 68, 66, 64, 62, 62],
)
(
    NK(
        [(cx, cy), (1660, 700), (1420, 900), (1180, 960), (1130, 820), (1270, 700), (1560, 620), (cx, cy)],
        [60] * 8,
    )
    if False
    else None
)
(
    NK([(cx, cy + 10), (1700, 330), (1480, 130), (1260, 110), (1210, 270), (1400, 480)], [60] * 6)
    if False
    else None
)
# two loops
NK(
    [(cx, cy), (1960, 440), (2160, 200), (2430, 130), (2570, 270), (2500, 460), (2200, 580), (cx, cy)],
    [60] * 8,
)
NK(
    [(cx, cy), (1720, 440), (1520, 200), (1250, 130), (1110, 270), (1180, 460), (1480, 580), (cx, cy)],
    [60] * 8,
)
# the end that hangs with the head
NK(
    [(cx, cy), (1970, 800), (2180, 890), (2400, 830), (2620, 760), (2800, 800), (2830, 880), (2830, 970)],
    [62, 62, 60, 58, 58, 58, 60],
)
# knot
s.fill(
    [(cx - 88, cy - 100), (cx + 70, cy - 118), (cx + 112, cy + 72), (cx + 20, cy + 120), (cx - 100, cy + 90)],
    CREAM, SAME, 12, 3,
)
s.tone([(cx - 88, cy + 30), (cx + 90, cy + 30), (cx + 80, cy + 90), (cx - 80, cy + 90)], PALE)
for d in (-34, 6, 44):
    s.line([(cx + d - 8, cy - 80), (cx + d + 10, cy), (cx + d - 4, cy + 82)], 5)
# --- body
for i, (a, b) in enumerate([(-10, 0), (-60, 70), (-30, 140)]):
    s.fill(
        [
            (420, 1190 + i * 40), (230, 1200 + b), (90 + a + 40, 1330 + b), (60 - a, 1480 + b),
            (200, 1430 + b), (440, 1390),
        ],
        BLACK if i % 2 == 0 else NAVY,
        SAME, 10, 3,
    )
s.fill(
    [
        (300, 1230), (420, 1080), (640, 1010), (860, 1040), (1010, 1140), (990, 1300), (850, 1440),
        (620, 1490), (400, 1430),
    ],
    CREAM, SAME, 12, 3,
)
s.fill(
    [(880, 1140), (925, 1075), (1000, 1070), (1040, 1105), (1020, 1190), (950, 1260), (900, 1240)],
    CREAM, SAME, 0, 3,
)
s.fill(
    [(800, 1130), (640, 1090), (440, 1140), (230, 1300), (150, 1400), (330, 1400), (560, 1390), (740, 1310)],
    PALE, SAME, 11, 3,
)
for q in [
    [(720, 1180), (560, 1200), (400, 1290)],
    [(720, 1240), (590, 1270), (470, 1340)],
    [(620, 1140), (470, 1180), (330, 1280)],
]:
    s.line(q, 6)
# --- the bundle: knight and horse for delivery
bx, by = 2835, 1230
M = MT(0.40, bx + 10, 1560, 3170, 1250)
strapc = PINK
K = knight()
kk = Y > 1640
K.color[kk] = NOTHING
K.lines[kk] = 0
s.fill(
    [
        (bx - 25, by), (bx - 200, 1420), (bx - 300, 1650), (bx, 1760), (bx + 300, 1650), (bx + 200, 1420),
        (bx + 25, by),
    ],
    LIGHT_PINK, SAME, 11, 1,
)
paste(s, K, M)
s.fill(
    [
        (bx - 318, 1610), (bx - 200, 1660), (bx, 1690), (bx + 200, 1660), (bx + 318, 1610),
        (bx + 310, 1770), (bx + 190, 1890), (bx, 1925), (bx - 190, 1890), (bx - 310, 1770),
    ],
    PINK, SAME, 11, 2,
)
for x, y in [(-210, 1730), (-110, 1790), (0, 1755), (110, 1800), (210, 1730), (-50, 1865), (70, 1868)]:
    s.ellipse(bx + x, y, 17, 17, 0, CREAM, 0)
for q in [
    [(bx - 270, 1680), (bx - 190, 1760), (bx - 160, 1840)],
    [(bx + 270, 1680), (bx + 190, 1760), (bx + 165, 1840)],
]:
    s.line(q, 5)
sh(s, bx, 2160, 300, 22)
# --- crane head, looking down
H_ = tw(1, 2830, 985, 0)
s.fill([(-28, 150), (0, 130), (28, 150), (16, 262), (0, 285), (-14, 262)], YELLOW, H_, 10, 1)
s.line([(0, 160), (0, 268)], 4.5, H_, n=1)
s.fill(
    [(-51, -60), (-52, -20), (-80, 50), (-50, 140), (0, 168), (50, 140), (80, 50), (52, -20), (51, -60)],
    CREAM, H_, 0, 3,
)
q = H_(
    smooth(
        [(-60, -40), (-62, -10), (-84, 50), (-50, 140), (0, 168), (50, 140), (84, 50), (62, -10), (60, -40)],
        False,
        3,
    )
)
s.stroke(q, 12)
s.fill([(-60, 96), (0, 80), (60, 96), (34, 146), (0, 162), (-34, 146)], RED, H_, 8, 3)
for sg in (-1, 1):
    arc_line(s, 2830 + sg * 46, 1020, 25, 17, 10, 170, 8)
# ears of the bundle, knotted on the beak
for sg in (-1, 1):
    s.fill(
        [
            (bx, by + 8), (bx + sg * 60, by - 60), (bx + sg * 135, by - 70), (bx + sg * 110, by + 10),
            (bx + sg * 40, by + 32),
        ],
        PINK, SAME, 10, 2,
    )
s.ellipse(bx, by + 8, 36, 32, 0, PINK, 10)
# --- princess, arms ready
MP = MT(0.66, 3370, 2205, 640, 2370, True)
sh(s, 3400, 2212, 290, 20)
paste(s, princess(), MP)
# --- nest with the dragon chick
nx, ny = 1660, 2130
sh(s, nx + 10, 2262, 430, 28)
s.ellipse(nx - 215, ny - 55, 118, 150, -12, CREAM, 11)
sleeping_face(s, nx - 215, ny - 85, 105, 0.6, mouth="smile")
s.tube(
    [(nx + 30, ny + 80), (nx + 60, ny - 60), (nx + 30, ny - 190), (nx + 75, ny - 330)],
    [92, 84, 76, 74], GREEN, DARK_GREEN,
    scales=34,
    lw=11,
    cap=False,
)
dragon_head(s, tw(0.44, nx - 60, ny - 300, -62), 0.62)
s.ellipse(nx + 255, ny - 35, 105, 130, 14, LIGHT_PINK, 11)
for x, y in [(225, -90), (290, -60), (250, -20)]:
    s.ellipse(nx + x, ny + y, 15, 15, 0, PINK, 0)
s.fill(
    [
        (nx - 430, ny - 30), (nx - 250, ny + 18), (nx, ny + 30), (nx + 250, ny + 18), (nx + 430, ny - 30),
        (nx + 360, ny + 90), (nx + 200, ny + 135), (nx, ny + 145), (nx - 200, ny + 135),
        (nx - 360, ny + 90),
    ],
    ORANGE, SAME, 11, 2,
)
r = np.random.default_rng(3)
for i in range(26):
    a = r.uniform(-1, 1)
    y = ny + 45 + r.uniform(0, 70) * (1 - 0.4 * abs(a))
    x = nx + a * 330
    L = r.uniform(60, 120)
    g = r.uniform(-28, 28)
    s.line([(x - L * 0.6, y + g * 0.5), (x, y), (x + L * 0.6, y - g * 0.5)], 5)
for x0, y0, x1, y1 in [
    (-400, -20, -500, -75), (-370, 40, -480, 40), (400, -20, 500, -60), (360, 60, 470, 70),
]:
    s.line([(nx + x0, ny + y0), (nx + x1, ny + y1)], 9, n=1)
print_sheet(s, "17b_knotted_crane", seed=18)
