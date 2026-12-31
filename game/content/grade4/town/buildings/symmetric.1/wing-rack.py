"""Dress-Up Wings: a pair of paper wings on a stand, to put on and flutter about in."""

LIFE = dict(does="flutter", out=True)

# one wing, from its outer edge in to the fold: P red, W white, T teal, Y yellow
WING = (".PPP...",
        "PPPPP..",
        "PPWWPP.",
        "PPWWPPK",
        "PPPPPPK",
        ".PPPPPK",
        "..TTTTK",
        ".TTYTTK",
        ".TTTTTK",
        "..TTT..")
MATS = dict(P="red", W="white", T="teal", Y="yellow", K="black")


def draw(k):
    x, y = -4.0, 4.1
    k.box("darkwood", x, y, 0, .2, .2, 2.6)
    k.box("darkwood", x, y - .1, 0, .8, .4, .14)
    for r, row in enumerate(WING):
        for i, c in enumerate(row + row[::-1]):
            if c != ".":
                k.box(MATS[c], x + (i - 6.5) * .1, y - .2, 2.65 - .142 * r, .1, .08, .142, no_shadow=True)
