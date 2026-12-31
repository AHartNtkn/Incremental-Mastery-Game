"""A walk of white and teal laboratory tiles up to the door."""


def draw(k):
    def tiles():
        for i in range(5):
            for j in range(2):
                k.box("teal" if (i + j) % 2 else "white", -1.2 + i * .6, -2.0 + j * .57, 0, .6, .57, .16)
    k.on_ground(tiles)
