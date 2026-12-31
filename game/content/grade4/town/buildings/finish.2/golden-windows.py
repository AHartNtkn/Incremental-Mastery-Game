"""The lamps are lit inside, and the windows turn gold."""


def draw(k):
    for x in (-1.55, 1.55):
        k.box("cheese", x, -.14, .8, .8, .1, 1.0, no_shadow=True)
        k.box("cream", x, -.16, .8, .1, .1, 1.0)
        k.box("cream", x, -.16, 1.25, .8, .1, .1)
