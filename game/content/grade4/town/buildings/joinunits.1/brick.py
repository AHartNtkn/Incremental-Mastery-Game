"""Red brick over the planks, round the doors, the ladder board and the window."""


def draw(k):
    def brick(x0, x1, z0, z1, y):
        k.box("redblock", (x0 + x1) / 2, y, z0, x1 - x0, .03, z1 - z0)

    for s in (-1, 1):
        def side(a, b, z0, z1, y=-.03):
            brick(min(s * a, s * b), max(s * a, s * b), z0, z1, y)
        # round the garage door
        side(1.62, 1.98, 0, 3.0)
        side(4.22, 4.6, 0, 3.0)
        side(1.98, 4.22, 2.75, 3.0)
        # the tower: beside the front door, beside the board, beside the window
        side(.85, 1.6, 0, 1.95, -.23)
        side(1.47, 1.6, 2.4, 8.2, -.23)
        side(1.22, 1.6, 8.4, 10.15, -.23)
