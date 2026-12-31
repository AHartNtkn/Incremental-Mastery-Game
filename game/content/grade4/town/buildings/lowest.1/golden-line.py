"""The line between thirty and fifty turned into a red board of glowing lamps."""


def draw(k):
    k.box("red", -.4, -.16, 4.55, 4.0, .2, .38)
    for i in range(7):
        k.box("lamp", -2.15 + i * .583, -.2, 4.66, .24, .04, .2, no_shadow=True, colour="#fff6b8")
