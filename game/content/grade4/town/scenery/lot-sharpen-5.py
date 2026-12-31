"""A grindstone in its frame, with a trough of water."""


def draw(k):
    for side in (-1, 1):
        k.leaning("wood", side * 1.8, 0, side * .5, 2.4, .7 if side < 0 else .7, .3, .3)
        k.leaning("wood", side * 1.8, 0, side * .5, 2.4, 2, .3, .3)
    k.disc("metal", 0, 1.05, 2.3, 1.7, .8)
    k.disc("darkwood", 0, .9, 2.3, .4, 1.1)
    k.box("darkwood", 0, .8, 0, 2.6, 1.4, .6)
    k.box("water", 0, .95, .5, 2.2, 1.1, .14)
    k.pencil(-3, 1.6, 0, 3, "red")
    k.pencil(3, 1.8, 0, 2.4, "blue")
