from _buildings import *

s = Sheet(LIGHT_BLUE)
ground(s, 1840)
# --- mother pagoda, one foot in the air
mx, by = 2130, 1400
shadow(s, 2010, 2205, 250, 20)
shadow(s, 2440, 2150, 120, 13)
birdleg(s, (mx + 130, by), (mx + 215, by + 300), (mx + 330, by + 480), 34, 1, True)
birdleg(s, (mx - 130, by), (mx - 290, by + 390), (mx - 150, by + 750), 34)
bloomers(s, mx + 135, by, 125, 170, PINK)
bloomers(s, mx - 135, by, 125, 190, PINK)
pagoda(s, at(1.12, mx, by, 3))


# --- chicks in single file
def chick(x, y, sc, rot, cols, up, tiers=2):
    b = y - 235 * sc
    k = 0.72
    shadow(s, x, y + 12, 120 * sc, 11)
    a, b2 = ((x + 45 * sc, b), (x + 75 * sc, b + 100 * sc), (x + 115 * sc, b + 165 * sc)), (
        (x - 45 * sc, b), (x - 100 * sc, b + 115 * sc), (x - 50 * sc, y - 8),
    )
    if up:
        birdleg(s, *a, 12 * sc, k, True)
        birdleg(s, *b2, 12 * sc, k)
    else:
        birdleg(s, (x + 45 * sc, b), (x - 10 * sc, b + 115 * sc), (x + 55 * sc, y - 8), 12 * sc, k)
        birdleg(
            s, (x - 45 * sc, b), (x - 120 * sc, b + 95 * sc), (x - 125 * sc, b + 175 * sc), 12 * sc, k, True
        )
    for d in (-46, 46):
        bloomers(s, x + d * sc, b, 42 * sc, 58 * sc, PINK, k)
    pagoda(s, at(0.42 * sc, x, b, rot), k, tiers, CREAM, cols)


chick(1370, 2130, 1.05, 4, (RED, GREEN, RED), True)
chick(930, 2160, 0.95, -5, (GREEN, RED, GREEN), False)
# the last one is still in its egg
ex, ey = 520, 2015
k = 0.72
shadow(s, ex, 2178, 120, 11)
birdleg(s, (ex - 35, ey + 60), (ex - 75, ey + 110), (ex - 35, 2160), 11, k)
birdleg(s, (ex + 35, ey + 60), (ex + 60, ey + 105), (ex + 110, ey + 120), 11, k, True)
T = at(0.36, ex + 4, ey - 42, -8)
pagoda(s, T, k, 1, CREAM, (RED, GREEN, RED))
zz = [(-118, -60), (-80, -20), (-45, -70), (-5, -22), (38, -72), (75, -18), (118, -62)]
s.fill(
    [(ex + x, ey + y) for x, y in zz]
    + [
        (ex + 128, ey), (ex + 100, ey + 75), (ex + 45, ey + 112), (ex - 45, ey + 112), (ex - 100, ey + 75),
        (ex - 128, ey),
    ],
    PALE, SAME, 9, 1,
)
for x, y in ((-60, 30), (20, 55), (70, 15), (-10, 5)):
    s.ellipse(ex + x, ey + y, 13, 9, 0, PINK, 0)
# --- the knight gives way
K = knight()
shadow(s, 3400, 2130, 250, 20)
paste(s, K, place(0.62, 3445, 2125, 0, 3500, 2215))
small_ink(0.7)
print_sheet(s, "14a_pagoda_and_chicks", seed=3)
