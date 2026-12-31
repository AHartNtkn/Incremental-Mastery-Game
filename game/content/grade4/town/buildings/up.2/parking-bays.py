"""Two parking spaces, each with a big P painted on it."""


def draw(k):
    def bays():
        for c in (-2.25, 2.25):
            k.box("black", c, -1.85, 0, 1.75, 1.55, .04)
            k.box("cream", c - .28, -1.7, .04, .2, 1.25, .02)
            for y in (-.65, -1.15):
                k.box("cream", c + .08, y, .04, .72, .2, .02)
            k.box("cream", c + .42, -1.15, .04, .2, .7, .02)
    k.on_ground(bays)
