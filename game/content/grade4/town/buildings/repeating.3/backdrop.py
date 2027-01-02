"""A tall night-blue scenery wall behind the shape friends, with golden stars, the same on both sides."""


def draw(k):
    for side in (-1, 1):
        for x, width, top in ((1.95, 1.2, 6.3), (3.05, 1.0, 5.6), (3.95, .8, 4.9)):
            k.box("navy", side * x, 1.3, 2.8, width, .25, top - 2.8)
            k.box("yellow", side * x, 1.25, top, width, .35, .25, colour="#ffe000")
        for x, z in ((1.7, 5.6), (2.8, 4.9), (4.0, 4.3)):
            k.box("yellow", side * x, 1.22, z, .5, .05, .2, colour="#ffe000")
            k.box("yellow", side * x, 1.22, z - .2, .18, .05, .6, colour="#ffe000")
