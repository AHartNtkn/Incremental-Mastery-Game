"""Picnic Blanket: left of the door, rolled up and checked, with an apple and a cheese on it, taken out to open ground."""

LIFE = dict(does="picnic", out=True)


def draw(k):
    x, y = -1.33, -.95
    k.rod("red", x, y, .36, .36, .92)
    for a in (-.23, .1):
        k.rod("white", x + a, y, .36, .37, .14)
    for a in (-.47, .47):
        k.rod("cream", x + a, y, .36, .26, .05)
    k.ball("apple", x - .2, y, .82, .17)
    k.box("cheese", x + .2, y - .1, .66, .32, .2, .28)
