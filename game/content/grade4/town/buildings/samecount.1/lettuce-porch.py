"""A lettuce leaf for a porch roof over the door."""


def draw(k):
    for x, r in ((-.6, .4), (0, .48), (.6, .4)):
        k.ball("lettuce", x, -.45, 2.16, r, .7)
    for x in (-.9, -.3, .3, .9):
        k.ball("lightleaf", x, -.62, 2.03, .2)
