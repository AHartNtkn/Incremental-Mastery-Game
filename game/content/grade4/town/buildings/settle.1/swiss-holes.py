"""Big round holes, as a proper cheese has."""


def draw(k):
    for x, z, r in ((-1.4, 2.1, .36), (1.4, 2.1, .36), (-2.15, .3, .19)):
        k.disc("cheese", x, -.05, z, r, .04, colour="#7c4d2e")
        k.disc("cheese", x + r * .1, -.08, z - r * .14, r * .76, .04, colour="#f08c20")
