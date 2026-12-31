"""Eraser Balls: three big rubber ones in a rack, to take out and throw: red, blue and yellow."""

LIFE = dict(does="ball", out=True)


def draw(k):
    x, y = -2.9, -.85
    k.box("darkwood", x, y - .2, 0, .72, .5, .16)
    for i, (mat, colour) in enumerate((("red", "#ff7a62"), ("blue", "#7bb4e0"), ("yellow", "#ffdd00"))):
        z = .46 + .62 * i
        k.ball(mat, x, y, z, .3, colour=colour)
        k.ball("white", x - .11, y - .25, z + .12, .09, no_shadow=True)
    for side in (-.33, .33):
        k.box("metal", x + side, y, 0, .1, .1, 1.95)
