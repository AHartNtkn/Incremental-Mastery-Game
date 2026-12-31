"""Two bright windows light the ground floor."""


def draw(k):
    for side in (-1, 1):
        k.window(side * 1.23, 0, .65, .46, 1)
