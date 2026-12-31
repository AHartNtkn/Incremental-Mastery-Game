"""A sushi bar: one whole roll and a half on its roof, and three halves going round on its belt."""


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
    k.box("teal", .95, 0, 0, 5.1, 3.2, 3.5)
    k.door(0, 0)
    k.window(2.45, 0, 1.15, .9, .7)
    k.box("metal", 1.0, -.6, 2.05, 5.2, .65, .25)
    for x in (0, 1.4, 2.8):
        piece(k, x, -.55, 2.3, .6, .35)
    k.box("lightwood", .95, -.1, 3.5, 5.1, 3.4, .35)
    roll(k, -.7, .15, 3.85)
    piece(k, 1.9, .3, 3.85, .75, 1.3)
