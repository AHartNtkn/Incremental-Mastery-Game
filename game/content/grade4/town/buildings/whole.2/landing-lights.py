"""Guide lights all along the roof's edge."""


def draw(k):
    for i in range(7):
        x = -1.95 + i * .65
        k.box("lamp", x, -.15, 2.02, .34, .05, .22, no_shadow=True)
