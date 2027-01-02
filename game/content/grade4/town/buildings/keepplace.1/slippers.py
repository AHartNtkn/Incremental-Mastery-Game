"""Six slippers in three pairs, one pair to each quilt."""


def draw(k):
    for c, mat in ((-2.75, "red"), (-1.95, "teal"), (-1.15, "purple")):
        for s in (-.18, .18):
            k.box(mat, c + s, -1.8, 0, .3, .75, .14)
            k.rod(mat, c + s, -1.56, .14, .2, .3)
            k.ball("white", c + s, -1.56, .38, .12)
