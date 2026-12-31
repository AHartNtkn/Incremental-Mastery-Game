"""Spin Wheel: six equal slices, four of them red, which is two of every three."""
import math

LIFE = dict(does="spin", at=(3.2, -1.1, 0), face="right")


def draw(k):
    # drawn taller than it is, so that the camera sees it round
    cx, cz, r, tall = 3.8, 1.5, .82, 1.35
    k.box("wood", cx, -.1, 0, .3, .25, cz)
    k.box("darkwood", cx, -.45, 0, 1.4, .7, .16)
    for i in range(-9, 9):
        for j in range(-13, 13):
            u, v = (i + .5) * .1, (j + .5) * .1 / tall
            q = math.hypot(u, v)
            if q > r:
                continue
            a = math.degrees(math.atan2(v, u)) % 360
            slice_ = int(a // 60)
            mat, colour = ("yellow", "#ffdd00") if slice_ in (1, 4) else ("red", "#ff8a60")
            if q > r - .11 or min(a % 60, 60 - a % 60) * math.pi / 180 * q < .045:
                mat, colour = "black", "#38343f"
            k.box(mat, cx + u, -.35, cz + (j + .5) * .1 - .05, .1, .22, .1, colour=colour, no_shadow=True)
    k.disc("metal", cx, -.55, cz, .2, .2)
    k.gable("black", cx, -.45, cz + r * tall + .1, .4, .2, .02)
    k.box("cream", cx, -.45, cz + r * tall + .1, .34, .2, .3)
