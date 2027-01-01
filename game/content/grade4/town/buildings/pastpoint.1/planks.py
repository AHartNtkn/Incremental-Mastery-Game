"""A driveway of thick planks for the digger to roll out on."""


def draw(k):
    def lay():
        for i in range(7):
            k.box("lightwood" if i % 2 else "wood", -4.6 + i * .75, -2.0, 0, .75, .95, .05)
    k.on_ground(lay)
