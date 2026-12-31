"""A red carpet from the street to the door, edged in gold."""


def draw(k):
    def lay():
        k.box("yellow", 0, -2.0, 0, 2.0, 1.1, .08)
        k.box("red", 0, -2.0, 0, 1.6, 1.1, .12)
    k.on_ground(lay)
