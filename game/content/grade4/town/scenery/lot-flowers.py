"""Three beds of flowers with a path between."""


def draw(k):
    for x, y, w, mats in ((-2.2, .4, 2.8, ("pink", "white")), (2.1, .6, 2.8, ("yellow", "orange")), (0, 2.6, 4, ("purple", "bluechalk", "pink"))):
        k.on_ground(lambda: k.box("soil", x, y - .4, 0, w + .4, 1.3, .1))
        k.flowers(x, y, w=w, mats=mats)
        k.flowers(x, y + .55, w=w - .5, mats=mats[::-1])
    k.tree(3.2, 3.4, kind="tall", size=.8)
