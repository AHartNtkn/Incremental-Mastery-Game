"""Two pairs of red wellies: four boots, two by two."""


def draw(k):
    for x in (.3, .85, 2.25, 2.8):
        k.cyl("red", x, -1.2, 0, .23, .9)
        k.cyl("cream", x, -1.2, .9, .26, .18)
        k.box("red", x, -1.65, 0, .46, .5, .3)
