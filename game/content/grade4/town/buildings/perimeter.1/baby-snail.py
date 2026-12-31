"""Baby Snail: following the big one round, a side behind."""
LIFE = dict(does="feed snail", at=(.3, .3, 2.6), face="right")


def draw(k):
    x, y, z = 1.55, .15, 2.6
    for i in range(6):
        k.ball("cheese", x - .5 + i * .2, y, z + .13, .18, .75)
    k.ball("cheese", x + .66, y - .05, z + .4, .32)
    for dx in (-.18, .22):
        k.box("cheese", x + .66 + dx, y - .1, z + .55, .1, .1, .3)
        k.ball("white", x + .66 + dx, y - .1, z + .92, .17)
        k.ball("black", x + .69 + dx, y - .28, z + .98, .09)
    k.disc("teal", x - .12, y - .25, z + .57, .5, .4)
    k.disc("bluechalk", x - .08, y - .32, z + .55, .33, .2)
    k.disc("teal", x - .05, y - .4, z + .54, .15, .2)
