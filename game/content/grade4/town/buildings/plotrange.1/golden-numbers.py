"""Golden frames round the two number blocks."""


def draw(k):
    for x, z, low, high in ((-2.15, 3.0, 0, 2.4), (.5, 4.3, 0, 2.4)):
        for side in (-.95, .95):
            k.box("yellow", x + side, .22, z + low, .3, .03, high - low, colour="#ffeea2", no_shadow=True)
        k.box("yellow", x, .22, z, 2.2, .03, .3, colour="#ffeea2", no_shadow=True)
        k.box("yellow", x, .22, z + 2.1, 2.2, .03, .3, colour="#ffeea2", no_shadow=True)
