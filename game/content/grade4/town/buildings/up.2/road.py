"""A road up to the door, with an arrow painted on it."""


def draw(k):
    def road():
        k.box("black", 0, -2.0, 0, 2.6, 1.95, .04)
        k.box("white", 0, -1.9, .04, .3, .45, .02)
        for i in range(5):
            k.box("white", 0, -1.45 + i * .1, .04, 1.2 - i * .24, .1, .02)
    k.on_ground(road)
