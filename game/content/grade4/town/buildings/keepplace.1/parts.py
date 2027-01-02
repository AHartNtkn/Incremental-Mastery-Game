"""Shared measures and shapes of the sleepover house."""

PAIRS = (-2.0, 0, 2.0)                      # the middle of each quilt in the top bunk
SLEEPERS = [c + s * .38 for c in PAIRS for s in (-1, 1)]
BED = 4.45                                  # where a sleeper sits
POST = 3.12


def pencil(k, x, y, z, barrel, awake):
    k.cyl("yellow", x, y, z, .37, barrel)
    k.cone("bread", x, y, z + barrel, .37, .13, .55 if barrel > 1.3 else .42)
    k.cone("black", x, y, z + barrel + (.55 if barrel > 1.3 else .42), .13, 0, .28 if barrel > 1.3 else .2)
    for s in (-1, 1):
        if awake:
            k.box("white", x + s * .17, y - .39, z + .72, .2, .04, .3, no_shadow=True)
            k.box("black", x + s * .17 - .03, y - .42, z + .74, .1, .03, .16, no_shadow=True)
        else:
            k.box("black", x + s * .18, y - .4, z + 1.02, .2, .04, .14, no_shadow=True)
    k.box("red", x, y - .4, z + (.4 if awake else .66), .2, .04, .15, no_shadow=True)


def waiting(k, side):
    """Two pencils sitting wide awake in one half of the bottom bunk."""
    for x in (1.38, 2.3):
        pencil(k, side * x, .45, .7, 1.1, True)
