"""Two stumps gnawed to points, and a plank step between them."""


def draw(k):
    k.box("lightwood", 0, -1.75, 0, 1.6, .75, .16)
    for s in (-1, 1):
        k.cyl("wood", s * 1.13, -1.5, 0, .3, .55)
        k.cone("bread", s * 1.13, -1.5, .55, .3, .04, .55)
