"""The line between thirty and fifty turned into a red board of glowing lamps."""


def draw(k):
    k.box("red", -.85, -.16, 4.55, 3.1, .2, .38)
    for i in range(5):
        k.box("lamp", -2.05 + i * .6, -.2, 4.66, .24, .04, .2, no_shadow=True, colour="#fff6b8")
