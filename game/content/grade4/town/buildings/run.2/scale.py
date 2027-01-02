"""The weigh-in scale: a footplate, a post and a great round dial by the right wing."""


def draw(k):
    x, y = 3.2, -1.95
    k.box("metal", x, y, 0, 1.4, .55, .18)
    k.box("metal", x, y + .2, .18, .24, .15, .5)
    k.disc("brass", x, y + .1, 1.08, .66, .2)
    k.disc("white", x, y + .03, 1.08, .5, .1)
    k.leaning("red", x, 1.08, x + .3, 1.4, y - .03, .14, .06, no_shadow=True)
