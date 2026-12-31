"""Crocodile house: its open jaws make a ">" toward the number with the bigger first digit (52), and its back is to 39."""


def number(k, x, first, rest, h):
    """A number on a stand of blocks: its first digit large and red, the other small."""
    k.block("yellowblock", x, .2, 0, 2.2, 1.4, h)
    k.box("cream", x, .1, h, 2.3, .3, 2.5)
    k.box("white", x - .42, .02, h + .15, 1.15, .1, 2.2, text=first, ink="red", letter=3)
    k.box("white", x + .6, .02, h + .15, .85, .1, 1.4, text=rest, ink="black", letter=2)


def draw(k):
    g = "greenblock"
    # the lower jaw is the house; its tip juts out past the wall
    k.box(g, .4, 0, 0, 5.4, 2.6, 2.6)
    k.box(g, -2.7, .2, 1.5, .9, 2.0, 1.1)
    k.ball(g, -3.0, .75, 2.05, .55)
    k.box("redblock", -.7, .35, 2.6, 4.8, 1.9, .12)
    # the head, where the jaws join
    k.box(g, 2.3, .5, 2.6, 2.2, 2.4, 2.4)
    # inside the mouth
    k.leaning("redblock", -2.6, 4.75, 1.5, 2.9, 1.2, 1.0, .3, no_shadow=True)
    # the upper jaw, its top paler so it stands off what is behind
    k.leaning(g, -2.7, 6.8, 1.9, 4.7, .5, 1.6, 2.0)
    k.leaning("lightleaf", -2.5, 7.57, 1.6, 5.7, .45, .4, 2.0)
    k.ball(g, -2.7, 1.1, 6.95, .85)
    k.ball("lightleaf", -2.7, 1.2, 7.45, .6)
    k.ball("black", -3.0, .3, 7.1, .2)
    # eyes, looking at the bigger number
    for x in (1.5, 3.0):
        k.ball(g, x, 1.4, 5.6, .85)
        k.ball("white", x - .1, .75, 5.8, .55)
        k.ball("black", x - .3, .3, 5.8, .25)
    k.door(.4, 0, mat="yellow", h=1.8)
    number(k, -4.8, "5", "2", 3.4)
    number(k, 4.85, "3", "9", 1.0)
