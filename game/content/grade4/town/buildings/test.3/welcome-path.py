"""A chequered path from the street to the door."""


def draw(k):
    def tiles():
        for i in range(6):
            for j in range(4):
                k.box("pink" if (i + j) % 2 else "white", -1.375 + .55 * i, -2 + .5 * j, 0, .55, .5, .16)
    k.on_ground(tiles)
