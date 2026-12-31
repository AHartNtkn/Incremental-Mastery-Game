"""A pink eraser in its shiny ferrule on the end of each pencil."""


def draw(k):
    for x, n in ((-.9, 3), (.9, 2)):
        z = 6.6 + n * 1.15
        k.cyl("metal", x, 1.5, z, .7, .18)
        k.cyl("pink", x, 1.5, z + .18, .65, .5)
