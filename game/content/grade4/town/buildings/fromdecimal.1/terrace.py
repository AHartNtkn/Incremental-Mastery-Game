"""A plank terrace along the whole front, with two little tables and their stools."""


def draw(k):
    def deck():
        k.box("wood", 0, -2.0, 0, 7.8, .9, .1)
        k.box("cream", 0, -2.0, 0, 7.8, .14, .14)
    k.on_ground(deck)
    for x in (-2.3, .5):
        k.cyl("darkwood", x, -1.45, .1, .12, .55)
        k.cyl("white", x, -1.45, .65, .5, .1)
        for s in (-.8, .8):
            k.cyl("red", x + s, -1.5, .1, .25, .35)
