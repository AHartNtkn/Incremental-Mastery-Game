"""Undo multiplying: an eraser tram that rubs out the chalk line it came along."""


def draw(k):
    k.box("eraser", 0, 0, 0, 7.4, 3.6, 2.3)
    k.box("lightwood", 0, .5, 2.3, 6.8, 2.6, .8)
    k.box("red", 0, .4, 2.65, 7, 2.8, .24)
    for x in (-3, -.2, 1.2, 2.6):
        k.disc("black", x, -.12, .32, .42, .3)
        k.disc("metal", x, -.16, .32, .18, .1)
    k.door(-2.2, 0, w=1.2, h=1.65, mat="yellow")
    k.windows((-.2, 1.2, 2.6), 0, .95, .8, .9)
    k.rod("wood", 0, 1.8, 3.4, .5, 5.4)
    k.cyl("metal", 0, 1.8, 3.8, .16, 1.6)
    k.box("metal", 0, 1.6, 5.3, 1.8, .4, .2)

    def line():
        k.box("chalk", 3.4, -1.25, 0, 1.8, .24, .05)
        for i, w in enumerate((.6, .35, .2)):
            k.box("chalk", 1.9 - .95 * i, -1.25, 0, w, .24, .05)
    k.on_ground(line)
