"""Wooden loading boards in front of both gate houses."""


def draw(k):
    for side in (-1, 1):
        for i in range(4):
            k.box("lightwood" if i % 2 else "wood", side * 2.95, -2.0 + .5 * i, 0, 2.05, .48, .06)
