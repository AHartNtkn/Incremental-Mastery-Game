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
    k.ball("cream", 0, -.62, z + .65, .72, .75)   # the pale throat
    for s in (-1, 1):
        k.ball("orange", .76 * s, -.2, z + 2.25, .66)
        k.ball("white", .76 * s, -.7, z + 2.32, .4)
        k.ball("black", .72 * s, -1.08, z + 2.3, .19)
    k.box("darkwood", 0, -1.45, z + 1.3, 1.3, .05, .15)   # one wide smile
    for s in (-1, 1):
        k.box("darkwood", .75 * s, -1.45, z + 1.45, .2, .05, .15)
        k.box("darkwood", .95 * s, -1.45, z + 1.6, .2, .05, .15)
    k.at(0, 0)
