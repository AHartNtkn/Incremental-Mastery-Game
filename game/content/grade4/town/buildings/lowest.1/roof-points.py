"""A crown of sharpened pencil points along the roof's front, on either side of the gable."""


def draw(k):
    for x in (-2.02, .32):
        k.box("red", x, -.14, 7.38, .76, .3, .2)
        for dx in (-.19, .19):
            k.cone("yellow", x + dx, .05, 7.58, .2, .09, .28)
            k.cone("black", x + dx, .05, 7.86, .13, 0, .14)
