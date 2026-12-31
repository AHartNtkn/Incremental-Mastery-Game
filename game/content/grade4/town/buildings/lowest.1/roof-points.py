"""A crown of sharpened pencil points along the roof's front, on either side of the gable."""


def draw(k):
    for x in (-1.88, 1.08):
        k.box("red", x, -.14, 7.38, .98, .3, .2)
        for dx in (-.25, .25):
            k.cone("yellow", x + dx, .05, 7.58, .27, .12, .28)
            k.cone("black", x + dx, .05, 7.86, .13, 0, .14)
