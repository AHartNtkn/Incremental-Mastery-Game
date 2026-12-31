"""Two little bubble lamps at the corners of the front yard."""


def draw(k):
    for s in (-1, 1):
        x = s * 3.55
        k.cyl("orange", x, -.6, 0, .3, .2)
        k.cyl("metal", x, -.6, .2, .14, .7)
        k.ball("lamp", x, -.6, 1.2, .38)
