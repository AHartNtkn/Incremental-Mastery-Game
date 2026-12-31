"""An upstairs room round the stand, with three windows."""


def draw(k):
    k.cyl("purple", 0, 2.7, 2.8, 1.95, 1.9)
    for x, y in ((-1.05, 1.05), (0, .8), (1.05, 1.05)):
        k.window(x, y, 3.45, .55, .8)
