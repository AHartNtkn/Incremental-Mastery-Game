"""One enormous strawberry, too heavy even for an ant."""


def draw(k):
    k.ball("apple", 3.45, -1.2, .55, .52, 1.05)
    for dx, dy, dz in ((-.3, 0, 1.08), (0, -.2, 1.13), (.3, 0, 1.08), (0, 0, 1.25)):
        k.ball("lightleaf", 3.45 + dx, -1.2 + dy, dz, .2)
    for dx, dz in ((-.2, .72), (.18, .8), (0, .42), (.27, .42), (-.27, .35)):
        k.ball("yellow", 3.45 + dx, -1.73, dz, .08, no_shadow=True)
