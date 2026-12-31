"""The scalloped valance across the top of the stage."""


def draw(k):
    k.box("red", 0, -.5, 6.0, 8.8, .4, .45)
    for i in range(7):
        k.disc("red", -3.0 + i * 1.0, -.5, 6.1, .45, .35)
