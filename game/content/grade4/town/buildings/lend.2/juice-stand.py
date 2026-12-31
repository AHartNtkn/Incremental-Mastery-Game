"""Four-Cup Juice Stand: one whole carton, opened and poured out into four cups."""

LIFE = dict(does="pour", at=(-3.15, .45, 0), face="front")
X = -2.92


def draw(k):
    for dx in (-.66, .66):
        k.box("darkwood", X + dx, -.8, 0, .16, .6, .56)
    k.box("teal", X, -1.0, .54, 1.6, 1.06, .18)
    # the carton, its spout open
    c = X - .42
    k.box("white", c, -.4, .72, .7, .36, 1.3)
    k.ball("orange", c, -.5, 1.32, .27)
    k.ball("leaf", c + .2, -.68, 1.62, .11)
    k.gable("green", c, -.4, 2.02, .7, .36, .46)
    k.box("white", c + .18, -.45, 2.18, .2, .16, .34)
    # four cups, all alike: the carton in quarters
    for dx in (.14, .6):
        for y in (-.77, -.22):
            k.cyl("white", X + dx, y, .72, .21, .26)
            k.cyl("orange", X + dx, y, .96, .15, .06, no_shadow=True)
