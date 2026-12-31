"""Picnic in Thirds: a table under a parasol cut in three equal parts, two of them red."""
import math

LIFE = dict(does="picnic", at=(1.15, -1.1, 0), face="right")


def draw(k):
    cx, cy, cz, r = 2.1, -.55, 2.05, .78
    k.cyl("wood", cx, -.35, 0, .1, 2.0)
    # a picnic table with a bench to each side of the pole
    for x in (cx - .5, cx + .5):
        k.box("wood", x, -.95, 0, .16, .3, .45)
    k.box("lightwood", cx, -1.05, .45, 1.55, .6, .16)
    k.box("wood", cx, -1.18, .15, 1.6, .16, .12)
    k.cyl("blue", cx - .45, -.8, .61, .12, .25)
    k.cyl("white", cx + .15, -.8, .61, .28, .06)
    k.ball("cheese", cx + .15, -.8, .72, .14)
    # the parasol, tipped toward us against the sun
    for i in range(-9, 9):
        for j in range(-9, 9):
            u, v = (i + .5) * .1, (j + .5) * .1
            q = math.hypot(u, v)
            if q > r:
                continue
            a = math.degrees(math.atan2(v, u)) % 360
            mat, colour = ("yellow", "#ffdd00") if 210 <= a < 330 else ("red", "#ff7a62")
            if any(abs((a - b + 180) % 360 - 180) * math.pi / 180 * q < .09 for b in (90, 210, 330)):
                mat, colour = "cream", "#faf3e0"
            k.box(mat, cx + u, cy + .707 * v, cz + .707 * v, .1, .1, .1, colour=colour, no_shadow=True)
    k.ball("brass", cx, cy - .1, cz + .12, .13)
