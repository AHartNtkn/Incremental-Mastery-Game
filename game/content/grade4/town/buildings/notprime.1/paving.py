"""A chequered marble floor the whole way along the front."""


def draw(k):
    def tiles():
        for i in range(9):
            for j in range(2):
                k.box("white" if (i + j) % 2 else "blue", -3.15 + i * .7, -1.95 + j * .5, 0, .7, .5, .1)
    k.on_ground(tiles)
