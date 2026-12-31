"""A chequered path along the front, to hop along."""


def draw(k):
    def path():
        for i in range(8):
            for j in range(2):
                k.box("red" if (i + j) % 2 else "cream", -1.25 + i * .65, -1.95 + j * .5, 0, .65, .5, .08)
    k.on_ground(path)
