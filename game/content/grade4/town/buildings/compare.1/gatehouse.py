"""A gatehouse under the bridge, with a round-headed wooden gate."""


def draw(k):
    k.box("redblock", 0, .5, 0, 2.1, 1.2, 2.6)
    k.box("cream", 0, .42, 0, 1.5, .1, 1.7)
    k.disc("cream", 0, .42, 1.6, .75, .1)
    k.box("lightwood", 0, .34, 0, 1.1, .1, 1.6)
    k.disc("lightwood", 0, .34, 1.6, .55, .1)
    k.box("darkwood", 0, .3, 0, .1, .1, 2.1)
    for x in (-.2, .2):
        k.ball("brass", x, .25, 1.0, .1)
