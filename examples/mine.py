"""The smallest absurd print: a dragon who has found the moon. Change the numbers."""

from lunaire import *

s = Sheet(RED)  # a red sky
s.fill([(-60, 1900), (3900, 1900), (3900, 2500), (-60, 2500)], YELLOW, n=0)  # the ground
s.ellipse(2500, 800, 480, 480, 0, CREAM, 12)  # a moon
sleeping_face(s, 2500, 800, 450)  # which sleeps, of course

spine = [(1250, 700), (900, 380), (480, 600), (560, 1250), (1300, 1620), (2300, 1500), (2900, 1720), (3500, 1500)]
s.tube(spine, [130, 150, 160, 160, 150, 120, 70, 14], GREEN, shade=DARK_GREEN, belly=YELLOW, scales=64, lw=11)
dragon_head(s, scale_and_move(0.72, 1130, 540))

paste(s, princess(), place(0.42, 3150, 2260, 0, 560, 2360))  # scale, where, angle, and the point that lands there
print_sheet(s, "mine")  # badly, on purpose
