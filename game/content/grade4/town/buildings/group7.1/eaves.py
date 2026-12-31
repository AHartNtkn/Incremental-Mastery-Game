"""A red and white scalloped fringe all along the roof."""


def draw(k):
    n = 12
    w = 8.0 / n
    for i in range(n):
        x = -4.0 + (i + .5) * w
        mat = "white" if i % 2 else "red"
        k.box(mat, x, -.26, 3.1, w, .1, .22)
        k.disc(mat, x, -.26, 3.12, w / 2, .1)
