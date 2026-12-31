"""A floor of dark red-brown boards in front of the door, to play and tell stories on."""


def draw(k):
    def floor():
        k.box("wood", 0, -1.9, 0, 5.0, 1.78, .05)
        for i in range(1, 8):   # boards running toward the door
            k.box("darkwood", -2.5 + i * .625, -1.9, 0, .1, 1.78, .06)
        k.box("red", 0, -1.9, 0, 5.0, .24, .07)
    k.on_ground(floor)
