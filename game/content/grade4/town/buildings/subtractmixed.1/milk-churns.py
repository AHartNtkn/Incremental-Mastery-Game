"""Two tin milk churns waiting by the door."""


def draw(k):
    for x in (-4.45, -3.6):
        k.cyl("metal", x, -1.6, 0, .38, .7)
        k.cyl("blue", x, -1.6, .42, .4, .14)
        k.cone("metal", x, -1.6, .7, .38, .18, .22)
        k.cyl("metal", x, -1.6, .92, .18, .16)
        k.cyl("metal", x, -1.6, 1.08, .28, .12)
