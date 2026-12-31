"""A roof of red tiles."""


def draw(k):
    k.box("terracotta", 0, -.14, 4.5, 6.4, .1, .48)
    for row in range(6):
        y = -.14 + row * .51
        for i in range(9):
            x = -3.2 + (i + .5) * 6.4 / 9
            k.box("terracotta" if (i + row) % 2 else "red", x, y, 4.95, 6.4 / 9 - .02, .49, .08 + .02 * (row % 2))
