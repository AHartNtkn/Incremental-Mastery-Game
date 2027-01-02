"""A little pointed porch over each door, in the colour of its tower's roof."""


def draw(k):
    for x, hood in ((-2.55, "redblock"), (2.55, "greenblock")):
        k.gable(hood, x, -.4, 1.9, 1.9, .4, .55)
