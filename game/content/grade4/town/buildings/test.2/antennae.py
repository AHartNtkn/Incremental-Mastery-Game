"""Two bobbly antennae."""


def draw(k):
    for s in (-1, 1):
        k.leaning("black", -2.55 + .95 * s, 4.35, -2.55 + 1.03 * s, 5.7, -.1, .22, .2)
        k.ball("orange", -2.55 + 1.04 * s, 0, 5.85, .39)
