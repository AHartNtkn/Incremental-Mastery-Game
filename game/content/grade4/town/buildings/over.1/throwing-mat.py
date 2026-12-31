"""The mat to throw from: a blue runner with a cream hem and a star in the middle of each place to stand."""


def draw(k):
    def mat():
        k.box("cream", 0, -1.95, 0, 7.6, 1.15, .04)
        k.box("blue", 0, -1.8, 0, 7.25, .85, .07)
        for x in (-2.4, 0, 2.4):
            k.cyl("cream", x, -1.38, 0, .28, .09)
    k.on_ground(mat)
