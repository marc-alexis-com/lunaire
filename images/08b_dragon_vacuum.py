import numpy as np

from _machines import *

s = Sheet(RED)
GY = 1880
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
rng = np.random.default_rng(4)


def star(x, y, r, a=0):
    t = np.radians(a) + np.arange(10) * np.pi / 5
    rr = np.where(np.arange(10) % 2, r * 0.45, r)
    s.fill(np.stack([x + rr * np.sin(t), y - rr * np.cos(t)], 1), YELLOW, SAME, 8, 0)


# head, turned so that the mouth faces the moon
HS = 0.92
T = rotT(HS, 2130, 560, -38, 250, 330)
# the moon goes in, stretched
mth = T([(560, 560)])[0]
cx, cy, r = 3170, 800, 400
an = np.radians(np.linspace(-122, 122, 60))
arc = np.stack([cx + r * np.cos(an), cy + r * np.sin(an)], 1)
A, B = arc[0], arc[-1]


def bz(P, sg):
    ta = np.array([np.sin(an[-1]), -np.cos(an[-1]) * 1.0]) * [-1, 1]
    ta = np.array([-abs(np.sin(an[-1])), -sg * abs(np.cos(an[-1]))])
    E = mth + [0, sg * 42]
    u = np.linspace(0, 1, 30)[1:, None]
    c1 = P + ta * 230
    c2 = E + np.array([260, sg * 45])
    return (1 - u) ** 3 * P + 3 * u * (1 - u) ** 2 * c1 + 3 * u * u * (1 - u) * c2 + u**3 * E


top = bz(A, -1)
bot = bz(B, 1)
# tangent leaves the circle towards the mouth on both sides
MOON = np.vstack([arc, np.array(bot), np.array(top)[::-1]])
# canister dragon: tail is the cord
s.ellipse(760, 2160, 640, 34, 0, BROWN, 0)
s.tube(
    [
        (420, 1800), (250, 1640), (130, 1420), (210, 1240), (370, 1270), (360, 1420), (200, 1480),
        (80, 1600), (90, 1800), (170, 1960), (330, 2210), (520, 2290), (760, 2300), (1000, 2290),
    ],
    [80, 58, 40, 30, 24, 20, 17, 15, 14, 14, 14], GREEN, DARK_GREEN,
    rings=40,
    lw=10,
)
s.fill([(990, 2250), (1090, 2250), (1130, 2290), (1090, 2335), (990, 2335)], CREAM, SAME, 10, 1)
for y in (2272, 2312):
    s.fill([(1118, y - 8), (1185, y - 8), (1185, y + 8), (1118, y + 8)], LIGHT_BLUE, SAME, 7, 0)
body = [
    (260, 1800), (300, 1560), (480, 1420), (760, 1380), (1040, 1430), (1230, 1580), (1270, 1800),
    (1200, 2000), (980, 2070), (560, 2070), (330, 2000),
]
s.fill(body, GREEN, SAME, 12, 3)
m = s.mask(smooth(body, True, 3))
s.clip = m
s.tone([(200, 1840), (1300, 1840), (1300, 2100), (200, 2100)], DARK_GREEN, SAME, 0)
for j, y in enumerate(range(1400, 1850, 56)):
    for x in range(200 + 48 * (j % 2), 1350, 96):
        t = np.linspace(0, np.pi, 16)
        s.stroke(np.stack([x + 45 * np.cos(t), y + 45 * np.sin(t)], 1), 5)
s.fill([(180, 1850), (1350, 1850), (1350, 1925), (180, 1925)], YELLOW, SAME, 10, 0)
s.clip = None
s.stroke(smooth(body, True, 3), 12, True)
for x in (480, 1030):
    s.ellipse(x, 2050, 125, 125, 0, RED, 12)
    s.ellipse(x, 2050, 48, 48, 0, YELLOW, 10)
left_wing(s, scale_and_move(0.62, 20, 760), 13)
# hose
sp = [
    (1150, 1640), (1330, 1660), (1480, 1500), (1440, 1230), (1250, 950), (1210, 620), (1400, 360),
    (1680, 330), (1900, 450),
    tuple(T([(250, 330)])[0]),
]
MP = place(0.92, 1830, 2290, 0, 560, 2390)
s.ellipse(1120 + 680, 2292, 380, 24, 0, BROWN, 0)
h = apply(MP, [(700, 1580)])[0]
print(h)
sp = [
    (1130, 1700), (1290, 1690), (1500, 1560), (1740, 1590),
    (h[0] + 20, h[1] + 62),
    (2290, 1560), (2420, 1370), (2330, 1130), (2060, 980), (1900, 760),
    tuple(T([(250, 330)])[0]),
]
s.tube(
    sp, [105, 92, 84, 78, 72, 72, 80, 92, 108, 125, 140], GREEN,
    shade=DARK_GREEN,
    belly=YELLOW,
    rings=60,
    scales=60,
    lw=11,
    ringw=4.5,
    side=-1,
)
s.fill([(1130, 1580), (1200, 1580), (1215, 1700), (1200, 1815), (1130, 1815)], YELLOW, SAME, 11, 1)
for q in [
    [(190, 190), (80, 90), (-20, 130), (-110, 60), (30, -10), (170, 60)],
    [(150, 330), (30, 290), (-60, 380), (-170, 350), (-40, 240), (110, 230)],
]:
    q = T(q)
    s.fill(q, YELLOW, SAME, 11, 2)
paste(s, princess(), MP)
dragon_head(s, T, 1.2, tongue=False, whisk=True)
s.fill(MOON, CREAM, SAME, 12, 1)
for x, y, a, b in [
    (3420, 600, 60, 42), (3480, 930, 36, 50), (3250, 1110, 58, 34), (3130, 480, 34, 24),
    (2820, 770, 34, 20),
]:
    s.ellipse(x, y, a, b, 15, PALE, 6)
sleeping_face(s, cx + 20, cy, 330, 1.15, mouth="o")
f = lambda p: s.fill(p, CREAM, T, 9, 2)
f([(478, 705), (520, 680), (490, 610), (535, 650), (545, 715), (515, 752)])
f([(515, 295), (560, 290), (588, 370), (572, 440), (548, 380)])
for a in [(2660, 330, 42, 10), (3120, 200, 56, -15), (3560, 300, 40, 20), (2720, 1290, 46, 25)]:
    star(*a)
# hand closes over the hose
hx, hy = h
# horse and knight, next
MK = place(0.30, 3180, 1560, 24, 3200, 1400)
paste(s, knight(), MK, kw=3)
soft()
print_sheet(s, "08b_dragon_vacuum", seed=4)
