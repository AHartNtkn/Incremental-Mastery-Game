"""A fat brass screw, and a gold edge on the plate it drives down."""


def draw(k):
    k.cyl("darkwood", 0, .65, 5.6, .4, 1.2)
    for z in (5.7, 6.15, 6.6):
        k.cyl("yellow", 0, .65, z, .6, .2)
    k.box("yellow", 0, .21, 5.2, 4.1, .06, .4)
