"""The red carpet, with a golden post at each corner."""


def draw(k):
    k.on_ground(lambda: k.box("red", 0, -1.95, 0, 2.3, 1.5, .16))
    for s in (-1, 1):
        k.cyl("yellow", s * .95, -1.7, 0, .13, .9)
        k.ball("lamp", s * .95, -1.7, 1.0, .2)
