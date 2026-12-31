"""Two blue pennants flying over the 2 +."""


def draw(k):
    for x in (-4.65, -3.5):
        k.box("black", x, .65, 6.1, .14, .14, 2.0)
        for i, w in enumerate((.75, .55, .3)):
            k.box("blue", x + .07 + w / 2, .65, 7.75 - i * .24, w, .08, .24)
        k.ball("yellow", x, .7, 8.15, .2)
