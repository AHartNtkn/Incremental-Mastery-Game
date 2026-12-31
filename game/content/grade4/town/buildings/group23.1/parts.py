"""What the aquarium's pieces share: where its tanks are, and its four kinds of fish, three to a tank."""
CX, W, R = -1.0, 5.5, .8
SWAY = (.1, -.22, .1, -.22)          # the tanks sway left and right, as water does
FOOT = tuple(.3 + row * 1.85 for row in range(4))
TOWER = 2.85                         # the middle of the entrance beside the tanks
PX, PZ = .1, 1 / 7                   # one pixel across, one pixel up
WATER = "#62b8e8"


def fish(k, x, z, kind):
    """Side on, facing left, its middle at (x, z): big eye, a smile, a tail. Each kind has its own outline."""
    body = {"clown": "#ffa04a", "angel": "#ffeea2", "puffer": "#ffc4c4", "sword": "#a5d86a"}[kind]

    def dot(mat, i, j, w=1, h=1, out=.3, colour=None):
        kw = {"colour": colour} if colour else {}
        k.box(mat, x + (i + w / 2) * PX, -out, z + j * PZ, w * PX, .02, h * PZ, **kw)

    for i, h in ((4, 3), (5, 3), (6, 5), (7, 7), (8, 7)):      # the tail, a fan
        dot("yellow", i, -(h // 2) - .5, 1, h, .2, body)
    if kind == "angel":                                        # tall pointed fins, up and down
        for i, h in ((-1, 1), (0, 2), (1, 2), (2, 1), (3, 1)):
            dot("yellow", i, 4, 1, h, .2, body)
            dot("yellow", i, -4 - h, 1, h, .2, body)
    elif kind == "puffer":                                     # prickles all round
        for i, j in ((-4, 4), (-1, 5), (2, 5), (-4, -5), (-1, -5), (2, -5), (-8, 1), (-8, -2)):
            dot("yellow", i, j, 1, 1, .2, body)
    elif kind == "sword":                                      # a long sharp nose and one swept fin
        dot("yellow", -8, -1, 3, 1, .2, body)
        for i, h in ((-2, 1), (-1, 2), (0, 2), (1, 1)):
            dot("yellow", i, 4, 2, h, .2, body)
    else:
        dot("yellow", -2, 4, 5, 1, .2, body)
        dot("yellow", -1, 5, 3, 1, .2, body)
        dot("yellow", -1, -5, 3, 1, .2, body)
    k.disc("yellow", x, -.24, z, .68, .06, colour=body)
    if kind == "clown":
        for i in (0, 3):
            dot("cream", i, -4, 1, 8)
    elif kind == "angel":
        for i in (1, 4):
            dot("black", i, -4, 1, 8)
    elif kind == "puffer":
        for i, j in ((0, 2), (3, 0), (1, -3), (3, 3)):
            dot("red", i, j)
    else:
        for i, j in ((0, 1), (2, -1), (0, -3)):
            dot("leaf", i, j, 2, 1)
    dot("white", -5, 0, 4, 3, .32, "#ffffff")
    dot("black", -5, 0, 2, 2, .34)
    dot("black", -5, -2, 3, 1, .34)                            # the smile
    dot("black", -6, -1, 1, 1, .34)


def shoal(k, row, kind):
    """The three fish of one tank."""
    for i in range(3):
        fish(k, CX + (i - 1) * 1.7 - .05 + SWAY[row] / 2 + (.2 if kind == "sword" else 0), FOOT[row] + .8, kind)
