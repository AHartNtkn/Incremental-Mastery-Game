"""A big red bow tie round the flask's neck."""


def draw(k):
    for s in (-1, 1):
        for i, h in enumerate((.3, .56, .82)):
            k.box("red", s * (.32 + .28 * i), .05, 7.5 - h / 2, .28, .15, h)
    k.box("yellow", 0, -.02, 7.28, .36, .15, .44)
