"""A long brass spyglass on its stand, on the roof."""


def draw(k):
    for x in (-2.05, -1.8, -1.5):
        k.leaning("black", x, 6.82, -1.8, 7.3, 1.75, .12, .12)
    k.leaning("yellow", -1.45, 7.15, -2.05, 7.75, 1.65, .26, .3, colour="#ffee50")
    k.leaning("cream", -1.98, 7.6, -2.05, 7.75, 1.6, .42, .4)
    k.leaning("black", -1.38, 7.09, -1.47, 7.17, 1.62, .2, .34)
