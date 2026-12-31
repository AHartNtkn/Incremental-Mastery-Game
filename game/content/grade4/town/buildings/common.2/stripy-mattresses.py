"""Red and white ticking for the bottom mattresses."""


def draw(k):
    for s in (-1, 1):
        for i in range(7):
            k.box("red" if i % 2 == 0 else "white", s * 1.9 + (i - 3) * .3, -.33, 0, .3, .05, .7)
