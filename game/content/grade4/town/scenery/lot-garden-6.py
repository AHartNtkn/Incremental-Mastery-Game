"""Beehives under a tree in blossom."""


def draw(k):
    for x, y in ((-2.4, .8), (-.4, 1.3)):
        for i, r in enumerate((.95, 1, .85, .6)):
            k.cyl("yellow" if i % 2 else "bread", x, y + .5, .3 + i * .5, r, .5)
        k.cyl("lightwood", x, y + .5, 0, .8, .3)
        k.disc("black", x, y - .56, .75, .2, .1)
    k.cyl("wood", 2.2, 2, 0, .26, 1.6)
    k.ball("pink", 2.2, 2, 2.8, 1.5)
    k.ball("pinkchalk", 1.7, 1.4, 3.3, .9)
    k.flowers(2.2, .4, w=2)
