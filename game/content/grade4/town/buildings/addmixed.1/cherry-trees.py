"""Two little cherry trees in red pots, one each side of the porch."""


def draw(k):
    for x in (-3.1, 3.1):
        k.cyl("red", x, -1.0, 0, .38, .55)
        k.cyl("darkwood", x, -1.0, .55, .12, .4)
        k.ball("leaf", x, -1.0, 1.5, .72)
        for dx, dz in ((-.38, .12), (.3, .35), (.12, -.28)):
            k.ball("apple", x + dx, -1.65, 1.5 + dz, .17)
