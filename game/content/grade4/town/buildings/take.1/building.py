"""Take.1: the beaver's block mill, its first day. A ten rod in its teeth: five still joined, five gnawed off and tumbling."""


def cube(k, x, z, y=-1.1, join="cream"):
    """One block of the ten, with its join round it."""
    k.box(join, x, y, z, .96, .7, .96)
    k.box("cheese", x, y - .06, z, .82, .76, .98)


def draw(k):
    # a small plain hut under a plank roof
    k.box("darkwood", 0, 0, 0, 6.4, 3.0, 2.55)
    k.box("wood", 0, -.2, 2.55, 6.6, 3.4, .2)
    k.door(0, 0, w=1.3, h=1.8, mat="door")
    k.windows((-2.0, 2.0), 0, .7, 1.1, 1.1)
    # the flat tail
    for x, z, r in ((-3.1, 3.4, .55), (-3.7, 3.9, .85), (-4.05, 4.7, .9), (-4.1, 5.4, .65)):
        k.disc("cocoa", x, 1.4, z, r, .4)
    # the beaver: shoulders, a big round head, ears, face
    k.ball("cocoa", 0, 1.7, 3.5, 2.2, .85)
    k.ball("cocoa", 0, .9, 6.0, 2.25, .95)
    for s in (-1, 1):
        k.ball("cocoa", s * 1.75, .7, 7.75, .7)
        k.ball("wood", s * 1.75, .15, 7.75, .34)
        k.ball("white", s * .85, -1.05, 6.6, .48)
        k.ball("black", s * .85, -1.45, 6.65, .25)
        k.ball("bread", s * .62, -1.15, 5.45, .8, .85)
    k.ball("black", 0, -1.4, 5.95, .45, .75)
    # two great teeth biting the end of the rod
    k.box("black", 0, -1.88, 3.85, 1.4, .05, 1.2)
    for s in (-1, 1):
        k.box("white", s * .37, -1.97, 3.85, .56, .08, 1.2)
    # five still joined
    for i in range(5):
        cube(k, -4.86 + i * .96, 3.15, join="crust")
    # and five loose ones: the ten is all still there
    for x, z, y in ((1.95, 3.35, -1.1), (3.5, 2.9, -1.1), (2.9, 1.3, -1.4), (2.35, 0, -1.8), (4.15, 0, -1.5)):
        cube(k, x, z, y)
