"""Round-Up Balloon: it only ever goes up."""
LIFE = dict(does="wave", at=(2.75, 1.4, 4.9), face="front")
X, Y = 2.75, 1.9


def draw(k):
    for side in (-1, 1):   # the ropes
        k.leaning("cream", X + side * .5, 5.3, X + side * .85, 6.55, Y - .4, .12, .1)
    k.box("lightwood", X, Y - .5, 4.55, 1.2, 1, .65)
    k.box("darkwood", X, Y - .56, 5.1, 1.34, 1.1, .16)
    k.box("cream", X, Y, 2.5, .12, .12, 2.1)     # tied to the roof
    k.ball("red", X, Y, 7.45, 1.25, 1.12)
    k.cone("yellow", X, Y, 5.95, .25, .6, .45)
    for side in (-1, 1):   # a big arrow pointing up
        k.leaning("cream", X + side * .65, 8.6, X, 9.35, Y - 1.45, .32, .12)
    k.box("cream", X, Y - 1.45, 8.0, .34, .12, 1.3)
