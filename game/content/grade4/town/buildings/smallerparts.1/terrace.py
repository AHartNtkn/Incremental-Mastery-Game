"""A wooden terrace along the whole front."""


def draw(k):
    k.on_ground(lambda: k.box("lightwood", 0, -1.0, 0, 7.6, .85, .06))
