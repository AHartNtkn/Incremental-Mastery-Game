"""Two big presents, tied up with the offcuts."""


def draw(k):
    for x, mat, tie in ((-2.7, "red", "white"), (2.7, "green", "yellow")):
        k.box(mat, x, -1.98, 0, 1.6, .6, 1.25)
        k.box(tie, x, -2.0, 0, .35, .62, 1.29)
        k.box(tie, x, -2.0, .5, 1.62, .62, .25)
        for side in (-1, 1):
            k.ball(tie, x + side * .35, -1.7, 1.38, .3, .8)
