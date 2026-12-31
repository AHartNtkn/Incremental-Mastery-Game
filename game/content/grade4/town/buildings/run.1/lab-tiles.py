"""Teal and orange tiles laid either side of the porch."""


def draw(k):
    def tiles():
        for s in (-1, 1):
            for i in range(2):
                for j in range(2):
                    k.box("teal" if (i + j) % 2 == 0 else "orange", s * (2.15 + i * .6), -1.3 + j * .6, 0, .6, .6, .08)
    k.on_ground(tiles)
