"""Crackers laid edge to edge, the whole length of the front."""


def draw(k):
    def lay():
        for i in range(7):
            x = -4.2 + i * 1.4
            k.box("crust", x, -2.0, 0, 1.38, 1.97, .1)
            k.box("bread", x, -1.86, .1, 1.1, 1.69, .06)
            for dx in (-.25, .25):
                for y in (-1.45, -.7):
                    k.box("crust", x + dx, y, .16, .16, .16, .03)
    k.on_ground(lay)
