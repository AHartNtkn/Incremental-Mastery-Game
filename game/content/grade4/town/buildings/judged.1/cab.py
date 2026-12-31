ORANGE = "#ff9a1f"


def draw(k):
    """The driver's cab, with its big window, its roof and the flashing lamp."""
    k.box("yellow", -2.9, .2, 3.6, 2.4, 1.2, 2.6, colour=ORANGE)
    k.box("cream", -2.9, .12, 3.9, 2.05, .1, 2.1)
    k.box("window", -2.9, .06, 4.05, 1.75, .1, 1.8)
    k.box("yellow", -2.9, 0, 4.05, .18, .1, 1.8, colour=ORANGE)
    k.box("metal", -2.9, .05, 6.2, 2.65, 1.35, .32)
    k.cyl("red", -2.9, .6, 6.52, .34, .45)
    k.ball("lamp", -2.9, .6, 7.0, .3)
