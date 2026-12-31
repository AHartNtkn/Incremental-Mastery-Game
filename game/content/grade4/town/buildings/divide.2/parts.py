"""The crayon works' measures and the pieces that more than one drawing uses."""

W, H = 7.0, 4.5
FRONT = H - .8                  # the front wall in the middle; it steps up to H at the shoulders
NOTCH = ((1.95, 3.5, .8), (1.7, 1.95, .65), (1.45, 1.7, .4), (1.15, 1.45, .15))     # from x, to x, above FRONT
TURN = ("red", "teal", "purple")
STUB, TALL = 2.0, 4.2
YELLOW = "#fffa28"


def crayon(k, mat, x, y, z, h, r=.25):
    k.cyl(mat, x, y, z, r, h)
    k.cyl("cream", x, y, z + h - .8, r + .01, .3)
    k.cone(mat, x, y, z + h, r * .92, .07, r * 3.3)


def standing(k, which, h):
    """Some of the twelve in the big box, `h` long."""
    for i in which:
        crayon(k, TURN[i % 3], -3.02 + i * .55, .7, H - 2.0, h)
