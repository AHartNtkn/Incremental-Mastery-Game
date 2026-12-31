"""Five-Petal Flowers: a box under the left window. Each flower has five petals, a number that nothing splits."""

LIFE = dict(does="water", at=(-2.25, -.85, 0), face="back")

FLOWER = ("..ppp..", "..ppp..", "ppyyypp", "pppyppp", "..ppp..", ".pp.pp.", ".pp.pp.")


def draw(k):
    k.box("terracotta", -1.95, -.3, .55, 1.6, .2, .26)
    for x, mat, eye in ((-2.35, "red", "lamp"), (-1.55, "lamp", "red")):
        for row, line in enumerate(FLOWER):
            for col, c in enumerate(line):
                if c != ".":
                    k.box(mat if c == "p" else eye, x + (col - 3) * .1, -.14, .66 + (6 - row) * .1414, .1, .04, .1414, no_shadow=True)
