import cv2
import numpy as np

from _animals import *

s = Sheet(RED)
GY = 1840
ground(s, GY, YELLOW)
# --- barber pole, the moon is its lamp
px = 3420
sh(s, px + 20, 2142, 230)
s.fill([(px - 190, 2140), (px - 150, 2060), (px + 150, 2060), (px + 190, 2140)], BLUE, SAME, 11, 1)
s.fill([(px - 95, 1010), (px + 95, 1010), (px + 95, 2062), (px - 95, 2062)], CREAM, SAME, 11, 0)
s.clip = s.mask(np.array([(px - 90, 1015), (px + 90, 1015), (px + 90, 2057), (px - 90, 2057)], float))
for i, y in enumerate(range(900, 2250, 118)):
    s.fill(
        [(px - 110, y + 110), (px + 110, y), (px + 110, y + 58), (px - 110, y + 168)],
        PINK if i % 2 else BLUE,
        SAME, 7, 0,
    )
s.clip = None
s.stroke(np.array([(px - 95, 1010), (px + 95, 1010), (px + 95, 2062), (px - 95, 2062)], float), 11, True)
s.fill([(px - 135, 1020), (px - 120, 950), (px + 120, 950), (px + 135, 1020)], BLUE, SAME, 11, 1)
moon(s, px, 745, 225)
# --- the table
tx, ty = 1260, 1640
sh(s, tx + 20, 2190, 370)
s.fill([(tx - 60, ty), (tx + 60, ty), (tx + 75, 2130), (tx - 75, 2130)], PURPLE, SAME, 11, 0)
for y in (1780, 1840, 1900):
    s.line([(tx - 66, y), (tx, y + 14), (tx + 66, y)], 5, n=1)
s.fill(
    [
        (tx - 330, 2190), (tx - 290, 2110), (tx - 120, 2080), (tx + 120, 2080), (tx + 290, 2110),
        (tx + 330, 2190),
    ],
    PURPLE, SAME, 11, 1,
)
s.fill([(tx - 520, ty - 8), (tx + 520, ty - 8), (tx + 520, ty + 72), (tx - 520, ty + 72)], GREEN, SAME, 11, 1)
s.line([(tx - 490, ty + 48), (tx + 490, ty + 48)], 4, n=1)
# --- horse as a poodle
M = MT(0.64, 1300, 1630, 3240, 2230)
f = lambda x, y: apply(M, [(x, y)])[0]
fx = [(3340, 2215, 75), (3730, 2222, 75)]
for x, y, w in fx:
    s.ellipse(*f(x, y), w, 9, 0, BROWN, 0)
paste(s, knight(), M)
for x, y, r, sd in [
    (3372, 2075, 66, 0), (3715, 2065, 66, 1), (2640, 1610, 62, 0.4), (2948, 1570, 56, 0.9),
    (3690, 880, 120, 0.3), (2850, 850, 98, 0.2), (3655, 1450, 112, 0.6),
]:
    q = f(x, y)
    pom(s, q[0], q[1], r, LIGHT_PINK, sd)
q = f(3035, 600)
pom(s, q[0] + 4, q[1] - 34, 56, LIGHT_PINK, 0.2)
# --- the rabbit
rx = 2430
sh(s, rx + 30, 2215, 560, 42)
pom(s, rx + 415, 1880, 120, CREAM, 0.3)
# ears
s.tube([(rx - 120, 620), (rx - 150, 420), (rx - 205, 230), (rx - 215, 110)], [70, 92, 88, 48], CREAM, lw=12)
s.fill(
    [(rx - 135, 540), (rx - 112, 420), (rx - 160, 240), (rx - 208, 130), (rx - 240, 240), (rx - 190, 430)],
    LIGHT_PINK, SAME, 6, 2,
)
s.tube(
    [(rx + 120, 620), (rx + 160, 430), (rx + 235, 290), (rx + 365, 290), (rx + 430, 430), (rx + 440, 520)],
    [70, 90, 88, 84, 80, 48],
    CREAM,
    lw=12,
)
s.fill(
    [(rx + 355, 300), (rx + 440, 380), (rx + 475, 480), (rx + 440, 560), (rx + 405, 470), (rx + 375, 390)],
    LIGHT_PINK, SAME, 6, 2,
)
# far arm with the comb (viewer's right)
# body
s.fill(
    [
        (rx - 200, 900), (rx - 330, 1080), (rx - 430, 1450), (rx - 450, 1850), (rx - 370, 2130),
        (rx, 2190), (rx + 370, 2130), (rx + 450, 1850), (rx + 430, 1450), (rx + 330, 1080),
        (rx + 200, 900),
    ],
    CREAM, SAME, 12, 3,
)
# feet
for sg in (-1, 1):
    s.ellipse(rx + sg * 245, 2140, 215, 88, 0, CREAM, 12)
    for d in (-60, 20):
        s.line([(rx + sg * (300 + d), 2075), (rx + sg * (318 + d), 2120)], 7, n=1)
# apron
s.fill(
    [
        (rx - 250, 1130), (rx + 250, 1130), (rx + 250, 1380), (rx + 385, 1470), (rx + 405, 2010),
        (rx, 2060), (rx - 405, 2010), (rx - 385, 1470), (rx - 250, 1380),
    ],
    BLUE, SAME, 11, 2,
)
for sg in (-1, 1):
    s.fill(
        [(rx + sg * 130, 1150), (rx + sg * 186, 1150), (rx + sg * 205, 960), (rx + sg * 150, 960)],
        BLUE, SAME, 9, 0,
    )
    s.ellipse(rx + sg * 158, 1165, 19, 19, 0, YELLOW, 7)
s.line([(rx - 375, 1960), (rx, 2008), (rx + 375, 1960)], 5, c=CREAM)
# carrot + pocket
s.fill([(rx - 80, 1720), (rx - 60, 1530), (rx + 60, 1530), (rx + 80, 1720)], ORANGE, SAME, 9, 1)
for a in (-60, 0, 60):
    s.fill([(rx, 1575), (rx - 30 + a, 1490), (rx + a * 1.3, 1400), (rx + 30 + a, 1490)], GREEN, SAME, 7, 2)
s.fill(
    [(rx - 190, 1640), (rx + 190, 1640), (rx + 180, 1850), (rx, 1900), (rx - 180, 1850)], YELLOW, SAME, 10, 1
)
s.line([(rx - 172, 1680), (rx + 172, 1680)], 4, n=1)
# hand in front with the comb
hx, hy = rx + 255, 1480
s.ellipse(rx + 262, 1195, 72, 72, 0, CREAM, 0)
s.tube([(rx + 290, 1130), (rx + 430, 1240), (rx + 455, 1390), (hx + 30, hy)], [96, 98, 92, 84], CREAM, lw=12)
C = tw(0.92, hx - 10, hy - 10, -10)
s.fill([(-46, -330), (40, -330), (40, 120), (-46, 120)], PINK, C, 10, 1)
for y in range(-300, -70, 34):
    s.fill([(-46, y), (-122, y + 4), (-122, y + 18), (-46, y + 22)], PINK, C, 6, 0)
s.tone([(-52, -320), (-30, -320), (-30, -60), (-52, -60)], PINK, C, 0)
s.ellipse(hx + 20, hy + 20, 105, 88, 0, CREAM, 12)
for d in (-30, 20):
    s.line([(hx - 78, hy + d + 10), (hx - 30, hy + d + 16)], 7, n=1)
# head
s.fill(
    [
        (rx - 150, 560), (rx, 520), (rx + 150, 560), (rx + 280, 700), (rx + 330, 860), (rx + 230, 980),
        (rx, 1020), (rx - 230, 980), (rx - 330, 860), (rx - 280, 700),
    ],
    CREAM, SAME, 12, 3,
)
# face
hy_ = 770
for sg in (-1, 1):
    x = rx + sg * 150
    arc_line(s, x, hy_ - 20, 62, 38, 12, 168, 10)
    for a in (30, 62, 90, 118, 150):
        t = np.radians(a)
        p = np.array([x + 62 * np.cos(t), hy_ - 20 + 38 * np.sin(t)])
        s.line([p, p + [np.cos(t) * 18, 20]], 5.5, n=0)
    arc_line(s, x, hy_ - 85, 66, 26, 200, 340, 8)
    s.ellipse(rx + sg * 215, hy_ + 88, 54, 34, 0, LIGHT_PINK, 0)
    for d in (-1, 0, 1):
        s.line(
            [
                (rx + sg * 105, hy_ + 105 + d * 14), (rx + sg * 230, hy_ + 98 + d * 34),
                (rx + sg * 380, hy_ + 80 + d * 62),
            ],
            4.5,
        )
s.fill([(rx - 34, hy_ + 42), (rx + 34, hy_ + 42), (rx, hy_ + 80)], PINK, SAME, 8, 2)
s.fill(
    [(rx - 32, hy_ + 122), (rx + 32, hy_ + 122), (rx + 28, hy_ + 182), (rx - 28, hy_ + 182)],
    CREAM, SAME, 8, 1,
)
s.line([(rx, hy_ + 126), (rx, hy_ + 178)], 4, n=1)
arc_line(s, rx - 42, hy_ + 100, 42, 32, 0, 160, 8)
arc_line(s, rx + 42, hy_ + 100, 42, 32, 20, 180, 8)
# bow tie
for sg in (-1, 1):
    s.fill([(rx, 1050), (rx + sg * 140, 985), (rx + sg * 150, 1125)], PINK, SAME, 10, 2)
s.ellipse(rx, 1052, 34, 36, 0, YELLOW, 9)
# near arm with the scissors
tl = f(3690, 880)
X0, Y0 = 1985, 985
S = tw(1, X0 - 70, Y0 - 95, 28)
for fl in (1, -1):
    q = lambda p, fl=fl: S(np.asarray(p, float) * [1, fl])
    s.fill([(20, -14), (-120, -40), (-330, -104), (-325, -84), (-130, 16), (20, 26)], LIGHT_BLUE, q, 9, 1)
for fl in (1, -1):
    t = np.linspace(0, 2 * np.pi, 30)[:-1]
    o = np.stack([100 + 72 * np.cos(t), fl * 62 + 46 * np.sin(t)], 1)
    p = S(o)
    s.stroke(p, 46, True)
    m = np.zeros((H, W), np.uint8)
    cv2.polylines(m, [np.round(p * 16).astype(np.int32)], True, 255, 27, cv2.LINE_AA, 4)
    s.ink(m.astype(np.float32) / 255, PINK)
s.ellipse(*S([(-30, 0)])[0], 15, 15, 0, YELLOW, 7)
s.ellipse(rx - 265, 1195, 72, 72, 0, CREAM, 0)
s.tube(
    [(rx - 305, 1125), (rx - 385, 1240), (rx - 470, 1190), (X0 + 10, Y0 + 40)],
    [98, 100, 94, 84],
    CREAM,
    lw=12,
)
for d in (-28, 22):
    s.line([(X0 - 48 + d, Y0 - 32), (X0 - 34 + d, Y0 + 18)], 7, n=1)
s.fill([(2722, 1024), (2784, 1055), (2800, 1080), (2740, 1110)], CREAM, SAME, 0, 0)
s.stroke(np.array([(2719, 1015), (2750, 1034), (2786, 1059)], float), 12)
for q in [
    [(2108, 1106), (2086, 1128), (2070, 1152)],
    [(2237, 1160), (2230, 1212), (2204, 1242), (2181, 1272)],
]:
    s.stroke(np.array(q, float), 12)
# --- the princess, already done
MP = MT(0.60, 430, 2160, 640, 2370)
sh(s, 410, 2166, 260, 18)
paste(s, princess(), MP)
q = apply(MP, [(520, 1090)])[0]
pom(s, q[0] - 14, q[1] - 46, 94, LIGHT_PINK, 0.3)
# tufts on the floor
for x, y, r in [(1720, 2230, 46), (1830, 2275, 30), (860, 2280, 38), (1640, 2320, 26), (3010, 2290, 34)]:
    s.ellipse(x + 6, y + r * 0.8, r * 1.2, 8, 0, BROWN, 0)
    pom(s, x, y, r, LIGHT_PINK, x)
print_sheet(s, "17a_rabbit_barber", seed=17)
