import numpy as np

from _buildings import *

s = Sheet(LIGHT_PINK)
WY = 1760
s.fill([(-60, WY), (3900, WY), (3900, 2500), (-60, 2500)], BLUE, SAME, 11, 0)
# --- the moon takes its bath under the arch
mx, my, mr = 1770, 1610, 430
s.ellipse(mx, my, mr, mr, 0, CREAM, 12)
for x, y, a, b in [(-250, -190, 52, 40), (250, -215, 40, 30), (330, 20, 32, 44), (-350, 20, 26, 40)]:
    s.ellipse(mx + x, my + y, a, b, 20, PALE, 6)
sleeping_face(s, mx, my - 60, mr * 0.86, 1.2, mouth="smile")
s.fill(
    [
        (mx - 205, my - 450), (mx + 190, my - 470), (mx + 215, my - 385), (mx + 195, my - 345),
        (mx - 190, my - 335), (mx - 222, my - 380),
    ],
    CREAM, SAME, 11, 1,
)  # folded towel
s.tone([(mx - 120, my - 455), (mx - 60, my - 458), (mx - 55, my - 338), (mx - 115, my - 336)], RED, SAME, 0)
s.line([(mx - 215, my - 395), (mx, my - 400), (mx + 210, my - 412)], 7, n=1)
wm = (Y > 1835 + 9 * np.sin(X / 60)).astype(np.float32)
s.ink(wm * (np.abs(X - mx) < 700), BLUE)
for r_, w in ((520, 9), (640, 6)):
    t = np.linspace(-2.2, 5.35 - 0, 90)
    t = np.linspace(0.0, np.pi, 60)
    s.stroke(np.stack([mx + r_ * np.cos(t), 1838 + r_ * 0.20 * np.sin(t)], 1), w)
t = np.linspace(mx - 392, mx + 392, 80)
s.stroke(np.stack([t, 1835 + 9 * np.sin(t / 60)], 1), 10)
rw = np.random.default_rng(6)
for x, y, w in [
    (840, 1930, 110), (1250, 2160, 170), (2430, 1990, 130), (2300, 2230, 180), (1700, 2280, 150),
    (700, 2300, 110), (2760, 2230, 120),
]:
    s.line([(x - w, y), (x - w * 0.4, y - 14), (x + w * 0.3, y + 10), (x + w, y - 4)], 7, c=LIGHT_BLUE)
# --- banks
s.fill(
    [
        (-100, 1690), (300, 1680), (560, 1730), (680, 1840), (660, 1960), (480, 2090), (300, 2300),
        (260, 2600), (-300, 2600), (-300, 1690),
    ],
    GREEN, SAME, 11, 2,
)
s.fill(
    [
        (4000, 1680), (3200, 1670), (2790, 1720), (2650, 1830), (2700, 1970), (2930, 2090), (3090, 2300),
        (3130, 2600), (4200, 2600),
    ],
    GREEN, SAME, 11, 2,
)
# --- the dragon is the bridge
A = dict(shade=DARK_GREEN, rings=0, scales=64, lw=11, ringw=5.0)
sp = [
    (150, 1130), (330, 1010), (440, 1170), (330, 1330), (170, 1430), (170, 1700), (420, 1770), (760, 1500),
    (1180, 1010), (1820, 800), (2370, 970), (2690, 1380), (2890, 1660), (3060, 1610), (3110, 1400),
]
shadow(s, 440, 1800, 250, 22)
shadow(s, 2960, 1775, 250, 22)
shadow(s, 3390, 1800, 190, 15)
tb = s.tube(
    sp, [8, 20, 34, 50, 72, 96, 122, 140, 150, 152, 150, 146, 136, 122, 112], GREEN,
    side=-1,
    belly=YELLOW,
    **A
)
p_, d_, nn_, rr_ = tb
top = p_ + np.where((nn_[:, 1] < 0)[:, None], nn_, -nn_) * rr_[:, None]
i0 = int(np.argmin(np.hypot(*(p_ - [960, 1230]).T)))
i1 = int(np.argmin(np.hypot(*(p_ - [2570, 1220]).T)))
q = top[i0 : i1 + 1]
xs = q[:, 0]
Yt = lambda x: float(np.interp(x, xs, q[:, 1]))
print(q[0], q[-1], Yt(1810))
# pavilion at the crown
pc = 1810
py = Yt(pc) + 26
T = at(1, pc, py)
P_ = princess(True)
for x in (-190, 190):
    box(s, T, x - 16, -440, x + 16, 0, RED, 9)
paste(s, P_, place(0.265, pc + 35, py - 14, 0, 540, 2370), kw=3)
roof(s, T, -600, -400, 120, 330, GREEN, DARK_GREEN, 1, RED)
K = knight()
a = np.degrees(np.arctan2(Yt(2430) - Yt(2330), 100))
paste(s, K, place(0.27, 2350, Yt(2350) + 16, a * 0.75, 3500, 2215), kw=3)
# rail, in front of everybody
rl = q - [0, 78]
n_ = 17


def seg(a, b):
    r = rl[a:b]
    s.stroke(r, 24)
    s.ink(s.mask(np.vstack([r - [0, 7], (r + [0, 7])[::-1]])), RED)


seg(0, len(q))
for j in range(n_):
    i = int(j * (len(q) - 1) / (n_ - 1))
    x, y = q[i]
    box(s, SAME, x - 11, y - 104, x + 11, y + 14, RED, 7)
    s.ellipse(x, y - 112, 17, 15, 0, YELLOW, 7)
# head on the far bank
H_ = at(0.80, 2965, 1190, -8)
for m in [
    [(100, 300), (-40, 220), (-150, 250), (-270, 190), (-120, 130), (40, 160)],
    [(130, 180), (40, 60), (-80, 30), (-140, -70), (10, -50), (150, 60)],
    [(250, 60), (230, -60), (150, -140), (180, -250), (290, -150), (330, 10)],
    [(120, 430), (0, 400), (-90, 470), (-210, 450), (-90, 350), (60, 320)],
]:
    m = np.array(m, float)
    s.fill(m, YELLOW, H_, 10, 2)
    s.line([m[0] * 0.5 + m[5] * 0.5, m[1] * 0.5 + m[4] * 0.5, m[2] * 0.55 + m[3] * 0.45], 5, H_)
dragon_head(s, H_, 1.1)
# duck
dx, dy = 960, 2070
s.fill(
    [
        (-110, -30), (-150, -80), (-70, -60), (0, -50), (40, -70), (110, -40), (100, 30), (40, 60),
        (-60, 60), (-110, 30),
    ],
    YELLOW,
    at(1, dx, dy),
    10,
    2,
)
s.ellipse(dx + 62, dy - 95, 62, 58, 0, YELLOW, 10)
s.fill([(112, -105), (165, -92), (112, -70)], ORANGE, at(1, dx, dy), 8, 1)
s.line([(dx + 48, dy - 104), (dx + 66, dy - 96), (dx + 84, dy - 106)], 6)
s.line([(dx - 60, dy - 15), (dx - 20, dy + 18), (dx + 40, dy - 8)], 6)
s.stroke(np.array([(dx - 190, dy + 52), (dx - 60, dy + 66), (dx + 60, dy + 66), (dx + 180, dy + 50)]), 7)
# steam
for x in (-560, 590):
    for d in (0, 70):
        s.line(
            [(mx + x + d, 1700), (mx + x + d - 45, 1610), (mx + x + d + 35, 1520), (mx + x + d - 25, 1420)],
            9,
            c=CREAM,
        )
small_ink(0.7)
print_sheet(s, "14b_moon_bath", seed=5)
