"""The great crank, out of the right end and down, with its fat grip."""


def draw(k):
    k.rod("metal", 3.75, .5, 4.0, .34, 1.1)
    k.disc("metal", 4.25, .05, 4.0, .55, .5)
    k.box("metal", 4.25, .1, 1.7, .5, .4, 2.3)
    k.disc("metal", 4.25, -.05, 1.7, .5, .55)
    k.disc("black", 4.25, -.45, 1.7, .68, .45)
