"""A pocket sharpener, with a curl of shavings coming off."""


def draw(k):
    k.box("metal", -.4, 1.2, 0, 3, 2, 1.8)
    k.gable("metal", -.4, 1.2, 1.8, 3, 2, .5, "x")
    k.disc("black", -.4, 1.14, .95, .62, .1)
    k.disc("yellow", -.4, 1.08, .95, .36, .1)
    for i in range(5):
        k.cone(("shavings", "yellow")[i % 2], 2.2 + .35 * i, 1.6 - .1 * i, .12 * (i % 2), .75 - .06 * i, .45, .35)
    k.bush(-3, 1)
