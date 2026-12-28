import numpy as np

from _mirrors import *

s = Sheet(RED)
GY = 1960
ground(s, GY)
cx, cy, R = 2280, 1130, 740
# tracks left by the hoop
for i, x in enumerate(range(1130, 1900, 120)):
    s.line([(x, 2098), (x + 30, 2076), (x + 62, 2098)], 7, c=ORANGE)
for x, y, r_ in [(3500, 2260, 130), (3130, 2330, 60), (330, 2350, 90)]:
    crater(s, x, y, r_)
s.ellipse(cx + 20, 2084, 540, 34, 0, BROWN, 0)
an = lambda a, r=R: (cx + r * np.cos(np.radians(a)), cy + r * np.sin(np.radians(a)))
mouth = np.array([cx - 75, cy - R + 150])
Hm = place(0.75, mouth[0], mouth[1], -20, 545, 480)
H_ = lambda p: apply(Hm, p)
nape = H_([(200, 230)])[0]
sp = (
    [tuple(nape)]
    + [an(a) for a in range(-138, -415, -10)]
    + [
        an(-66, R - 12),
        an(-75, R - 50),
        an(-84, R - 105),
        tuple(H_([(600, 470)])[0]),
        tuple(H_([(540, 500)])[0]),
    ]
)
rad = [
    150, 165, 178, 188, 195, 200, 203, 205, 205, 203, 200, 195, 188, 178, 165, 148, 128, 108, 88, 72, 62,
    50,
]
B = Sheet(NOTHING)
bp, _, _, br = B.tube(
    sp, rad, GREEN, side=1, shade=DARK_GREEN, belly=YELLOW, rings=66, scales=70, lw=11, ringw=5.0
)


def lay(reg):
    m = ((B.color != NOTHING) | (B.lines > 0.35)) & reg
    s.color = np.where(m & (B.color != NOTHING), B.color, s.color)
    s.lines = np.where(m, B.lines, s.lines)


lay(X > -1)
for q in [
    [(900, 600), (800, 520), (700, 560), (600, 500), (740, 430), (880, 470)],
    [(980, 500), (900, 400), (790, 380), (730, 280), (880, 290), (1010, 400)],
    [(1120, 430), (1070, 310), (970, 240), (960, 130), (1090, 200), (1200, 350)],
    [(1260, 430), (1250, 310), (1180, 230), (1210, 120), (1310, 230), (1350, 390)],
]:
    q = H_((np.array(q, float) - [870, 380]) / 0.92)
    s.fill(q, YELLOW, SAME, 11, 2)
    s.line([q[0] * 0.5 + q[5] * 0.5, q[1] * 0.5 + q[4] * 0.5, q[2] * 0.55 + q[3] * 0.45], 5)
dragon_head(s, H_, 1.15, tongue=False, whisk=False)
lay((X > mouth[0] - 60) & (Y < cy - 300))  # the tail goes in the mouth
f = lambda p, c, w=5.0, n=3: s.fill(p, c, H_, w * 2.2 if w else 0, n)
for t in [
    [(515, 295), (560, 290), (588, 370), (572, 440), (548, 380)],
    [(650, 285), (712, 320), (714, 390), (660, 448), (684, 380), (676, 330)],
    [(478, 705), (520, 680), (490, 610), (535, 650), (545, 715), (515, 752)],
    [(612, 690), (648, 680), (630, 600), (664, 640), (668, 705), (630, 730)],
]:
    f(t, CREAM, 3.6, 2)
# horse and knight walk inside, a carrot in front of the nose
K = knight()
base = cy + R - 140
MK = mir(place(0.56, cx - 40, base, 0, 3200, 2195), 3200)
h = apply(MK, [(2850, 925)])[0]
e = np.array([cx + 425, cy - 330])
v = (e - h) / np.hypot(*(e - h))
n_ = np.array([-v[1], v[0]]) * 9
st = h - v * 130
s.fill([st - n_, st + n_, e + n_ * 0.7, e - n_ * 0.7], YELLOW, SAME, 8, 0)
paste(s, K, MK)
s.line([e, e + [14, 70], e + [0, 130]], 5)
c = e + [0, 130]
for q in [[(-8, 8), (-50, -30), (-30, -60), (0, -10)], [(8, 8), (50, -30), (34, -64), (0, -10)]]:
    s.fill(c + np.array(q), GREEN, SAME, 6, 2)
s.fill(c + np.array([(-36, 0), (36, 0), (34, 50), (6, 170), (-6, 170), (-34, 50)]), ORANGE, SAME, 9, 2)
for y, a, b in [(40, -28, -2), (72, 2, 24), (102, -18, 0)]:
    s.line([c + [a, y], c + [b, y + 4]], 4)
# the princess drives the hoop with a stick
P_ = princess(True)
MP = place(0.80, 560, 2235, 0, 560, 2360)
s.ellipse(560, 2240, 350, 24, 0, BROWN, 0)
h = apply(MP, [(735, 1575)])[0]
t = np.array([cx + (R + 195) * np.cos(np.radians(172)), cy + (R + 195) * np.sin(np.radians(172))])
v = (t - h) / np.hypot(*(t - h))
n_ = np.array([-v[1], v[0]]) * 13
st = h - v * 90
s.fill([st - n_, st + n_, t + n_ * 0.8, t - n_ * 0.8], ORANGE, SAME, 8, 0)
paste(s, P_, MP)
print_sheet(s, "13a_hoop_dragon")
