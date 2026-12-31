"""Lantern Line: paper lanterns strung from the rack to a pole, two of each colour."""

LIFE = dict(does="hang lanterns", at=(-3.0, 2.0, 3.7), face="back")


def draw(k):
    k.box("purple", -3.4, 3.35, 3.7, .2, .2, 3.9)
    k.ball("brass", -3.4, 3.4, 7.7, .18)
    k.rope(-3.3, 7.5, .65, 7.5, 3.4, "black", .35, .06)
    for i, x in enumerate((-2.75, -1.95, -1.15, -.35)):
        t = (x + 3.3) / 3.95
        z = 7.5 - 4 * .35 * t * (1 - t)
        mat = ("red", "yellow")[i % 2]
        k.ball(mat, x, 3.4, z - .46, .34, 1.15, no_shadow=True)
        k.box("darkwood", x, 3.1, z - .14, .3, .2, .14, no_shadow=True)
