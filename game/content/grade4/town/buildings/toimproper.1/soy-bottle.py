"""A bottle of soy sauce with a red cap."""


def draw(k):
    x, y = 3.38, .55
    k.cyl("black", x, y, 3.85, .42, 1.3)
    k.cyl("white", x, y, 4.2, .44, .6)
    k.disc("red", x, y - .47, 4.5, .17, .06)
    k.cone("black", x, y, 5.15, .42, .18, .4)
    k.cyl("red", x, y, 5.55, .28, .4)
