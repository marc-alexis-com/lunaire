import cv2
import numpy as np

from _water import *

s = Sheet(LIGHT_BLUE)
GY = 1905
hx = np.linspace(-200, 4040, 60)
s.fill(
    np.vstack([np.stack([hx, GY + 50 * ((hx - 1920) / 1920) ** 2], 1), [(4100, 2700), (-200, 2700)]]),
    YELLOW, SAME, 11, 0,
)
s.ellipse(2650, 2190, 700, 44, 0, BROWN, 0)
s.ellipse(1090, 2232, 400, 28, 0, BROWN, 0)
# --- the koi, as big as an airship
F = Sheet(NOTHING)
fan(F, (1650, 900), (2480, 1130), (2040, 540), (2790, 850), RED, 0.16, 8, tipc=ORANGE)
fan(F, (2330, 1400), (2030, 1470), (2560, 1770), (2230, 1860), RED, 0.12, 5, tipc=ORANGE)
koibody(
    F,
    [(1000, 1240), (1300, 1215), (1700, 1200), (2150, 1230), (2550, 1255), (2900, 1190)],
    [375, 392, 385, 330, 215, 125, 100],
    spots=[
        (0.32, 0.5, 230, 210, 1), (0.62, 0.35, 200, 190, 2), (0.50, -0.75, 150, 130, 3),
        (0.88, 0, 130, 140, 6),
    ],
)
koihead(F, SAME)
fan(F, (2790, 1115), (2850, 1245), (3390, 640), (3300, 1130), RED, 0.10, 5, tipc=ORANGE)
fan(F, (2850, 1190), (2770, 1318), (3400, 1250), (3120, 1660), RED, 0.10, 5, tipc=ORANGE)
F.ellipse(2822, 1212, 60, 100, -8, RED, 0)
F.line([(2790, 1120), (2745, 1215), (2772, 1310)], 9)
fan(F, (1200, 1440), (1350, 1400), (1230, 1900), (1640, 1800), RED, 0.12, 6, tipc=ORANGE)
MF = place(0.845, 2440, 735, 4, 1900, 1230)
paste(s, F, MF)
# --- the knight, who has not noticed
K = knight()
kp = [
    (2800, 560), (3480, 560), (3446, 960), (3432, 985), (3400, 1020), (3396, 1090), (3392, 1165),
    (3440, 1230), (3470, 1350), (3485, 1470), (3440, 1475), (3470, 1760), (3400, 1785), (3330, 1650),
    (3318, 1466), (3262, 1466), (3258, 1360), (3225, 1240), (3192, 1190), (3190, 1060), (3136, 1050),
    (3110, 965), (3060, 890), (3000, 836), (2945, 820), (2880, 850), (2850, 856),
]
km = np.zeros((H, W), np.uint8)
cv2.fillPoly(km, [np.int32(kp)], 1)
N = Sheet(NOTHING)
N.color = np.where(km > 0, K.color, NOTHING).astype(np.uint8)
N.lines = K.lines * km
edge = [
    (3434, 975), (3402, 1020), (3396, 1090), (3392, 1165), (3440, 1230), (3470, 1350), (3480, 1462),
    (3440, 1468),
]
N.line(edge, 8)
N.line([(3318, 1462), (3264, 1462), (3258, 1360), (3225, 1240), (3192, 1190), (3190, 1060), (3140, 1046)], 8)
MK = place(0.72, 1960, 460, 0, 3300, 1130)
hd = apply(MK, [(2868, 800)])[0]
ln = apply(MF, [(480, 1296)])[0]
paste(s, N, MK)
s.line([hd, hd + [-60, 150], (1480, 600), ln + [60, -30], ln + [25, 0]], 10)
s.line([hd, hd + [-60, 150], (1480, 600), ln + [60, -30], ln + [25, 0]], 5, c=YELLOW)
bubbles(s, [(1080, 560, 44), (960, 420, 28), (1040, 270, 56), (870, 190, 24)])
# --- the horse, in its bowl
hc = Sheet(NOTHING)
hc.color = K.color.copy()
hc.lines = K.lines.copy()
hc.color[Y < 815] = NOTHING
hc.lines[Y < 812] = 0
z = np.zeros((H, W), np.uint8)
cv2.fillPoly(
    z,
    [
        np.int32(
            [
                (2790, 550), (3500, 550), (3440, 985), (3425, 1000), (3330, 1062), (3220, 1068),
                (3126, 1010), (3090, 935), (3030, 860), (2950, 817), (2880, 826), (2790, 900),
            ]
        )
    ],
    1,
)
hc.color[z > 0] = NOTHING
hc.lines[z > 0] = 0
bd = [
    (3105, 1010), (3170, 1062), (3250, 1085), (3330, 1070), (3440, 985), (3470, 1060), (3490, 1250),
    (3520, 1420), (3500, 1640), (3470, 1680), (3440, 1800), (3370, 1800), (3300, 1700), (3200, 1640),
    (3215, 1280), (3190, 1200), (3150, 1150),
]
hc.ink(hc.mask(np.array(bd, float)), PALE)
hc.line(
    [
        (2872, 826), (2910, 816), (2960, 816), (3030, 860), (3090, 935), (3126, 1010), (3220, 1068),
        (3330, 1062), (3440, 985),
    ],
    10,
    n=2,
)
hc.tone([(3330, 1120), (3420, 1060), (3440, 1180), (3380, 1240)], CREAM)
hc.line([(3112, 1036), (3160, 1100), (3186, 1200)], 9)
hc.line([(3190, 1200), (3216, 1230), (3200, 1290)], 8)
hc.line([(3440, 1660), (3400, 1760), (3398, 1800)], 9)
bx, by, br = 1070, 1745, 510
MH = place(0.68, bx + 30, by + 345, 0, 3270, 2205)
t = np.radians(np.linspace(-41, 221, 200))
bowl = np.stack([bx + br * np.cos(t), by + br * 0.96 * np.sin(t)], 1)
rimy = bowl[0, 1]
rw = bowl[0, 0] - bx
hc.color[np.isin(hc.color, [BLUE, LIGHT_BLUE])] = PALE
s.ellipse(bx, rimy, rw + 26, 62, 0, PALE, 11)
pre = s.color.copy()
paste(s, hc, MH)
WL = by - 90
bm = np.zeros((H, W), np.float32)
cv2.fillPoly(bm, [np.int32(bowl)], 1)
und = (bm > 0.5) & (Y > WL + 14 * np.sin(X / 55.0))
hz = np.isin(s.color, [PALE, CREAM]) & (s.color != pre)
wm = und.copy()
isbg = np.isin(s.color, [LIGHT_BLUE, YELLOW, BROWN]) & (s.color == pre)
s.color[wm & isbg] = BLUE
c0 = s.color.copy()
s.color[wm & (c0 == PALE)] = LIGHT_BLUE
s.color[wm & (c0 == CREAM)] = PALE
s.lines[
    (cv2.dilate(isbg.astype(np.uint8), np.ones((3, 3))) > 0)
    & wm
    & (Y > GY - 20)
    & (Y < GY + 60)
    & (cv2.erode(isbg.astype(np.uint8), np.ones((9, 9))) > 0)
] = 0
xx = np.linspace(bx - br * 0.975, bx + br * 0.975, 120)
wl = np.stack([xx, WL + 14 * np.sin(xx / 55.0)], 1)
s.line(wl, 7, c=CREAM, n=0)
s.stroke(bowl, 12)
arc_line(s, bx, rimy, rw + 26, 62, 0, 180, 11)
arc_line(s, bx, rimy - 2, rw + 8, 40, 8, 172, 5)
s.line([(bx - br * 0.86, by - 130), (bx - br * 0.90, by + 60), (bx - br * 0.76, by + 260)], 13, c=CREAM)
s.line([(bx - br * 0.72, by + 310), (bx - br * 0.66, by + 355), (bx - br * 0.61, by + 385)], 11, c=CREAM)
old = s.clip
s.clip = bm
for x, y, r_ in (
    [(690 + k * 66 + (k % 2) * 9, 2098 - (k % 3) * 12, 48 + (k % 3) * 5) for k in range(12)]
    + [(760 + k * 68, 2150 + (k % 2) * 10, 50) for k in range(10)]
    + [(850 + k * 70, 2202 + (k % 2) * 8, 48) for k in range(7)]
):
    s.ellipse(x, y, r_, r_ * 0.62, 0, [ORANGE, CREAM, PINK][int(x * 7 + y) % 3], 7)
for x0, h_ in [(1470, 300), (1510, 190)]:
    s.line([(x0, 2090), (x0 - 40, 2090 - h_ * 0.35), (x0 + 20, 2090 - h_ * 0.7), (x0 - 15, 2090 - h_)], 22)
    s.line(
        [(x0, 2090), (x0 - 40, 2090 - h_ * 0.35), (x0 + 20, 2090 - h_ * 0.7), (x0 - 15, 2090 - h_)],
        14,
        c=GREEN,
    )
s.clip = old
s.stroke(bowl, 12)
# --- the princess fishes with a carrot
P_ = princess()
MP = place(0.62, 300, 2275, 0, 480, 2370)
s.ellipse(300, 2275, 260, 18, 0, BROWN, 0)
h = apply(MP, [(712, 578) + np.array([0, 1000])])[0]
tip = np.array([668, 1060.0])
v = (tip - h) / np.hypot(*(tip - h))
n_ = np.array([-v[1], v[0]]) * 12
b0 = h - v * 90
s.fill([b0 - n_, b0 + n_, tip + n_ * 0.4, tip - n_ * 0.4], YELLOW, SAME, 8, 0)
paste(s, P_, MP)
s.fill(
    [h - n_ * 1.1 - v * 2, h + n_ * 1.1 - v * 2, h + n_ * 1.05 + v * 60, h - n_ * 1.05 + v * 60], YELLOW,
    SAME, 0, 0,
)
s.stroke(np.array([h - n_, h - n_ + v * 60]), 7)
s.stroke(np.array([h + n_, h + n_ + v * 60]), 7)
s.line([tip, tip + [6, 60], tip + [0, 130]], 4.5)
cx, cy = tip + [0, 130]
fan(s, (cx - 14, cy + 30), (cx + 14, cy + 30), (cx - 50, cy - 40), (cx + 50, cy - 40), GREEN, 0.2, 4, 7)
s.fill(
    [
        (cx - 34, cy + 24), (cx + 34, cy + 24), (cx + 30, cy + 90), (cx + 4, cy + 190), (cx - 4, cy + 190),
        (cx - 30, cy + 90),
    ],
    ORANGE, SAME, 9, 2,
)
s.line([(cx - 22, cy + 70), (cx + 4, cy + 76)], 4)
s.line([(cx - 2, cy + 110), (cx + 16, cy + 106)], 4)
for q_ in SHIFTS:
    SHIFTS[q_] = (SHIFTS[q_][0] * 0.7, SHIFTS[q_][1] * 0.7)
print_sheet(s, "02a_horse_in_a_bowl", seed=3)
