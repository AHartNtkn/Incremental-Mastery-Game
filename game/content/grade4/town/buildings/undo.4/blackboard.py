"""The loft wall becomes a blackboard, so that every bird stands out."""


def draw(k):
    for z, h in ((2.49, .77), (3.85, .77), (5.21, .93)):
        k.box("board", -1.1, .36, z, 4.2, .04, h)
