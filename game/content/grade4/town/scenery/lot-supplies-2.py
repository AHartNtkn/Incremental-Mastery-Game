"""A tub of pencils set down like a planter, and a bush each side."""


def draw(k):
    for x, y, h, mat in ((-.8, 2.2, 4.4, "red"), (0, 2.5, 5, "yellow"), (.8, 2.2, 4.1, "blue"), (.3, 1.6, 3.6, "green")):
        k.pencil(x, y, .5, h, mat, .3)
    k.cyl("teal", 0, 2, 0, 1.6, 2)
    k.cyl("cream", 0, 2, 1.4, 1.66, .3)
    for side in (-1, 1):
        k.bush(side * 2.6, 1.4, r=.7, mat="leaf" if side < 0 else "lightleaf")
