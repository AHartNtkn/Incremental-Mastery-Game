"""A red carpet up to the bridge."""


def draw(k):
    def carpet():
        k.box("red", 0, -1.85, 0, 1.45, 1.85, .18)
        for x in (-.62, .62):
            k.box("yellow", x, -1.86, 0, .12, 1.85, .2)
    k.on_ground(carpet)
