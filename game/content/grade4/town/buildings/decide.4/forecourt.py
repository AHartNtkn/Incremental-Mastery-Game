"""A chequered forecourt along the whole front."""


def draw(k):
    for i in range(12):
        for j in range(2):
            k.box("yellow" if (i + j) % 2 else "cream", .02 - 4.5 + .75 * (i + .5), -1.9 + .92 * j, 0, .75, .92, .12)
