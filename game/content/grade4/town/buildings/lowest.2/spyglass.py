"""Sharp Spyglass: a brass one on three pencil legs, for looking over the yard."""

LIFE = dict(does="stargaze", at=(1.2, 1.5, 6.76), face="right")


def draw(k):
    x, y, z = 1.82, 2.0, 6.76
    for a, b in ((x - .35, x), (x + .35, x)):
        k.leaning("yellow", a, z, b, z + .8, y, .14, .16)
    k.box("black", x, y + .3, z, .12, .12, .8)
    k.leaning("brass", x - .5, z + .75, x + .35, z + 1.35, y - .1, .34, .34)
    k.leaning("teal", x + .3, z + 1.3, x + .55, z + 1.5, y - .14, .46, .42)
