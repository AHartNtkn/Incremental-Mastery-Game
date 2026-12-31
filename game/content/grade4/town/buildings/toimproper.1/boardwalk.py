"""A wooden boardwalk up to the door."""


def draw(k):
    def lay():
        k.box("lightwood", .3, -1.9, 0, 4.0, 1.7, .12)
        k.box("red", .3, -1.95, 0, 4.0, .2, .16)
    k.on_ground(lay)
