"""A white tower with a blue-green cornice under the big signal lamp."""


def draw(k):
    x = 1.72
    k.box("white", x, 5.22, 4.5, 2.04, .5, 1.25)
    k.box("teal", x, 5.14, 5.7, 2.04, .6, .36)
    for s in (-1, 1):
        k.box("teal", x + s * .82, 5.1, 4.5, .4, .12, 1.2)
