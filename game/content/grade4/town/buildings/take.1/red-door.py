"""A red front door with a brass knob and a round peephole."""


def draw(k):
    k.box("red", 0, -.19, 0, 1.3, .1, 1.8)
    k.disc("cream", 0, -.24, 1.3, .32, .05)
    k.disc("window", 0, -.27, 1.3, .22, .04)
    k.ball("yellow", .38, -.26, .75, .13)
