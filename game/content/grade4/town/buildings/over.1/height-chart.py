"""Height Chart: a great striped measure at the left end, its red headboard slid down on whoever stands there."""

LIFE = dict(does="measure heights", at=(-4.2, -1.15, 0), face="front")


def draw(k):
    k.box("black", -4.25, -.85, 0, .9, .5, .2)
    for i in range(6):
        k.box("white" if i % 2 else "teal", -4.3, -.7, .2 + i * .6, .65, .2, .6)
        k.box("black", -4.45, -.73, .5 + i * .6, .35, .04, .1, no_shadow=True)
    k.box("black", -4.3, -.72, 3.8, .75, .24, .15)
    k.box("red", -4.1, -.95, 1.9, .9, .4, .3)
