import numpy as np

from _machines import *

s = Sheet(RED)
GY = 1900
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
cx, cy, R1, R2 = 1980, 1480, 690, 600
BY = 250
SX, MX = 640, 3270


def pulley(x, y, r):
    s.ellipse(x, y, r, r, 0, CREAM, 11)
    s.ellipse(x, y, r * 0.35, r * 0.35, 0, BLACK, 0)


def rope(p, w=11):
    s.fill(
        [(p[0][0] - w, p[0][1]), (p[0][0] + w, p[0][1]), (p[1][0] + w, p[1][1]), (p[1][0] - w, p[1][1])],
        CREAM, SAME, 8, 0,
    )


# mast and beam
s.ellipse(cx, 2262, 620, 34, 0, BROWN, 0)


def beam(p, q, w, c=BLUE):
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p) / np.hypot(*(q - p))
    n = np.array([-d[1], d[0]]) * w
    s.fill([p - n, q - n, q + n, p + n], c, SAME, 11, 0)


beam((cx, 2200), (cx, BY), 58)
for sg in (-1, 1):
    beam((cx + sg * 40, 760), (cx + sg * 620, BY + 20), 32)
rope([(SX, BY), (SX, 560)])
rope([(MX, BY), (MX, 1560)])
beam((SX - 60, BY), (MX + 60, BY), 52)
for x in (SX, MX):
    pulley(x, BY + 10, 92)
for sg in (-1, 1):
    rope([(cx + sg * 88, BY), (cx + sg * 88, cy)], 9)
pulley(cx, BY, 105)
# sun
t = np.arange(32) * np.pi / 16
rr = np.where(np.arange(32) % 2, 345, 455)
SY = 960
s.fill(np.stack([SX + rr * np.cos(t), SY + rr * np.sin(t)], 1), ORANGE, SAME, 11, 0)
s.ellipse(SX, SY, 335, 335, 0, YELLOW, 12)
sleeping_face(s, SX, SY, 325, 1.1, mouth="smile")
s.ellipse(SX, SY - 455, 38, 38, 0, CREAM, 10)
s.ellipse(SX - 20, 2150, 310, 58, 0, BLACK, 10)
# moon sinking in its hole
MY = 1890
s.ellipse(MX, 2130, 400, 75, 0, BLACK, 10)
s.clip = ((Y < 2130) | (((X - MX) / 394) ** 2 + ((Y - 2130) / 70) ** 2 < 1)).astype(np.float32)
moon(s, MX, MY, 330, mouth="smile")
s.clip = None
s.ellipse(MX, MY - 335, 38, 38, 0, CREAM, 10)
# treadwheel
an = np.linspace(0, 2 * np.pi, 240)[:-1]
ring = lambda r: np.stack([cx + r * np.cos(an), cy + r * np.sin(an)], 1)
for k in range(4):
    a = k * np.pi / 4 + 0.39
    d = np.array([np.cos(a), np.sin(a)])
    beam(np.array([cx, cy]) - d * R2, np.array([cx, cy]) + d * R2, 17, ORANGE)
m = s.mask(ring(R1)) * (1 - s.mask(ring(R2)))
s.ink(m, ORANGE)
s.stroke(ring(R1), 12, True)
s.stroke(ring(R2), 12, True)
for k in range(32):
    a = k * np.pi / 16
    d = np.array([np.cos(a), np.sin(a)])
    s.stroke(np.array([[cx, cy] + d * R2, [cx, cy] + d * R1]), 7)
pulley(cx, cy, 105)
MK = place(0.58, cx + 60, cy + R2 - 18, 0, 3400, 2210)
paste(s, knight(), MK)
# feet of the frame
s.fill([(cx - 420, 2190), (cx + 420, 2190), (cx + 480, 2265), (cx - 480, 2265)], BLUE, SAME, 11, 0)
# princess times the sunrise
MP = place(0.42, 1160, 2355, 0, 560, 2390)
s.ellipse(1150, 2357, 190, 15, 0, BROWN, 0)
paste(s, princess(), MP, kw=2)
soft()
print_sheet(s, "08c_sun_crane", seed=5)
