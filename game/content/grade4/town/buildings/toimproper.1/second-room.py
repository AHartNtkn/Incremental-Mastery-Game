"""A second dining room, with one more whole roll on top and its two halves on the belt."""


def face(k, x, y, z, r):
    """The cut end of a roll: rice and tuna inside the seaweed."""
    k.disc("white", x, y - .06, z + r, r * .76, .1)
    k.disc("red", x, y - .12, z + r, r * .4, .1)


def piece(k, x, y, z, r, d):
    k.disc("black", x, y, z + r, r, d)
    face(k, x, y, z, r)


def roll(k, x, y, z):
    """A whole roll: two halves, with a band of rice where it will be cut."""
    piece(k, x, y, z, .75, 2.9)
    k.disc("white", x, y + 1.3, z + .75, .78, .32)

def draw(k):
    k.box("teal", -2.55, 0, 0, 1.9, 3.2, 3.5)
    k.window(-2.5, 0, .6, 1.0, 1.0)
    k.box("metal", -2.65, -.6, 2.05, 2.1, .65, .25)
    for x in (-2.8, -1.4):
        piece(k, x, -.55, 2.3, .6, .35)
    k.box("lightwood", -2.55, -.1, 3.5, 1.9, 3.4, .35)
    roll(k, -2.5, .15, 3.85)
