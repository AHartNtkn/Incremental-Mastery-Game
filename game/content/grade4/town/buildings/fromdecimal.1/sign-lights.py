"""A row of lamps in a golden frame over the fraction."""


def draw(k):
    for z, h in ((4.86, .26),):
        k.box("yellow", 2.3, -.24, z, 3.3, .08, h)
        for i in range(6):
            k.box("white", .95 + i * .54, -.27, z + .07, .18, .02, .14, no_shadow=True)
    for x in (.73, 3.87):
        k.box("yellow", x, -.24, 3.4, .18, .08, 1.46)
