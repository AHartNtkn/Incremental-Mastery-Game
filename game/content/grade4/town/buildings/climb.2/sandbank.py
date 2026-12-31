"""A sandy river bank with reeds and pebbles, for the crocodile to rest its chin on."""


def draw(k):
    def bank():
        k.box("cork", .35, -1.95, 0, 6.6, .85, .1)
        for x in (-2.95, 3.65):
            k.cyl("cork", x, -1.52, 0, .43, .1)
        for x, y in ((-1.3, -1.6), (-.9, -1.45), (2.0, -1.55)):
            k.ball("metal", x, y, .1, .25, .6)

    k.on_ground(bank)
    for x in (-3.3, 4.0):
        for dx, h in ((-.25, .8), (0, 1.25), (.25, .95)):
            k.cyl("leaf", x + dx, -1.5, 0, .11, h)
        k.cyl("cocoa", x, -1.5, .95, .17, .45)
