"""A grand red front door with a round window and a brass knob."""


def draw(k):
    k.box("cream", 0, -.18, 0, 1.6, .06, 1.9)
    k.box("red", 0, -.24, 0, 1.3, .06, 1.75)
    k.disc("brass", 0, -.29, 1.3, .3, .05)
    k.disc("window", 0, -.32, 1.3, .22, .04)
    k.ball("yellow", .4, -.34, .7, .12)
