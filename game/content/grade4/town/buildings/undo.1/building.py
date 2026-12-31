"""Undo adding: a claw arcade. Three balls were added to the ones inside, eight in all; the claws take the three back out."""


def draw(k):
    # the foot of the machine: the arcade you walk into
    k.box("lightwood", 0, 0, 0, 5.4, 2.4, 1.9)
    k.door(0, 0, h=1.6)
    # the glass case
    k.box("board", 0, 1.5, 2.1, 5.0, .3, 4.0)
    k.box("board", 0, .4, 1.9, 5.0, 1.9, .2)
    for s in (-1, 1):
        k.box("wood", s * 2.55, .3, 2.1, .26, 1.5, 4.0)
    # the five that stay
    for i in range(5):
        k.ball("chalk", -1.92 + .96 * i, .4, 2.72, .43)
    # the three the claws take back out, one each
    k.box("metal", 0, .25, 5.75, 4.4, .2, .2, no_shadow=True)
    for x in (-1.6, 0, 1.6):
        k.ball("yellow", x, .15, 4.05, .46, no_shadow=True)
        k.box("bluechalk", x, .2, 5.0, .2, .2, .85, no_shadow=True)
        k.ball("bluechalk", x, .05, 5.0, .24, no_shadow=True)
        for s in (-1, 1):
            path = ((.1, 5.0), (.6, 4.55), (.62, 4.0))
            for (ax, az), (bx, bz) in zip(path, path[1:]):
                k.leaning("bluechalk", x + s * ax, az, x + s * bx, bz, 0, .18, .25, no_shadow=True)
    # the sum
    k.box("wood", 0, .3, 6.1, 5.44, 1.5, .2)
    k.box("wood", 0, .4, 6.3, 5.44, .5, 1.6)
    k.box("board", 0, .3, 6.4, 4.7, .1, 1.5, text="?+3=8", ink="chalk", letter=2)
