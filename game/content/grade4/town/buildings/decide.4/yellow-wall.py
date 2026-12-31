"""The upper platform's wall, whitewashed, with a row of blue-green arches."""


def draw(k):
    k.box("white", .02, 3.36, 3.0, 9.04, .04, 1.46)
    for i in range(8):
        x = .02 - 4.48 + 1.12 * (i + .5)
        k.box("teal", x, 3.33, 3.0, .7, .03, .9)
        k.disc("teal", x, 3.33, 3.9, .35, .03, no_shadow=True)
