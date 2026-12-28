import numpy as np

from _garden import *

s = Sheet(RED)
ground(s, 1860, DARK_GREEN, 50)
K = knight()


def bloom(cx, cy, sc, stem, wd, rot=0, flip=1, c1=LIGHT_PINK, c2=PINK, leaves=()):
    """horse and knight blooming out of a lotus; cy = heart of the flower"""
    lw = 9 if sc < 0.5 else 11
    s.tube(stem, [wd * 1.1, wd, wd * 0.95], GREEN, DARK_GREEN, lw=lw, cap=False)
    for l in leaves:
        leaf(s, *l, lw=lw)
    u = sc * 1000
    for a in (-74, 74, -50, 50, -25, 25, 0):
        petal(s, cx, cy + u * 0.10, a + rot, u * 0.62, u * 0.17, c2, lw, tip=1, vein=False)
    k = knight()
    cut = Y > 1745
    k.color[cut] = NOTHING
    k.lines[cut] = 0
    M = place(sc, cx, cy, rot, 3190, 1640)
    if flip < 0:
        M = np.float32(np.c_[M[:, :2] @ np.diag([-1, 1]), M[:, 2] + M[:, 0] * 2 * 3190])
    paste(s, k, M)
    for a in (-86, 86, -58, 58, -30, 30, 0):
        petal(
            s,
            cx,
            cy + u * 0.34,
            a + rot,
            u * (0.62 if abs(a) > 70 else 0.50 if abs(a) > 40 else 0.42),
            u * 0.18,
            c1,
            lw,
            tip=1,
            ci=CREAM,
            vein=False,
        )
    s.ellipse(cx, cy + u * 0.34, u * 0.16, u * 0.075, rot, GREEN, lw)


# --- the bed
for x in (2250, 3010, 3510):
    shadow(s, x, 2160 if x != 3010 else 2010, 120, 16)
bloom(
    2250, 990, 0.62,
    [(2250, 2160), (2210, 1850), (2270, 1500), (2250, 1200)],
    34,
    leaves=[(2230, 1900, -60, 330, 95), (2245, 1690, 62, 300, 85)],
    c1=LIGHT_PINK,
)
bloom(
    2990, 1320, 0.38,
    [(3010, 2010), (3030, 1850), (2970, 1620), (2990, 1440)],
    24,
    flip=-1,
    leaves=[(3027, 1850, 58, 230, 65)],
    c1=YELLOW,
    c2=ORANGE,
)
# a bud, only the tail is out
s.tube(
    [(3510, 2160), (3485, 1980), (3530, 1800), (3510, 1640)],
    [28, 25, 23], GREEN, DARK_GREEN,
    lw=10,
    cap=False,
)
leaf(s, 3500, 1970, 56, 240, 68)
leaf(s, 3500, 2030, -58, 240, 68)
k = knight()
cut = ~((X > 3420) & (Y < 1300) & (X > 3440 + (Y - 900) * 0.0))
k.color[cut] = NOTHING
k.lines[cut] = 0
paste(s, k, place(0.62, 3520, 1390, -10, 3600, 1250))
for a in (-20, 20, 0):
    petal(s, 3510, 1690, a, 330, 96, LIGHT_PINK if a else PINK, 10, tip=1, vein=False)
for a in (-30, 30, 0):
    petal(s, 3510, 1705, a, 170, 60, GREEN, 10, tip=1, vein=False)
# --- hole left by the picking
hx_, hy_ = 1330, 2130
s.ellipse(hx_, hy_, 170, 40, 0, BROWN, 11)
s.ellipse(hx_, hy_ + 8, 128, 24, 0, BLACK, 0)
for x, y, r in [(1135, 2140, 30), (1180, 2172, 22), (1510, 2160, 34), (1465, 2185, 20)]:
    s.ellipse(x, y, r, r * 0.7, 0, BROWN, 8)
# --- princess, peony head, holding the picked one
MP = np.float32([[1.0, 0, 70], [0, 1.0, -150]])
s.ellipse(430, 2222, 430, 26, 0, BROWN, 0)
h = apply(MP, [(706, 1588)])[0]
paste(s, princess(False), MP)
s.tube(
    [(860, 1720), (h[0] + 18, 1560), (h[0] + 16, 1420), (880, 1240), (1060, 1130), (1240, 1065)],
    [20, 24, 25, 24, 24], GREEN, DARK_GREEN,
    lw=10,
    cap=False,
)
for q in [
    [(860, 1700), (850, 1800), (800, 1850), (810, 1930)],
    [(862, 1700), (880, 1810), (860, 1880), (890, 1970)],
    [(866, 1700), (920, 1790), (960, 1820), (950, 1890)],
    [(858, 1700), (815, 1770), (760, 1790), (740, 1850)],
    [(868, 1690), (940, 1740), (1000, 1740), (1030, 1790)],
]:
    s.line(q, 14)
    s.line(q, 7, c=YELLOW)
leaf(s, h[0] + 88, 1290, 50, 210, 58, lw=9)
bloom(1370, 830, 0.44, [(1230, 1070), (1330, 985)], 24, rot=8, c1=LIGHT_PINK)
s.fill([(676, 556), (698, 552), (706, 580), (684, 586)], YELLOW, lambda p: apply(MP, HN(p)), 6, 1)
Hh = lambda p: apply(MP, HN(p))  # fingers closed round the stem
s.fill(
    [
        (694, 566), (722, 560), (752, 556), (772, 564), (774, 582), (768, 600), (756, 614), (738, 616),
        (722, 606), (700, 590),
    ],
    CREAM, Hh, 7, 2,
)
for y in (577, 590, 602):
    s.line([(738, y), (756, y + 1), (772, y - 3)], 3, Hh)
# peony
px, py = 615, 715
for i in range(10):
    petal(s, px, py, i * 36, 410, 146, PINK, 12)
for i in range(10):
    petal(s, px, py, i * 36 + 18, 342, 120, LIGHT_PINK, 11)
for i in range(11):
    petal(s, px, py, i * 32.7 + 4, 275, 88, CREAM, 10, vein=False)
s.ellipse(px, py, 202, 202, 0, YELLOW, 11)
sleeping_face(s, px, py - 6, 212, 1.0, mouth="smile")
# --- the dragon as a bee
D = dragon()
tr = [(3800, 250), (3560, 190), (3380, 330), (3480, 470), (3580, 380), (3440, 240), (3180, 260)]
p, _ = resample(smooth(tr, False, 4), 46.0)
for i in range(0, len(p) - 1, 2):
    s.line([p[i], (p[i] + p[i + 1]) / 2, p[i + 1]], 7, c=CREAM, n=0)
paste(s, D, place(0.30, 2960, 360, 18, 1450, 1400), kw=3)
print_sheet(s, "07b_picking_knights", seed=22)
