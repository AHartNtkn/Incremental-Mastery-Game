"""Big pennants hanging from the cable, two each side of the car."""
def draw(k):
    for side in (-1, 1):
        for x, mat in ((1.5, "red"), (2.04, "white")):
            for row, w in enumerate((.5, .5, .4, .3, .2, .1)):
                k.box(mat, side * x, .42, 7.92 - (row + 1) * .16, w, .05, .16, no_shadow=True)
