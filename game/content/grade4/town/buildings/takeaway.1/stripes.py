"""A band of black and yellow warning stripes round the house."""


def draw(k):
    x0, n = -4.0, 9
    w = 4.1 / n
    for i in range(n):
        k.box("black" if i % 2 else "lamp", x0 + (i + .5) * w, -.14, 3.02, w, .1, .66)
