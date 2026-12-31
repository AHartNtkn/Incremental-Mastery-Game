"""A sunny yellow door under its striped awning."""


def draw(k):
    k.door(0, 0, w=1.4, h=1.8, mat="yellow", step=False)
    k.awning(0, 0, 2.45, 1.9, "yellow", "cream", .8)
