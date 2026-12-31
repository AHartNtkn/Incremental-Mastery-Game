"""A gold carpet up to the door."""


def draw(k):
    def carpet():
        for s in (-1, 1):
            k.box("cream", s * .76, -2.0, 0, .18, 1.12, .12)
        k.box("yellow", 0, -2.0, 0, 1.34, 1.12, .12)
    k.on_ground(carpet)
