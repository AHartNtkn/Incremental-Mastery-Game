"""Four great sticks of chalk holding up the stage."""


def draw(k):
    for x in (-4.2, -1.55, 1.55, 4.2):
        k.cyl("pinkchalk" if abs(x) > 2 else "chalk", x, 0, 0, .29, 2.1)
        k.cyl("bluechalk", x, 0, 0, .33, .3)
