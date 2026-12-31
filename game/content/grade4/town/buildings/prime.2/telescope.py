"""Prime Spyglass: on the roof, for spotting the next prime far away."""

LIFE = dict(does="stargaze", at=(.45, .8, 3.23), face="right")


def draw(k):
    x, y, z = 1.35, .8, 3.23
    for a in (-.35, .35):
        k.leaning("darkwood", x + a, z, x, z + .9, y, .14, .14)
    k.leaning("navy", x - .5, z + .75, x + .45, z + 1.45, y - .1, .36, .36)
    k.leaning("brass", x + .4, z + 1.41, x + .75, z + 1.67, y - .14, .52, .44)
    k.leaning("brass", x - .66, z + .63, x - .46, z + .78, y - .1, .24, .3)
