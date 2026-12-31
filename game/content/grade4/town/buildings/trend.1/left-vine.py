"""A thick morning-glory vine up the left post, with two flowers."""


def draw(k):
    x = -1 * 5.3
    k.box("leaf", x, -.35, 0, .4, .15, 6.3)
    for i in range(10):
        k.ball("lightleaf" if i % 2 else "leaf", x + -1 * .2 * (-1) ** i, -.4, .4 + i * .65, .36)
    for z in (2.4, 5.2):
        for dx, dz in ((0, .34), (.32, .08), (.2, -.28), (-.2, -.28), (-.32, .08)):
            k.ball("pink", x + dx, -.95, z + dz, .26)
        k.ball("yellow", x, -1.2, z, .21)
