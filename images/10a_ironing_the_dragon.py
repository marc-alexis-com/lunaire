import numpy as np

from _housework import *

s = Sheet(RED)
GY = 1850
BT = 1560
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], YELLOW, SAME, 11, 0)
# the moon is the socket
MX, MY, MR = 430, 440, 250
moon(s, MX, MY, MR, mouth=None)
# princess
P = princess()
MP = place(1.2, 1190, 1235, 0, 770, 1560)
s.ellipse(870, 2246, 560, 28, 0, BROWN, 0)
s.ellipse(2050, 2275, 900, 26, 0, BROWN, 0)
# board legs (behind)
for a, b in [((1200, 1600), (2500, 2260)), ((2500, 1600), (1250, 2260))]:
    s.line([a, b], 24, n=0)
    s.line([a, b], 15, c=LIGHT_BLUE, n=0)
    s.ellipse(b[0], b[1], 44, 24, 0, BLACK, 0)
s.ellipse(1862, 1935, 24, 24, 0, YELLOW, 8)
paste(s, P, MP)
# board
s.fill(
    [
        (560, BT), (640, BT - 26), (3000, BT - 26), (3160, BT - 6), (3230, BT + 22), (3150, BT + 56),
        (3000, BT + 70), (640, BT + 70), (560, BT + 44),
    ],
    LIGHT_PINK, SAME, 12, 1,
)
for x in range(700, 3100, 150):
    s.tone([(x, BT - 20), (x + 60, BT - 20), (x + 60, BT + 64), (x, BT + 64)], CREAM, SAME, 0)
s.line([(600, BT + 26), (3180, BT + 26)], 4, n=0)
# round dragon, all crumples, looking back at the iron
sp = [
    (1900, 1420), (2080, 1420), (2200, 1290), (2330, 1310), (2420, 1430), (2560, 1430), (2660, 1270),
    (2800, 1270), (2900, 1420), (3080, 1440), (3260, 1370), (3400, 1180), (3440, 900), (3330, 620),
    (3120, 500), (2980, 520),
]
s.tube(
    sp, [70, 125, 125, 125, 130, 130, 130, 130, 130, 130, 130, 130, 130, 125, 120, 115], GREEN, DARK_GREEN,
    lw=12,
    scales=62,
    belly=None,
    cap=False,
    side=1,
    ringw=4,
)
WM = place(0.62, 2760, 1190, 14, 1610, 1480)
right_wing(s, lambda p: apply(WM, p), 9)
HM = np.float32([[-0.92, 0, 3230], [0, 0.92, 300]])
dragon_head(s, lambda p: apply(HM, p), 1.1)


# ironed dragon: a cloth over the end of the board
def zig(top):
    pass


s.fill(
    [(330, BT - 70), (420, BT - 92), (2060, BT - 92), (2010, BT - 26), (700, BT - 26), (420, BT - 20)],
    GREEN, SAME, 11, 0,
)
s.line([(700, BT - 58), (1990, BT - 58)], 4, n=0)
cl = [
    (330, BT - 74), (700, BT - 88), (712, 1700), (690, 1830), (640, 1960), (600, 2060), (566, 2170),
    (640, 2205), (520, 2330), (400, 2205), (474, 2170), (450, 2060), (400, 1950), (345, 1830), (322, 1700),
]
s.ellipse(520, 2342, 190, 18, 0, BROWN, 0)
q = s.fill(cl, GREEN, SAME, 12, 1)
m = s.mask(q)
scaleson(s, m, 300, 740, 1480, 2150, 66)
s.fill([(566, 2170), (640, 2205), (520, 2330), (400, 2205), (474, 2170)], DARK_GREEN, SAME, 11, 1)
b = s.fill(
    [
        (440, BT - 80), (600, BT - 84), (604, 1700), (590, 1840), (556, 1980), (530, 2150), (510, 2150),
        (490, 1980), (452, 1840), (436, 1700),
    ],
    YELLOW, SAME, 8, 1,
)
for y in range(1530, 2130, 46):
    s.line([(440 + max(0, y - 1700) * 0.13, y), (520, y + 9), (602 - max(0, y - 1700) * 0.15, y)], 5)
# flat wings pressed on the cloth, like a print
for sg in (-1, 1):
    s.fill(
        np.array(
            [
                (520 + sg * 100, 1650), (520 + sg * 330, 1590), (520 + sg * 300, 1680),
                (520 + sg * 350, 1740), (520 + sg * 260, 1760), (520 + sg * 250, 1830),
                (520 + sg * 110, 1790),
            ]
        ),
        DARK_GREEN, SAME, 10, 1,
    )
    s.ellipse(520 + sg * 225, 1688, 60, 18, -sg * 14, PINK, 8)
# steam
for x, y, z in [(2260, 1010, 120), (2470, 860, 84), (2140, 830, 62)]:
    puff(s, x, y, z)
# the iron
IX = 1165
s.fill(
    [
        (IX, BT - 120), (IX + 20, 1290), (IX + 90, 1230), (IX + 420, 1225), (IX + 620, 1290),
        (IX + 780, 1400), (IX + 850, BT - 120),
    ],
    BLUE, SAME, 12, 2,
)
s.tone([(IX + 20, BT - 190), (IX + 780, BT - 190), (IX + 850, BT - 120), (IX, BT - 120)], NAVY, SAME, 1)
s.fill(
    [(IX - 20, BT - 150), (IX + 850, BT - 150), (IX + 890, BT - 90), (IX - 20, BT - 90)],
    LIGHT_BLUE, SAME, 12, 1,
)
s.tube(
    [
        (IX + 60, 1260), (IX - 10, 1160), (IX + 30, 1085), (IX + 200, 1070), (IX + 400, 1080),
        (IX + 470, 1140), (IX + 470, 1250),
    ],
    [34] * 7,
    YELLOW,
    None,
    rings=0,
    lw=11,
    cap=False,
)
sleeping_face(s, IX + 330, 1335, 125, 0.75, mouth="smile")
s.ellipse(IX + 600, 1365, 34, 34, 0, RED, 9)

# cord to the socket
c = [
    (IX + 455, 1190), (1720, 1130), (1760, 900), (1640, 640), (1480, 420), (1300, 300), (1170, 400),
    (1230, 520), (1370, 470), (1330, 320), (1100, 300), (850, 420), (MX + 110, MY + 118),
]
s.tube(c, [13] * 4, BLACK, None, rings=0, lw=2, cap=False, chunk=8)
mx, my = MX + 20, MY + 118
s.fill(
    [
        (mx + 4, my - 34), (mx + 80, my - 34), (mx + 130, my - 14), (mx + 130, my + 14),
        (mx + 80, my + 34), (mx + 4, my + 34),
    ],
    LIGHT_BLUE, SAME, 10, 1,
)
s.ellipse(mx, my, 17, 44, 0, BLACK, 6)
hd = cutfig(princess(), [(655, 1535), (790, 1535), (790, 1625), (655, 1625)])
paste(s, hd, MP)
print_sheet(s, "10a_ironing_the_dragon")
