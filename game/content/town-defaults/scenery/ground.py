"""A lawn that repeats: the ground of a town that has none of its own yet."""


def draw(k):
    k.on_ground(lambda: k.box("grass", 0, -30, 0, 60, 60, .05))
