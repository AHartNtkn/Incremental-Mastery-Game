"""The checked floor to stand on while reading the chart."""


def draw(k):
    for i in range(10):
        for j in range(2):
            k.box("white" if (i + j) % 2 else "blue", -3.15 + i * .7, -1.95 + j * .5, 0, .7, .5, .06)
