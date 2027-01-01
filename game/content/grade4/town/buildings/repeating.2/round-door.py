"""A round-topped red door in a tall cream surround."""


def draw(k):
    k.box("cream", 0, -.24, 0, 1.9, .08, 1.95)
    k.box("red", 0, -.34, 0, 1.4, .1, 1.05)
    k.disc("red", 0, -.34, 1.05, .7, .1)
    k.disc("brass", .35, -.42, .9, .14, .08)
    k.on_ground(lambda: k.box("tape", 0, -1.05, 0, 1.9, .8, .16))
