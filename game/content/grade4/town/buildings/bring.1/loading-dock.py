"""A plank loading dock along the whole front."""


def draw(k):
    k.on_ground(lambda: k.box("lightwood", 0, -1.45, 0, 10, 1.15, .12))
