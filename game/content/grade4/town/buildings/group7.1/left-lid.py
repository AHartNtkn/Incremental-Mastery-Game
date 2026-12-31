"""The lid of the left egg box, standing open behind its four."""


def draw(k):
    k.at(0, 0, .5)
    k.box("card", -2.7, 1.75, 2.75, 2.55, .2, 3.1)
    k.box("darkwood", -2.7, 1.68, 3.0, 2.2, .08, 2.6)
