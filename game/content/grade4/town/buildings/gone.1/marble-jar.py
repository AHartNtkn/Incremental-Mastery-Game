"""Marble Jar: the chalk mark shows how full it was before the marbles went out to play."""
LIFE = dict(does="marbles", out=True)


def draw(k):
    x, y = -4.05, -1.18
    k.cyl("glass", x, y + .2, 0, .6, 1.15)
    k.cyl("brass", x, y + .2, 1.15, .46, .18)
    colours = ("red", "navy", "yellow", "green", "purple", "orange", "red")
    for i, (dx, z) in enumerate(((-.36, .16), (0, .16), (.36, .16), (-.18, .43), (.18, .43))):
        k.ball(colours[i], x + dx, y - .45, z, .21)
    for dx in (-.34, 0, .34):
        k.box("red", x + dx, y - .5, .86, .2, .08, .13)
    k.ball("red", x + .9, y + .1, .18, .18)
