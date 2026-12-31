"""Blocktown Picture House: the 5 of 352 is lit and points up at the screen, which shows what it is worth, five rods of ten."""


Z = 2.9                    # the roof
H = 5.1                    # the screen's height
TOP = Z + H
FIVE = -.35                # where the lit digit stands
DOOR = 2.45


def draw(k):
    k.box("lightwood", 0, 0, 0, 7.6, 3.2, Z - .05)
    k.box("wood", 0, 0, Z - .05, 7.6, 3.2, .05)

    # the number on its boards, its middle digit lit and pointing up at the screen
    for x in (FIVE - 1.45, FIVE + 1.45):
        k.box("black", x, -.06, .14, 1.55, .06, 2.38)
    for x, d in ((FIVE - 1.45, "3"), (FIVE + 1.45, "2")):
        k.sign(d, x, 0, .4, 1.0, 1.65, mat="cream", ink="black", letter=2)
    k.box("lamp", FIVE, -.14, .15, 1.66, .14, 2.4, no_shadow=True)
    k.box("cream", FIVE, -.2, .42, 1.1, .1, 1.85, text="5", ink="red", letter=2)
    k.box("lamp", FIVE, -.28, 2.5, .8, .1, .6, no_shadow=True, colour="#ffeea2")
    k.gable("lamp", FIVE, -.3, 3.05, 2.2, .12, .9, no_shadow=True, colour="#ffeea2")

    k.window(-3.2, 0, 1.4, w=.9, h=1.0)
    k.door(DOOR, 0, w=1.1, h=1.8, mat="door")

    # the screen: a plain board, and on it five rods of ten cubes
    k.box("darkwood", 0, .9, Z, 6.0, .5, H)
    k.box("cocoa", 0, .84, Z + .2, 5.2, .08, H - .3, colour="#4e2c2f")
    for j in range(5):
        z = Z + .35 + j
        k.box("orange", -.05, .76, z + .08, 4.9, .05, 4 / 7 - .14, no_shadow=True)
        for i in range(10):
            k.box("lamp", -2.3 + i * .5, .72, z, .4, .04, 4 / 7, no_shadow=True, colour="#ffeea2")
