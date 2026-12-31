"""The paved apron in front, with its lights and the painted path to the door."""


def draw(k):
    def lay():
        k.box("eraser", 0, -1.95, 0, 9.4, 1.65, .06)
        for x in (-.6, .6):
            k.box("white", x, -1.95, .06, .2, 1.1, .02)
        for x in (-4.3, -3.2, -2.1, 2.1, 3.2, 4.3):
            k.box("yellow", x, -1.55, .06, .5, .5, .02)
    k.on_ground(lay)
