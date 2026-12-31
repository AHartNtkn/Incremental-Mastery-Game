"""Straw Telescope: a striped drinking straw on three cocktail sticks, to look at the stars from the top of the bar."""
import math

LIFE = dict(does="stargaze", at=(-.65, .55, 6.85), face="right")


def draw(k):
    x, z = .36, 6.84
    for dx in (-.34, .34):
        k.leaning("lightwood", x + dx, z, x, z + .85, .45, .14, .14)
    k.box("lightwood", x, .75, z, .14, .14, .85)
    x0, z0, x1, z1 = -.08, z + .72, .98, z + 1.62
    for i in range(5):
        a, b = i / 5, (i + 1) / 5
        k.leaning("white" if i % 2 else "red", x0 + (x1 - x0) * a, z0 + (z1 - z0) * a, x0 + (x1 - x0) * b, z0 + (z1 - z0) * b, .3, .36, .36)
    k.disc("brass", x1, .22, z1, .3, .4)
    k.disc("window", x1, .18, z1, .17, .1)
    k.ball("yellow", x1 + .12, .5, z1 + .85, .16, no_shadow=True)   # the first star
    for dx, dz in ((-.26, 0), (.26, 0), (0, -.3), (0, .3)):
        k.ball("yellow", x1 + .12 + dx, .5, z1 + .85 + dz, .08, no_shadow=True)
