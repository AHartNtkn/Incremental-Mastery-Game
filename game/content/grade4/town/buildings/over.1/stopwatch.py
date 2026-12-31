"""Big Stopwatch: on the wall beside the door, for timing whatever can be timed."""

LIFE = dict(does="admire", at=(-.4, -1.15, 0), face="left")


def draw(k):
    k.box("metal", -1.15, -.25, 1.8, .22, .12, .25)
    k.disc("red", -1.15, -.3, 1.4, .38, .2)
    k.disc("white", -1.15, -.34, 1.4, .28, .08)
    k.box("black", -1.15, -.38, 1.4, .1, .04, .35, no_shadow=True)
    k.box("black", -1.03, -.38, 1.37, .25, .04, .1, no_shadow=True)
