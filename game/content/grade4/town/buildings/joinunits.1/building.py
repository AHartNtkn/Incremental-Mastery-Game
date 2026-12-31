"""Two units into one: a little wooden fire station. The ladder up its tower is two whole yards of three feet each, and
one foot more: seven feet. Its upgrades give it brick, slate, engines and everything else a fire station wants."""

TOP = 8.3          # the lookout window's sill
STEP = .72         # one foot of ladder
LENGTHS = ((2.3, 3, "card"), (4.91, 3, "bread"), (7.52, 1, "bread"))


def draw(k):
    for s in (-1, 1):
        x = s * 3.1
        k.box("lightwood", x, 0, 0, 3.0, 2.6, 3.5)
        k.box("darkwood", x, -.06, 3.18, 3.0, .06, .32)
        # the big garage door, shut
        k.box("darkwood", x, -.08, 0, 2.2, .08, 2.55)
        k.box("wood", x - .52, -.12, 0, .92, .06, 2.35)
        k.box("wood", x + .52, -.12, 0, .92, .06, 2.35)
    k.box("lightwood", 0, -.2, 0, 3.2, 1.7, 10.35)
    k.box("darkwood", 0, -.2, 10.35, 3.2, 1.7, .1)
    k.door(0, -.2, 0)
    # the board the ladder hangs on
    k.box("navy", 0, -.26, 2.2, 2.9, .06, TOP - 2.2)
    for z0, rungs, mat in LENGTHS:
        for x in (-.82, .82):
            k.box(mat, x, -.38, z0, .24, .1, rungs * STEP, no_shadow=True)
        for i in range(rungs):
            k.box(mat, 0, -.36, z0 + (i + .5) * STEP - .13, 1.5, .08, .26, no_shadow=True)
    # the lookout window
    k.box("cream", 0, -.34, TOP, 2.3, .14, 1.9)
    k.box("black", 0, -.42, TOP + .12, 2.0, .08, 1.68)
