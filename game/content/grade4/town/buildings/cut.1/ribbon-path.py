"""A wide pink ribbon rolled out from the doorstep."""


def draw(k):
    def path():
        k.box("pink", 0, -2.0, 0, 2.3, 1.15, .1)
        for x in (-.95, .95):
            k.box("red", x, -2.0, .1, .4, 1.15, .02)

    k.on_ground(path)
