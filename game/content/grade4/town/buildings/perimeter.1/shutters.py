"""Blue shutters folded back beside each window."""


def draw(k):
    for x in (-3.65, -2.1, 2.1, 3.65):
        for s in (-1, 1):
            k.box("blue", x + s * .68, -.14, .84, .27, .1, 1.14)
