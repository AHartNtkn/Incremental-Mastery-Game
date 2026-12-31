"""The posts of the glass case, striped like sticks of rock."""


def draw(k):
    for s in (-1, 1):
        for i in range(5):
            k.box("white" if i % 2 else "red", s * 2.51, .15, 2.4 + .66 * i, .36, .1, .66)
