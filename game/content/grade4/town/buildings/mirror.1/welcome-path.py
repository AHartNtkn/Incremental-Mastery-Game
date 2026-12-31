"""A chequered tile path up to the door."""


def draw(k):
    def tiles():
        for j in range(3):
            for i in range(3):
                k.box("orange" if (i + j) % 2 == 0 else "white", -.6 + i * .6, -2.0 + j * .45, 0, .6, .45, .16)
    k.on_ground(tiles)
