"""A smart red bow tie under his chin."""


def draw(k):
    for s in (-1, 1):
        for i in range(5):
            h = .24 + i * .12
            k.box("red", -2.55 + s * (.22 + i * .16), -1.6, 2.2 - h / 2, .17, .1, h, no_shadow=True)
    k.ball("yellow", -2.55, -1.62, 2.2, .24, no_shadow=True)
