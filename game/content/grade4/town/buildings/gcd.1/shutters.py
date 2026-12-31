"""Two tall windows upstairs with yellow shutters."""


def draw(k):
    k.windows((-.73, .73), 0, 3.05, .62, 1.2)
    for x in (-.73, .73):
        for s in (-1, 1):
            k.box("yellow", x + s * .55, -.1, 2.95, .2, .12, 1.4)
