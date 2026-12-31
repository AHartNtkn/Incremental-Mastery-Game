"""Five holes to throw through, one under each number, where the plain windows were."""

XS = (-3, -1.5, 0, 1.5, 3)


def draw(k):
    for x in XS:
        k.box("blue", x, -.14, .5, 1.3, .04, 1.55, no_shadow=True)
        k.disc("cream", x, -.22, 1.25, .66, .08)
        k.disc("red", x, -.26, 1.25, .5, .06)
        k.disc("black", x, -.29, 1.25, .3, .05)
