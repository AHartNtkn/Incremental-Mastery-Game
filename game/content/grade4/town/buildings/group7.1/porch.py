"""A plank porch along the whole front, either side of the doorstep and before it."""


def draw(k):
    def planks():
        for x in (-2.5, 2.5):
            k.box("lightwood", x, -2.0, 0, 2.9, 1.5, .14)
        k.box("lightwood", 0, -2.0, 0, 2.1, .75, .14)
    k.on_ground(planks)
