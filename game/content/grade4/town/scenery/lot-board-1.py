"""Sticks of chalk standing like old stones."""


def draw(k):
    for x, y, h, mat in ((-2.6, 1, 2.6, "chalk"), (-1.2, 2.6, 3.6, "pinkchalk"), (.6, 3, 4, "chalk"), (2.1, 2.2, 3.1, "bluechalk"), (2.9, .7, 1.8, "chalk")):
        k.cyl(mat, x, y, 0, .5, h)
    k.rod("chalk", -.1, .8, .42, .42, 1.9)
