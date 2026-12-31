"""A red carpet with golden edges, from the door out to the street."""


def draw(k):
    def carpet():
        k.box("yellow", 0, -2.0, 0, 2.4, 1.3, .15, colour="#ffe000")
        k.box("red", 0, -2.0, 0, 1.9, 1.3, .18)
    k.on_ground(carpet)
