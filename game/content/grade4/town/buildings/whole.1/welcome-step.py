"""A cream welcome step before the door."""


def draw(k):
    k.on_ground(lambda: k.box("tape", -.35, -1.24, 0, 1.7, .72, .14))
