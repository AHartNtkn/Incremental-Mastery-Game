"""The X Crane: it winds one more X up to the plot, over the column that is next."""

LIFE = dict(does="crank", at=(4.0, .1, 4.3), face="back")


def draw(k):
    k.box("red", 4.1, 1.0, 4.3, .45, .5, 4.6)
    k.box("yellow", 3.45, 1.05, 8.5, 2.0, .4, .45)
    k.disc("metal", 4.1, .85, 5.1, .32, .16)
    k.box("black", 3.0, 1.1, 7.6, .12, .1, .9)
    k.box("white", 3.0, .9, 6.7, 1.1, .5, .9, text="x", ink="red", letter=2)
