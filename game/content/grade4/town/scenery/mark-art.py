"""A mobile of paper shapes."""


def draw(k):
    k.cyl("lightwood", 0, .6, 0, .7, .3)
    k.cyl("lightwood", 0, .6, .3, .13, 4)
    k.box("darkwood", 0, .55, 4.2, 3, .14, .16)
    for x, z, m in ((-1.4, 2.6, "orange"), (-.6, 3.1, "teal"), (.7, 2.4, "pink"), (1.4, 3, "purple")):
        k.box("black", x, .6, z + .6, .06, .06, 4.2 - z - .6)
    k.box("orange", -1.4, .5, 2.3, .8, .12, .8)
    k.disc("teal", -.55, .5, 3.1, .42, .12)
    k.gable("pink", .7, .5, 2, .95, .12, .9)
    k.disc("purple", 1.4, .5, 3.1, .42, .12)
