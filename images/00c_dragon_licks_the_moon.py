import numpy as np

from lunaire import *

s = Sheet(RED)
GY = 2165
hx = np.linspace(-200, 4040, 60)
s.fill(
    np.vstack([np.stack([hx, GY + 70 * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
    YELLOW, SAME, 11, 0,
)
for x, y, r_ in [(1330, 2290, 120), (3080, 2270, 90), (3600, 2330, 110), (1000, 2225, 45)]:
    crater(s, x, y, r_)
A = dict(shade=DARK_GREEN, belly=YELLOW, rings=66, scales=70, lw=11, ringw=5.0)
# --- the moon, licked like an ice cream
mx, my, mr = 2270, 790, 520
s.ellipse(mx, my, mr, mr, 0, CREAM, 12)
for x, y, a, b in [
    (130, -400, 90, 58), (-120, -380, 40, 28), (330, -270, 46, 34), (410, 60, 40, 62), (330, 310, 80, 56),
    (60, 420, 60, 32), (-250, 330, 46, 32),
]:
    s.ellipse(mx + x, my + y, a, b, 20, PALE, 7)
sleeping_face(s, mx + 70, my + 0, mr * 0.90, 1.35, one_open=True, mouth="flat")
# --- the dragon holds it in the crook of its body
sp = [
    (1010, 560), (860, 300), (600, 240), (370, 420), (300, 800), (410, 1190), (780, 1440), (1400, 1540),
    (2050, 1500), (2650, 1430), (3080, 1210), (3290, 860), (3260, 480), (3480, 250), (3680, 420),
    (3600, 640), (3470, 560),
]
s.clip = (X > 3190).astype(np.float32)
right_wing(s, scale_and_move(0.85, 1660, 70), 11)
s.clip = None
tb = s.tube(
    sp, [165, 170, 180, 190, 200, 205, 205, 205, 200, 190, 172, 145, 112, 80, 56, 36, 14], GREEN, side=1, **A
)
right_wing(s, scale_and_move(0.62, -560 + 240, -210 + 150), 10) if False else None
H_ = scale_and_move(0.92, 870, 380)
for q in [
    [(900, 600), (800, 520), (700, 560), (600, 500), (740, 430), (880, 470)],
    [(930, 720), (820, 700), (740, 790), (620, 780), (750, 650), (890, 600)],
    [(980, 500), (900, 400), (790, 380), (730, 280), (880, 290), (1010, 400)],
    [(1120, 430), (1070, 310), (970, 240), (960, 130), (1090, 200), (1200, 350)],
    [(1260, 430), (1250, 310), (1180, 230), (1210, 120), (1310, 230), (1350, 390)],
]:
    q = np.array(q, float)
    s.fill(q, YELLOW, SAME, 11, 2)
    s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 5)
dragon_head(s, H_, 1.2, tongue=False)
# the tongue
tg = [
    tuple(H_([(500, 610)])[0]),
    (1440, 1010), (1540, 1120), (1680, 1130), (1790, 1010), (1850, 850), (1900, 740),
]
s.tube(tg, [34, 44, 52, 58, 62, 58, 44], LIGHT_PINK, None, lw=11, cap=True, chunk=10)
q = smooth(np.array(tg, float), False, 3)
s.line(q[4:-6], 6, n=0)
f = lambda p, c, w=5.0, n=3: s.fill(
    p, c, H_, w * 2.4 if w else 0, n
)  # lower teeth back in front of the tongue
f([(478, 705), (520, 680), (490, 610), (535, 650), (545, 715), (515, 752)], CREAM, 3.6, 2)
f([(612, 690), (648, 680), (630, 600), (664, 640), (668, 705), (630, 730)], CREAM, 3.6, 2)
for x, y, r_ in [(1655, 1240, 34), (1790, 1330, 24)]:
    s.fill(
        [
            (x, y - r_ * 1.7), (x + r_, y), (x + r_ * 0.7, y + r_), (x, y + r_ * 1.2),
            (x - r_ * 0.7, y + r_), (x - r_, y),
        ],
        LIGHT_BLUE, SAME, 7, 2,
    )
# --- the knight charges along the underside, upside down
p_, d_, nn_, rr_ = tb
e1, e2 = p_ + nn_ * rr_[:, None], p_ - nn_ * rr_[:, None]
bot = np.where((e1[:, 1] > e2[:, 1])[:, None], e1, e2)
at_ = lambda x: float(
    np.interp(x, *[bot[(p_[:, 1] > 1250)][:, i][np.argsort(bot[p_[:, 1] > 1250][:, 0])] for i in (0, 1)])
)
K = knight()
sc = 0.285
y1, y2 = at_(2110), at_(2200)
MK = place(sc, 2155, (y1 + y2) / 2 - 2, np.degrees(np.arctan2(y2 - y1, 90)), 3560, 2195, fy=-1)
a = apply(MK, [(2850, 925)])[0]
b = apply(MK, [(1560, 1900)])[0]
v = (b - a) / np.hypot(*(b - a))
n_ = np.array([-v[1], v[0]]) * 11
s.fill([a - n_, a + n_, b + n_ * 0.8, b - n_ * 0.8], YELLOW, SAME, 7, 0)
paste(s, K, MK, kw=3)
# --- the princess walks the whole thing on a leash
P_ = princess(True)
MP = place(0.33, 560, 2275, 0, 560, 2360)
s.ellipse(530, 2278, 150, 14, 0, BROWN, 0)
paste(s, P_, MP)
h = apply(MP, [(690, 1612)])[0]
s.line([h, h + [150, 60], (860, 1900), (905, at_(905) - 3)], 5)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.55, SHIFTS[q_][1] * 0.55)
print_sheet(s, "00c_dragon_licks_the_moon", seed=13)
