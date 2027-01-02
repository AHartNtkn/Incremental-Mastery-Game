"""A chequered square before each tower."""


def draw(k):
    def floor():
        for side in (-1, 1):
            for i in range(8):
                for j in range(2):
                    k.box(("cream", "tape")[(i + j) % 2], side * (.75 + (i + .5) * .52), -1.85 + j * .8, 0, .52, .8, .16)
    k.on_ground(floor)
