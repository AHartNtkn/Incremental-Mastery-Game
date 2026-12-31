"""A fat brass screw, and a gold edge on the plate it drives down."""


def draw(k):
    k.cyl("darkwood", 0, .65, 5.8, .4, 1.0)
    for z in (5.85, 6.2, 6.55):
        k.cyl("yellow", 0, .65, z, .6, .18)
    k.box("yellow", 0, .21, 5.4, 4.1, .06, .4)
