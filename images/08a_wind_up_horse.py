from _machines import *

s = Sheet(YELLOW)
GY = 1900
s.fill([(-60, GY), (3900, GY), (3900, 2500), (-60, 2500)], RED, SAME, 11, 0)
# cloud, wound up too
key(s, 1040, 475, 0.34, -8, L=330)
eyecloud(s, 760, 500, 190, 0.10)
# horse on a toy trolley
MK = place(1.0, 2000, 2020, 0, 3400, 2210)
g = lambda x, y: apply(MK, [(x, y)])[0]
s.ellipse(1960, 2255, 760, 30, 0, BROWN, 0)
for x in (1600, 2380):
    s.ellipse(x, 2160, 98, 98, 0, CREAM, 12)
    s.ellipse(x, 2160, 34, 34, 0, BLUE, 9)
s.fill([(1330, 2015), (2600, 2015), (2600, 2115), (1330, 2115)], GREEN, SAME, 12, 0)
s.tone([(1336, 2080), (2594, 2080), (2594, 2110), (1336, 2110)], DARK_GREEN, SAME, 0)
x, y = g(3590, 1330)
key(s, x, y, 1.05, -5, L=470)
paste(s, knight(), MK)
# little run-down dragon, on its back
MD = place(0.30, 3270, 2210, 0, 1450, 760, fy=-1)
s.ellipse(3270, 2212, 300, 18, 0, BROWN, 0)
paste(s, dragon(), MD, kw=3)
# princess with her own key
MP = place(0.62, 520, 2215, 0, 560, 2390)
s.ellipse(540, 2216, 250, 18, 0, BROWN, 0)
x, y = apply(MP, [(515, 1520)])[0]
key(s, x, y, 0.30, 184, L=330)
paste(s, princess(), MP)
soft()
print_sheet(s, "08a_wind_up_horse", seed=3)
