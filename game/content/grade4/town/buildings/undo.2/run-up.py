"""The wide run-up to the door, with its gutters and arrows."""


def draw(k):
    def lane():
        k.box("lightwood", 0, -2.0, .14, 2.8, 1.05, .02)
        k.box("lightwood", 0, -2.0, 0, 2.8, 1.9, .14)
        for x in (-1.52, 1.52):
            k.box("black", x, -2.0, 0, .24, 1.9, .16)
        for x, y in ((0, -1.05), (-.6, -1.45), (.6, -1.45)):
            for i, w in enumerate((.42, .26, .1)):
                k.box("red", x, y + .14 * i, .16, w, .14, .02)
    k.on_ground(lane)
