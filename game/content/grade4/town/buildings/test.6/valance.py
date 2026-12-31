"""A striped, scalloped awning all along the foot of the calendar."""


def draw(k):
    n = 9
    w = 4.6 / n
    for i in range(n):
        x = -2.3 + (i + .5) * w
        mat = "white" if i % 2 else "red"
        k.box(mat, x, -.22, 2.4, w, .1, .36)
        k.disc(mat, x, -.21, 2.4, w / 2 - .02, .08)
