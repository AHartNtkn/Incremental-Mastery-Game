"""Two big red sliding hangar doors."""


def draw(k):
    k.box("black", -3.1, -.06, 0, 1.66, .06, 1.52)
    for s in (-1, 1):
        x = -3.1 + s * .39
        k.box("red", x, -.1, 0, .72, .1, 1.42)
        for z in (.12, 1.14):
            k.box("white", x, -.14, z, .72, .04, .18)
        k.leaning("white", x - s * .28, .25, x + s * .28, 1.17, -.14, .18, .04)
