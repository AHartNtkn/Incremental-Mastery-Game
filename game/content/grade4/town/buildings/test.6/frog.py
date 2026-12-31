"""The great orange frog, leapt onto the top of the calendar."""


def draw(k):
    z = 7.2
    k.at(0, .55)
    for s in (-1, 1):   # hind legs folded, knees up and out, long smooth feet over the edge
        k.ball("orange", 1.15 * s, .15, z + .95, .48, 1.25)
        k.ball("orange", 1.15 * s, -.3, z + .38, .46, .75)
        k.rod("orange", 1.22 * s, -.85, z + .14, .2, .65)
        for dx in (.9, 1.54):
            k.ball("orange", dx * s, -.85, z + .14, .2)
    k.ball("orange", 0, .25, z + 1.2, 1.3, .92)
    k.ball("cream", 0, -.55, z + .5, .62, .7)
    for s in (-1, 1):
        k.ball("orange", .76 * s, -.2, z + 2.3, .72)
        k.ball("white", .76 * s, -.72, z + 2.4, .5)
        k.ball("black", .7 * s, -1.17, z + 2.37, .24)
        k.ball("red", 1.0 * s, -.95, z + 1.4, .18)
        k.ball("orange", .42 * s, -.85, z + .3, .22, 1.5)   # the front legs
        k.ball("orange", .45 * s, -1.05, z + .1, .22)
    k.box("darkwood", 0, -1.4, z + 1.28, 1.5, .05, .14)   # a wide mouth, turned up at its corners
    for s in (-1, 1):
        k.box("darkwood", .8 * s, -1.4, z + 1.42, .16, .05, .14)
        k.ball("darkwood", .18 * s, -1.3, z + 1.8, .08)
    k.at(0, 0)
