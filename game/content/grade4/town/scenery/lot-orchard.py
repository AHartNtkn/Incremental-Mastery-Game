"""Apple trees, and a basket of what has been picked."""


def draw(k):
    for x, y in ((-2.7, 2.6), (.1, 2.9), (2.8, 2.5)):
        k.tree(x, y, size=.95)
        for dx, dz in ((-.6, 2), (.5, 2.4), (.1, 1.6)):
            k.ball("apple", x + dx, y - 1.05, dz, .17)
    k.cone("lightwood", -.9, .6, 0, .5, .7, .7)
    for dx in (-.3, .05, .35):
        k.ball("apple", -.9 + dx, .55, .8, .24)
    k.box("lightwood", 1.2, .7, 0, .16, .16, 2)
    k.box("lightwood", 1.8, .7, 0, .16, .16, 2)
    for z in (.4, .9, 1.4):
        k.box("lightwood", 1.5, .72, z, .6, .1, .12)
