"""Prime Balloon: a balloon with 13 on it, tied to the rack."""

LIFE = dict(does="admire", at=(2.0, 1.9, 3.23), face="back")


def draw(k):
    x, y, z = 3.6, 3.0, 9.1
    k.rope(2.85, 5.2, x, z - 1.05, y - .2, "black", sag=.25, r=.06)
    k.ball("red", x, y, z, 1.1, 1.15)
    k.cone("red", x, y, z - 1.55, .08, .3, .35)
    k.box("red", x, y - 1.3, z + .5, 1.5, .1, 1.45, text="13", ink="white", letter=2, no_shadow=True)
    k.ball("pink", x - .5, y - .9, z + 1.0, .2, no_shadow=True)
