"""Red wellies, ready for the rain."""


def draw(k):
    for x in (-5.6, -4.75):
        k.box("red", x + .16, -1.7, 0, .6, .55, .34)
        k.cyl("red", x, -1.35, .25, .26, .72)
        k.cyl("black", x, -1.35, .97, .18, .03)
