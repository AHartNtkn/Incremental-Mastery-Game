"""Sidewalk Chalk: the box, with a gap where a stick has been taken out."""
LIFE = dict(does="chalk drawing", out=True)


def draw(k):
    x, y = 3.7, -1.2
    k.box("teal", x, y + .5, 0, 1.6, .15, .7)
    for dx, mat in ((-.55, "pink"), (-.18, "yellow"), (.56, "white")):
        k.cyl(mat, x + dx, y + .26, .2, .17, .75)
    k.box("teal", x, y, 0, 1.6, .2, .42)
    k.box("cream", x, y - .04, .1, .8, .06, .2)
