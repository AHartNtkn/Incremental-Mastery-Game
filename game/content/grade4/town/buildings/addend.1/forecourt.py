"""A chequered forecourt on each side of the way in."""


def draw(k):
    def tiles():
        for s in (-1, 1):
            for i in range(6):
                for j in range(2):
                    k.box("cream" if (i + j) % 2 else "card", s * (1.625 + i * .65), -1.9 + j * .75, 0, .65, .75, .1)
    k.on_ground(tiles)
