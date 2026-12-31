"""A stand of firs, tall and small."""


def draw(k):
    for x, y, s in ((-2.9, 2.4, 1.1), (-1.5, .6, .8), (-.1, 2.9, 1.3), (1.7, 1, .95), (3.1, 2.6, 1.05)):
        k.tree(x, y, kind="fir", size=s)
    k.ball("metal", .2, .5, .2, .45, .7)
    k.ball("metal", .8, .3, .1, .3, .7)
