"""The dumbbell stand: three dumbbells, big, middle and small, on a wooden stand by the left wing."""


def draw(k):
    x, y = -2.95, -1.75
    for side in (-.8, .8):
        k.box("darkwood", x + side, y, 0, .25, .5, .35)
    k.box("lightwood", x, y - .05, .35, 1.95, .6, .2)
    for dx, r, mat in ((-.5, .46, "red"), (.27, .34, "navy"), (.76, .2, "black")):
        k.rod("metal", x + dx, y + .25, .55 + r, .09, r * 1.3)
        for end in (-1, 1):
            k.rod(mat, x + dx + end * r * .55, y + .25, .55 + r, r, .24 if r > .25 else .14)
