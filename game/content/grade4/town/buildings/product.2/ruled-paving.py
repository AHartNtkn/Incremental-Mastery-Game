"""A pavement like a page of ruled paper, with its red margin."""


def draw(k):
    def page():
        k.box("white", -1.02, -1.9, 0, 7.86, 1.7, .08)
        for y in (-1.55, -1.05, -.55):
            k.box("bluechalk", -1.02, y, .08, 7.86, .13, .02)
        k.box("red", -3.9, -1.9, .1, .16, 1.7, .02)
    k.on_ground(page)
