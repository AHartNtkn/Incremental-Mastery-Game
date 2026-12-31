"""The station's red banner, hung from an arm on the tower, with a round white badge."""

RED = {"colour": "#ff5a48"}


def draw(k):
    k.box("darkwood", -2.4, -.3, 7.88, 1.6, .12, .18)
    k.ball("brass", -3.25, -.3, 7.98, .2)
    k.box("red", -2.4, -.3, 6.9, 1.25, .08, .98, **RED)
    for x in (-2.9, -1.9):
        k.box("red", x, -.3, 6.58, .25, .08, .34, **RED)
    k.disc("white", -2.4, -.36, 7.38, .34, .05)
