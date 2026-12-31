"""The pot of gold at the rainbow's end."""


def draw(k):
    x = 5.25
    k.cyl("black", x, -1.34, 0, .48, .5)
    k.cyl("black", x, -1.34, .5, .58, .18)
    for dx, dy, dz in ((-.3, 0, .8), (.28, .05, .8), (0, -.22, .85), (0, .15, 1.0)):
        k.ball("yellow", x + dx, -1.34 + dy, dz - .14, .25, colour="#ffea00")
