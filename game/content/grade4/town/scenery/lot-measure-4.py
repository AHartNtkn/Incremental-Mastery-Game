"""An hourglass, half run."""


def draw(k):
    for z in (0, 4.2):
        k.cyl("lightwood", 0, 2, z, 1.5, .35)
    k.cone("glass", 0, 2, .35, 1.2, .2, 1.95)
    k.cone("glass", 0, 2, 2.3, .2, 1.2, 1.9)
    k.cone("yellow", 0, 2, .35, 1.24, .74, 1)
    k.cone("yellow", 0, 2, 2.3, .23, .88, 1.3)
    for side in (-1, 1):
        k.cyl("darkwood", side * 1.35, 1.6, .3, .13, 3.9)
    k.bush(-2.8, .9, r=.55)
    k.tree(3, 2.7, size=.85)
