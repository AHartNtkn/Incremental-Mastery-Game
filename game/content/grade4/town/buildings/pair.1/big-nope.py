"""A great bold cross over the middle hole."""


def draw(k):
    for y, t, mat, e in ((-.3, .75, "cream", .66), (-.36, .46, "red", .6)):
        k.leaning(mat, -e, 4.05 - e, e, 4.05 + e, y, t, .05, no_shadow=True)
        k.leaning(mat, -e, 4.05 + e, e, 4.05 - e, y - .02, t, .05, no_shadow=True)
