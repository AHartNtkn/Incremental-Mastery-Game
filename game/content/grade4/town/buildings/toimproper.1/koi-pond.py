"""A little pond of orange koi beside the boardwalk."""


def draw(k):
    def lay():
        for x, y, r in ((-3.0, -1.05, .85), (-2.4, -1.1, .72)):
            k.cyl("metal", x, y, 0, r, .12)
        for x, y, r in ((-3.0, -1.05, .66), (-2.4, -1.1, .54)):
            k.cyl("water", x, y, 0, r, .15)
        for x, y, d in ((-3.05, -1.3, 1), (-2.45, -.8, -1)):
            k.box("orange", x, y, .15, .55, .26, .04)
            k.box("orange", x - .38 * d, y - .08, .15, .22, .42, .04)
            k.box("white", x + .12 * d, y + .04, .18, .2, .18, .04)
        k.ball("leaf", -2.2, -1.4, .15, .24, .3)
    k.on_ground(lay)
