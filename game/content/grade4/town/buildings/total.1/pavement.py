"""A chequered pavement along the front."""


def draw(k):
    def tiles():
        for i in range(14):
            for j in range(2):
                k.box("cream" if (i + j) % 2 else "terracotta", -4.2 + (i + .5) * .6, -2.0 + j * .46, 0, .6, .46, .07)
    k.on_ground(tiles)
