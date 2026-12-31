"""Star Spotter: a telescope on the roof, for counting stars after dark."""

LIFE = dict(does="stargaze", at=(2.25, 2.3, 4.3), face="left")


def draw(k):
    for dx in (-.45, .45):
        k.leaning("darkwood", 1.6 + dx, 4.3, 1.6, 6.8, 2.4, .18, .14)
    k.leaning("navy", 2.1, 6.45, .95, 7.6, 2.2, .45, .4)
    k.leaning("brass", 1.1, 7.45, .8, 7.75, 2.18, .7, .45)
    k.leaning("brass", 2.3, 6.25, 2.08, 6.47, 2.19, .3, .4)
