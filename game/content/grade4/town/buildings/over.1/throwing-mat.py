"""The mat to throw from: blue, with a thick red throwing line and three pairs of footprints behind it."""


def draw(k):
    def mat():
        k.box("blue", 0, -1.98, 0, 7.6, 1.33, .05)
        k.box("red", 0, -.98, 0, 7.6, .29, .09)
        for x in (-2.4, 0, 2.4):
            for s in (-1, 1):
                k.box("cream", x + s * .3, -1.57, 0, .3, .43, .08)        # sole
                k.box("cream", x + s * .3, -1.93, 0, .2, .22, .08)        # heel
    k.on_ground(mat)
