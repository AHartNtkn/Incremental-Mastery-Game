"""A stand of spectacles to try on: a purple pair and a blue pair."""


def draw(k):
    x = -4.36
    k.box("darkwood", x, -1.2, 0, .9, .5, .18)
    k.box("lightwood", x, -1.05, 0, .22, .18, 2.0)
    for z, mat in ((.75, "purple"), (1.85, "blue")):
        for side in (-.27, .27):
            k.disc(mat, x + side, -1.2, z, .35, .1)
            k.disc("white", x + side, -1.23, z, .2, .02)
        k.box(mat, x, -1.21, z, .2, .06, .14)
