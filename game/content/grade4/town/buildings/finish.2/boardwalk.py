"""A plank boardwalk the whole width of the mill."""


def draw(k):
    k.on_ground(lambda: [k.box("wood", -4.53 + i * .823, -1.95, 0, .8, 1.68, .14) for i in range(12)])
