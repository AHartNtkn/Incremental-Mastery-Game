"""Both platform edges painted in white and red, so nobody steps off."""


def draw(k):
    for y, z, h in ((-.09, 2.68, .38), (3.31, 4.46, .2)):
        for i in range(16):
            k.box("red" if i % 2 else "white", .02 - 4.6 + .575 * (i + .5), y, z, .575, .04, h)
