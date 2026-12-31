"""Five holes to throw through, one under each number, where the plain windows were."""

XS = (-3, -1.5, 0, 1.5, 3)


def draw(k):
    for x in XS:
        k.box("blue", x, -.14, .35, 1.3, .04, 1.4, no_shadow=True)
        k.disc("cream", x, -.22, 1.08, .6, .08)
        k.disc("red", x, -.26, 1.08, .45, .06)
        k.disc("black", x, -.29, 1.08, .28, .05)
