"""Hopscotch Chalk: a pail of fat chalk sticks by the path, one for each of three friends."""

LIFE = dict(does="hopscotch", out=True)


def draw(k):
    x, y = 4.18, -.7
    k.cyl("teal", x, y, 0, .46, .55)
    k.cyl("white", x, y, .52, .5, .1)
    for dx, mat, top in ((-.28, "red", 1.1), (0, "yellow", 1.35), (.28, "blue", 1.0)):
        k.cyl(mat, x + dx, y, .6, .13, top - .6)
