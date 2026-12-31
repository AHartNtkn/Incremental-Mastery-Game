ORANGE = "#ff9a1f"


def draw(k):
    """The heavy tail that stops the digger tipping over, painted with warning stripes."""
    k.disc("black", -4.3, .1, 2.2, .66, .5)
    k.box("black", -4.15, .1, 1.52, .3, .5, 1.68)
    k.box("black", -4.45, .1, 2.2, .9, .5, 1.0)
    for z in (1.75, 2.45):
        k.leaning("lamp", -4.8, z, -4.1, z + .55, .04, .34, .06)
