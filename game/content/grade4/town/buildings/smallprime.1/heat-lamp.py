"""A great orange shade over the bulb, shining down on whoever is under it."""


def draw(k):
    k.at(0, 0, .5)
    k.cone("orange", 0, 2.0, 8.55, 1.5, .45, 1.6)
    k.cyl("orange", 0, 2.0, 10.1, .34, .25)
    k.ball("lamp", 0, .9, 8.35, .62, no_shadow=True)
    for x0, z0, x1, z1 in ((-.8, 8.0, -1.4, 7.6), (.8, 8.0, 1.4, 7.6), (-.8, 8.55, -1.4, 8.55), (.8, 8.55, 1.4, 8.55)):
        k.leaning("cheese", x0, z0, x1, z1, .4, .36, .06, no_shadow=True)
