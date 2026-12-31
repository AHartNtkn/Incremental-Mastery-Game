"""A tall glass jar of drinking water against the right wall."""


def draw(k):
    k.cyl("metal", 4.5, .5, 0, .5, .45)
    k.cyl("water", 4.5, .5, .45, .46, 2.9)
    for x, z in ((4.34, 1.1), (4.6, 1.9), (4.4, 2.7)):
        k.ball("bluechalk", x, .06, z, .15)
    k.cyl("glass", 4.5, .5, 3.35, .46, 1.3)
    k.cyl("metal", 4.5, .5, 4.65, .5, .2)
    k.cyl("teal", 4.5, .5, 4.85, .5, .4)
    k.ball("teal", 4.5, .5, 5.45, .24)
