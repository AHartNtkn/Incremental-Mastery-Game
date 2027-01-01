"""A chequered path up to the door."""


def draw(k):
    def tiles():
        for i in range(6):
            for j in range(3):
                k.box("teal" if (i + j) % 2 else "cream", -1.25 + .5 * i, -2.0 + .37 * j, 0, .5, .37, .16)
    k.on_ground(tiles)
