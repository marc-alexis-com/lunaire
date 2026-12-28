import cv2
import numpy as np

from _buildings import *

s = Sheet(RED)
GY = 1900
ground(s, GY)
x0, x1, y0, y1 = 1840, 3240, 620, 2010
s.ellipse((x0 + x1) / 2 + 30, 2092, 820, 34, 0, BROWN, 0)
for x in (x0 + 60, x1 - 150):
    s.fill(
        [(x - 10, 1990), (x + 110, 1990), (x + 95, 2060), (x + 110, 2100), (x - 10, 2100), (x + 5, 2060)],
        YELLOW, SAME, 10, 1,
    )
box(s, SAME, x0, y0, x1, y1, PINK, 12)
box(s, SAME, x0 - 45, y1 - 20, x1 + 45, y1 + 34, YELLOW, 11)
CX = (x0 + x1) / 2
cw = 600
rh = 560
gx = [x0 + 65, x1 - 65 - cw]
gy = [735, 1345]
# --- the roof, with an attic window that looks
T = at(1, CX, 0)
roof(s, T, 190, y0 + 60, 560, 1000, GREEN, DARK_GREEN, 1.1, RED, 16)
s.ellipse(CX, 415, 132, 112, 0, RED, 11)
s.fill(
    [
        (CX - 108, 418), (CX - 55, 360), (CX, 342), (CX + 55, 360), (CX + 108, 418), (CX + 55, 462),
        (CX, 475), (CX - 55, 462),
    ],
    CREAM, SAME, 10, 2,
)
s.ellipse(CX - 34, 412, 50, 50, 0, BLUE, 8)
s.ellipse(CX - 34, 412, 24, 24, 0, BLACK, 0)
s.ellipse(CX - 48, 396, 9, 9, 0, CREAM, 0)


def front(x, y, w, h, c=LIGHT_BLUE):
    box(s, SAME, x, y, x + w, y + h, c, 11)
    box(s, SAME, x + 30, y + 30, x + w - 30, y + h - 30, c, 6)
    s.ellipse(x + w / 2, y + h / 2 - 8, 30, 24, 0, YELLOW, 8)
    arc_line(s, x + w / 2, y + h / 2 + 14, 46, 46, 10, 170, 11)


def back(x, y, sea=True, ex=48, pull=330, depth=215):
    """opening + sea seen between the wall and the drawer front; returns the rect of the front"""
    box(s, SAME, x, y, x + cw, y + rh, NAVY, 11)
    if sea:
        t = np.linspace(0, 1, 70)
        a = np.stack([x + cw * t, y + depth + 10 * np.sin(t * 22)], 1)
        s.fill(np.vstack([a, [(x + cw + ex, y + pull + 30), (x - ex, y + pull + 30)]]), BLUE, SAME, 9, 0)
        for u, v, w in ((0.2, 0.4, 45), (0.75, 0.35, 55), (0.5, 0.6, 40)):
            xx, yy = x + cw * u, y + depth + (pull - depth) * v + 8
            s.line(
                [(xx - w, yy), (xx - w * 0.3, yy - 7), (xx + w * 0.3, yy + 6), (xx + w, yy - 2)],
                5.5,
                c=LIGHT_BLUE,
            )
    return (x - ex, y + pull, cw + 2 * ex, rh - 330)


def waves(r):  # scalloped foam against the drawer front
    x, y, w, h = r
    n = 9
    un = np.zeros((H, W), np.uint8)
    for i in range(n + 1):
        cv2.ellipse(
            un,
            (int(x + 8 + (w - 16) * i / n), int(y + 2)),
            (int(w / n * 0.62), 30), 0, 0, 360, 255, -1, cv2.LINE_AA,
        )
    un[int(y + 4) :] = 0
    s.ink(un.astype(np.float32) / 255, CREAM)
    s.lines = np.maximum(
        s.lines,
        blur(
            (
                cv2.morphologyEx(
                    (un > 127).astype(np.uint8),
                    cv2.MORPH_GRADIENT,
                    cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)),
                )
                > 0
            ).astype(np.float32),
            1.4,
        ),
    )


# upper right : the moon put away for the night, and the tail
x, y = gx[1], gy[0]
r = back(x, y)
s.tube(
    [
        (3020, 1050), (3010, 900), (3110, 810), (3280, 860), (3370, 1010), (3500, 1070), (3620, 960),
        (3570, 810), (3460, 830),
    ],
    [64, 66, 64, 57, 47, 37, 26, 15, 8],
    GREEN,
    shade=DARK_GREEN,
    belly=YELLOW,
    rings=56,
    scales=52,
    lw=11,
    ringw=4.5,
    side=1,
)
mx, my, mr = x + 235, y + 222, 192
s.ellipse(mx, my, mr, mr, 0, CREAM, 11)
s.ellipse(mx - 110, my - 95, 26, 18, 20, PALE, 5)
s.ellipse(mx + 105, my - 110, 22, 15, 20, PALE, 5)
sleeping_face(s, mx, my - 35, mr * 0.9, 0.8, mouth="smile")
waves(r)
front(*r)
# lower right : the knight at sea
x, y = gx[1], gy[1]
r = back(x, y)
paste(s, knight(), place(0.275, x + cw / 2, y + 22, -4, 3150, 600), kw=3)
waves(r)
front(*r)
# upper left : the dragon
r = back(gx[0], gy[0])
sp = [
    (2260, 1130), (2240, 960), (2060, 890), (1800, 960), (1540, 1180), (1230, 1220), (980, 1030),
    (890, 770), (870, 500),
]
s.tube(
    sp, [118, 120, 126, 134, 140, 138, 130, 120, 108], GREEN,
    side=1,
    shade=DARK_GREEN,
    belly=YELLOW,
    rings=66,
    scales=64,
    lw=11,
    ringw=5.0,
)
waves(r)
front(*r)


def H_(p):
    p = np.asarray(p, float)
    return at(0.92, 1050, 238, 8)(p * [-1, 1])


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
# lower left : the one she opens, it overflows
r = back(gx[0], gy[1])
waves(r)
front(*r)
fx, fy, fw, fh = r
wx = fx + fw * 0.76
px, py = wx + 20, 2190
un = np.zeros((H, W), np.uint8)
for i in range(26):
    a = 2 * np.pi * i / 26
    cv2.ellipse(
        un, (int(px + 265 * np.cos(a)), int(py + 48 * np.sin(a))), (44, 25), 0, 0, 360, 255, -1, cv2.LINE_AA
    )
cv2.ellipse(un, (int(px), int(py)), (265, 48), 0, 0, 360, 255, -1)
s.ink(un.astype(np.float32) / 255, CREAM)
s.lines = np.maximum(
    s.lines,
    blur(
        (
            cv2.morphologyEx(un, cv2.MORPH_GRADIENT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
            > 127
        ).astype(np.float32),
        1.4,
    ),
)
s.ellipse(px, py, 255, 44, 0, BLUE, 0)
L_ = smooth(
    [(wx - 75, fy - 22), (wx - 80, fy + 30), (wx - 62, fy + 220), (wx - 70, 2060), (wx - 110, 2185)], False, 3
)
R_ = smooth(
    [(wx + 75, fy - 22), (wx + 80, fy + 30), (wx + 72, fy + 220), (wx + 85, 2060), (wx + 140, 2185)], False, 3
)
s.ink(s.mask(np.vstack([L_, R_[::-1]])), BLUE)
s.stroke(L_[2:], 10)
s.stroke(R_[2:], 10)
for u, c in ((0.25, CREAM), (0.5, LIGHT_BLUE), (0.75, CREAM)):
    s.line((L_ * (1 - u) + R_ * u)[3:-3], 6, c=c, n=0)
for d in (-150, 40, 190):
    s.line([(px + d - 45, py + 18), (px + d - 10, py + 10), (px + d + 45, py + 19)], 5, c=CREAM)
# --- she holds the ribbon of the drawer
sc = 0.62
MP = place(sc, 1440, 2215, 0, 560, 2370)
shadow(s, 1390, 2221, 275, 19)
h = apply(MP, [(762, 1560)])[0]
kx, ky = fx + fw / 2, fy + fh / 2 + 30
s.line([h, (h + [kx, ky]) / 2 + [0, 60], (kx, ky)], 6.5)
paste(s, princess(True), MP)
small_ink(0.7)
print_sheet(s, "14c_house_of_drawers", seed=9)
