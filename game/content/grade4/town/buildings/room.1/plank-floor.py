"""A plank floor before the door, edged in purple."""


def draw(k):
    def floor():
        k.box("lightwood", 0, -1.6, 0, 4.5, 1.6, .12)
        k.box("purple", 0, -1.7, 0, 4.5, .3, .13)
    k.on_ground(floor)
