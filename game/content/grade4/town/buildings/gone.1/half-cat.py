"""Half-Drawn Cat: it sat too near the eraser. Its tail is still only chalk."""
LIFE = dict(does="pet the cat", at=(.75, -.15, 3.16), face="right")


def draw(k):
    x, y, z = 1.6, -.1, 3.16
    k.ball("orange", x, y, z + .3, .46)
    k.ball("orange", x - .1, y - .22, z + 1.05, .42)
    for side in (-.4, .2):
        k.cone("orange", x + side, y - .22, z + 1.3, .2, .02, .48)
    for side in (-.28, .08):
        k.box("black", x + side, y - .74, z + 1.08, .14, .08, .18)
    k.ball("white", x - .1, y - .55, z + .82, .2)
    k.ball("white", x - .1, y - .36, z + .32, .24)
    for dx, dz in ((.52, .12), (.68, .42), (.7, .76), (.58, 1.06)):           # the tail, only drawn
        k.box("chalk", x + dx, y - .1, z + dz, .2, .2, .2, no_shadow=True)
