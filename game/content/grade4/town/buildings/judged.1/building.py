"""Subtract a good guess: the digger house. Its guess was three fives, and they fit, so it has lifted all fifteen blocks
out of seventeen at once and left two on the ground. Its upgrades grow it into a full-sized digger with a cab and tracks."""

ORANGE = "#ff9a1f"
S = .74           # a counting block
LEFT = 1.1        # the left edge of the fifteen


def cubes(k, x, y, z, cols, rows):
    """Counting blocks, a cream line between them; x the left edge."""
    k.box("cream", x + cols * S / 2, y, z, cols * S + .1, .1, rows * S + .1)
    for r in range(rows):
        for c in range(cols):
            k.box("red", x + (c + .5) * S, y - .03, z + .14 + r * S, S - .18, .03, S - .18)


def draw(k):
    # the house, on two small wheels
    k.box("yellow", -1.95, 0, 0, 4.1, 1.8, 3.6, colour=ORANGE)
    k.box("cream", -1.95, -.06, 3.35, 4.2, 1.9, .25)
    for x in (-3.65, -.6):
        k.disc("black", x, -.5, .6, .6, .5)
        k.disc("metal", x, -.55, .6, .24, .05)
    k.door(-2.2, 0, 0)
    # the arm
    k.leaning("yellow", -.9, 3.7, .9, 8.3, .2, 1.1, .7, colour=ORANGE)
    k.leaning("yellow", .9, 8.3, 3.9, 6.7, .1, .85, .6, colour=ORANGE)
    k.leaning("yellow", 3.9, 6.7, 4.74, 5.5, .05, .42, .4, colour=ORANGE)
    k.disc("black", -.8, .05, 3.85, .5, .2)
    k.disc("black", .9, -.05, 8.3, .45, .2)
    k.disc("black", 3.9, -.05, 6.7, .34, .2)
    # fifteen blocks in a plain little tray on the end of the arm
    cubes(k, LEFT, -.3, 3.3, 5, 3)
    k.box("metal", 2.95, -.6, 2.85, 4.06, .8, .45, colour="#777078")
    k.box("metal", .99, -.5, 3.3, .18, .65, .8, colour="#777078")
    k.box("metal", 4.89, -.5, 3.3, .18, .65, 2.4, colour="#777078")
    # and the two that are left
    for x in (1.7, 4.2):
        k.box("red", x, -1.45, .06, .96, .8, .96)
