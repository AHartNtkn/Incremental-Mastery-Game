"""Three giant sticks of chalk, in their paper wrappers, hold up the loft."""


def draw(k):
    for x, mat in ((-3.42, "pinkchalk"), (1.3, "chalk"), (3.2, "bluechalk")):
        k.cyl(mat, x, .15, 2.2, .2, 3.95)
        k.cyl("red", x, .15, 3.2, .22, 1.2)
