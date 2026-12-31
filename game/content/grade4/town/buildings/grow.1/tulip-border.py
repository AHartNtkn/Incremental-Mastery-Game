"""A border of tulips along the foot of the pot."""


def draw(k):
    for side in (-1, 1):
        k.box("lettuce", side * 1.34, -.3, 0, 1.1, .2, .3)
        for i, m in enumerate(("yellow", "pink", "yellow")):
            k.ball(m, side * (.99 + .36 * i), -.38, .5, .21, 1.25)
