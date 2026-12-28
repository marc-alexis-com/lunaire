import numpy as np

from _circus import *

s = Sheet(RED)
ground(s, 1905)
bx = 2050
# posts
LX, RX = 330, 3480
for x in (LX, RX):
    shad(s, x + 15, 2160, 150, 22)
# tail helix: back parts, post, front parts
stripes_post(s, LX, 1180, 2160, 42)
tw = dict(shade=DARK_GREEN, lw=10, ringw=4, rings=40)
yb = [(1180, 1285), (1340, 1420)]
stripes_post(s, RX, 1060, 2160, 42)
s.ellipse(RX, 1035, 62, 62, 0, YELLOW, 11)
# the tightrope
s.tube(
    [(800, 1265), (950, 1290), (1400, 1380), (2050, 1440), (2700, 1370), (3150, 1260), (3330, 1215)],
    [92, 90, 84, 80, 74, 64, 57],
    GREEN,
    side=-1,
    rings=52,
    scales=44,
    **{**SKIN, "cap": False}
)
for y, r in [(1545, 34), (1465, 38), (1385, 42), (1300, 45)][:3]:
    if r == 34:
        s.tube(
            [
                (RX + 40, y + 5), (RX + 130, y + 50), (RX + 215, y + 20), (RX + 215, y - 55),
                (RX + 150, y - 50),
            ],
            [32, 24, 18, 12, 6],
            GREEN,
            **tw
        )
    s.ellipse(RX - 80, y - 14, r, r, 0, GREEN, 10)
    s.tube([(RX - 80, y - 14), (RX, y + 2), (RX + 80, y + 14)], [r, r], GREEN, **tw)
s.tube(
    [(3150, 1260), (3330, 1215), (RX - 20, 1240), (RX + 80, 1300)],
    [64, 56, 50, 46],
    GREEN,
    side=-1,
    rings=52,
    scales=44,
    **SKIN
)
# head biting the knob of the post
H_ = fr(800, 1265, 0.74, -8, 170, 330, mir=-1)
fins(s, H_, 95)
dragon_head(s, H_, 1.2, tongue=False)
kx, ky = H_([(655, 500)])[0]
print("knob", kx, ky)
s.fill([(LX - 62, ky - 24), (kx, ky - 24), (kx, ky + 24), (LX - 62, ky + 24)], YELLOW, SAME, 10, 0)
s.ellipse(kx, ky, 66, 66, 0, YELLOW, 11)
f = lambda p: s.fill(p, CREAM, H_, 8, 2)
for p in (
    [(515, 295), (560, 290), (588, 370), (572, 440), (548, 380)],
    [(650, 285), (712, 320), (714, 390), (660, 448), (684, 380), (676, 330)],
    [(478, 705), (520, 680), (490, 610), (535, 650), (545, 715), (515, 752)],
    [(612, 690), (648, 680), (630, 600), (664, 640), (668, 705), (630, 730)],
):
    f(p)
# eyeball
er = 205
ey = 1440 - 80 - er + 6
s.ellipse(bx, ey, er, er, 0, CREAM, 12)
ix, iy = bx - 50, ey + 30
s.ellipse(ix, iy, 112, 112, 0, BLUE, 10)
s.ellipse(ix, iy, 54, 54, 0, BLACK, 0)
s.ellipse(ix - 34, iy - 40, 20, 20, 0, CREAM, 0)
for q in (
    [(188, -60), (140, -40), (110, -70)],
    [(196, 20), (150, 40), (120, 20)],
    [(120, 155), (100, 120), (110, 95)],
    [(-150, -125), (-110, -110), (-90, -130)],
):
    s.line(np.array(q) + [bx, ey], 6, c=PINK)
# rider with a balancing pole
K = knight()
MK = place(0.53, bx + 8, ey - er + 30, 0, 3560, 2195)
h = apply(MK, [(2850, 925)])[0]
a, b = h + [-690, 95], h + [940, 95]
pole = [a, h + [-330, 18], h, h + [480, 0], h + [780, 40], b]
s.tube(pole, [11, 12, 12, 11], YELLOW, None, lw=9, cap=True, chunk=8)
paste(s, K, MK)
s.line([a + [8, 0], a + [8, 95]], 6)
PT = fr(a[0] + 8, a[1] + 185, 0.50)
pot(s, PT)
sp = PT([(-342, -140)])[0]
steam(s, sp[0] - 8, sp[1] - 20, 0.7)
s.line([b - [8, 0], b + [-8, 95]], 6)
moon(s, b[0] - 8, b[1] + 185, 95, lw=10)
# princess with a very small cup
P_ = princess(True)
MP = place(0.42, 1960, 2215, 0, 560, 2360)
shad(s, 1935, 2217, 185, 18)
paste(s, P_, MP, kw=2)
g = apply(MP, [(765, 1562)])[0]
C = fr(g[0] + 18, g[1] + 3, 0.62)
cup(s, C, mir=1)
rim(s, C, tea=NAVY)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.6, SHIFTS[q_][1] * 0.6)
print_sheet(s, "06b_tightrope", seed=7)
