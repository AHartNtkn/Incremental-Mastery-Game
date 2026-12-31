"""A smooth cream floor in front of the door, to play and tell stories on."""


def draw(k):
    k.on_ground(lambda: [k.box("cream", 0, -1.9, 0, 5.0, 1.78, .05),
                         k.box("blue", 0, -1.9, 0, 5.0, .2, .07),
                         *[k.box("tape", x, -1.7, 0, .1, 1.56, .06) for x in (-.85, .85)]])
