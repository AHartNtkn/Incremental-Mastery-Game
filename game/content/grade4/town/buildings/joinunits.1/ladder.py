"""The big bright ladder: a yellow yard, a white yard, and one white foot."""

STEP = .72


def draw(k):
    for z0, rungs, mat in ((2.3, 3, "yellow"), (4.91, 3, "white"), (7.52, 1, "white")):
        colour = {"colour": "#fff23c"} if mat == "yellow" else {}
        h = rungs * STEP
        for x in (-1.16, 1.16):
            k.box(mat, x, -.5, z0, .38, .12, h, no_shadow=True, **colour)
        for i in range(rungs):
            k.box(mat, 0, -.46, z0 + (i + .5) * STEP - .17, 2.1, .08, .34, no_shadow=True, **colour)
