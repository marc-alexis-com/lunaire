import numpy as np

from _food import *

s = Sheet(RED)
GY = 1850
hx = np.linspace(-200, 4040, 60)
s.fill(
    np.vstack([np.stack([hx, GY + 60 * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
    YELLOW, SAME, 11, 0,
)


# --- a thick cake moon: painter's sweep of its outline, back to front, one colour per layer
def cake(pts, off, bands, lw=9):
    n = 0
    tot = sum(b for _, b in bands)
    off = A(off, float)
    done = 0
    for c, b in bands:
        for i in range(b):
            q = pts + off * (1 - (done + i) / tot)
            s.ink(s.mask(q), c)
            if i == 0:
                s.stroke(q, lw, True)
        done += b
    s.fill(pts, CREAM, SAME, 12, 0)


mx, my, r = 1760, 840, 590
a0, a1 = -68, -14
pac = np.vstack([[(mx, my)], el(mx, my, r, r, a1, 360 + a0, 200)])
B_ = [(PALE, 10), (PINK, 34), (CREAM, 12), (YELLOW, 34), (CREAM, 12), (PINK, 34), (CREAM, 10)]
# stand
shadow(s, mx + 60, 2130, 520, 0.07)
s.fill(
    [
        (mx - 60, 1500), (mx + 130, 1500), (mx + 110, 1800), (mx + 200, 2010), (mx + 380, 2090),
        (mx + 380, 2130), (mx - 310, 2130), (mx - 310, 2090), (mx - 130, 2010), (mx - 40, 1800),
    ],
    BLUE, SAME, 11, 2,
)
s.ellipse(mx + 35, 1750, 125, 34, 0, YELLOW, 9)
s.ellipse(mx + 35, 1490, 720, 92, 0, BLUE, 11)
s.ellipse(mx + 35, 1468, 720, 88, 0, CREAM, 11)
s.ellipse(mx + 35, 1462, 600, 62, 0, LIGHT_BLUE, 6)
# --- the knight, armed with a cake fork
K = knight()
MK = Tm(0.62, 560, 2130, 0, 3300, 2190)
shadow(s, 560, 2140, 330, 0.07)
hd = apply(MK, [(2850, 925)])[0]
tip = A([1165, 975.0])
v = (tip - hd) / np.hypot(*(tip - hd))
n = A([-v[1], v[0]])
b0 = hd - v * 330
bar(s, b0, tip - v * 210, 17, 13, YELLOW, 9)
s.ellipse(*b0, 26, 26, 0, YELLOW, 9)
F = lambda p: (tip - v * 230) + A(p, float)[:, :1] * v + A(p, float)[:, 1:] * n
s.fill(
    F(
        [
            (-20, -14), (60, -70), (130, -84), (320, -78), (326, -58), (150, -46), (150, -14), (326, -10),
            (326, 10), (150, 14), (150, 46), (326, 58), (320, 78), (130, 84), (60, 70), (-20, 14),
        ]
    ),
    YELLOW, SAME, 9, 1,
)
paste(s, K, MK)
cake(pac, (210, -70), B_)
for x, y, a, b in [
    (-330, -330, 70, 54), (-60, -470, 44, 30), (-480, -60, 36, 48), (-330, 400, 66, 44),
    (380, 300, 58, 72), (80, 490, 40, 26), (480, 60, 30, 42),
]:
    s.ellipse(mx + x, my + y, a, b, 20, PALE, 7)
sleeping_face(s, mx - 110, my + 175, r * 0.74, 1.35, mouth="smile")
# --- the princess leaves with her slice
Pp = princess()
MP = place(0.80, 3010, 2190, 0, 560, 2360)
shadow(s, 2990, 2196, 350, 0.06)
paste(s, Pp, MP)
h = apply(MP, [(740, 1562)])[0]
px, py = h + [210, -16]
s.ellipse(px + 20, py, 330, 36, 0, BLUE, 9)
s.ellipse(px + 20, py - 12, 330, 34, 0, CREAM, 9)
R2 = 430
tp = A([px - 190, py - 24])
wd = np.vstack([[tp], tp + el(0, 0, R2, R2, -54, 0, 40)])
cake(wd, (120, -40), B_, 7)
s.ellipse(tp[0] + 250, tp[1] - 110, 40, 28, 20, PALE, 6)
s.ellipse(tp[0] + 330, tp[1] - 52, 22, 16, 20, PALE, 5)
s.fill(
    apply(MP, A([(700, 1572), (745, 1578), (800, 1570), (806, 1586), (752, 1600), (712, 1600)], float)),
    CREAM, SAME, 6, 2,
)
# --- the dragon does the crumbs
D = dragon()
MD = place(0.30, 2200, 2270, 0, 1450, 2240)
shadow(s, 2180, 2276, 250, 0.06)
paste(s, D, MD, kw=3)
for x, y, q in [
    (2350, 2275, 20), (2400, 2305, 14), (2300, 2325, 16), (2440, 2262, 12), (2040, 2330, 13),
    (1870, 2270, 15),
]:
    s.fill(
        [(x - q, y + q * 0.6), (x - q * 0.6, y - q * 0.7), (x + q * 0.7, y - q * 0.6), (x + q, y + q * 0.6)],
        PINK if q % 2 else CREAM,
        SAME, 6, 1,
    )
print_sheet(s, "01c_moon_cake", seed=5)
