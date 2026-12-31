"""A round window in a great tape measure on the right, its tape pulled out along the foot of the wall."""


def draw(k):
    k.disc("red", 2.85, -.2, .86, .84, .2)
    k.disc("yellow", 2.85, -.24, .86, .7, .1, colour="#ffe13a")
    k.disc("cream", 2.85, -.27, .86, .5, .1)
    k.disc("window", 2.85, -.3, .86, .36, .1)
    k.box("yellow", 3.45, -.3, .2, 1.4, .1, .4, colour="#ffe13a")
    for i in range(4):
        k.box("darkwood", 3.0 + i * .3, -.33, .38, .12, .06, .22)
    k.box("red", 4.12, -.34, .17, .16, .1, .48)
