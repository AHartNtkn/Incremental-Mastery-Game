"""The controls desk: a wide ledge with a great joystick and a great button."""


def draw(k):
    k.box("chalk", 0, -.55, 1.9, 5.34, .95, .2)
    k.cyl("black", -1.7, -.3, 2.1, .36, .12)
    k.cyl("metal", -1.7, -.3, 2.2, .12, .3)
    k.ball("red", -1.7, -.3, 2.6, .38)
    k.cyl("black", 1.7, -.2, 2.1, .55, .12)
    k.cyl("red", 1.7, -.2, 2.2, .4, .25)
