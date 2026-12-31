"""The pot of gold at the rainbow's end."""


def draw(k):
    x = 5.25
    k.cyl("black", x, -1.42, 0, .48, .34)
    k.cyl("black", x, -1.42, .34, .56, .14)
    for dx, dy, dz in ((-.3, 0, .8), (.28, .05, .8), (0, -.22, .85), (0, .15, 1.0)):
        k.ball("yellow", x + dx, -1.42 + dy, dz - .32, .24, colour="#ffea00")
