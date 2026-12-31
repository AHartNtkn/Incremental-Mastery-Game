"""The mill stream, with its lily pads and a duck's worth of ripples."""


def draw(k):
    k.box("sand", 3.65, -1.9, 0, 4.4, 1.35, .05)
    k.box("teal", 3.65, -1.8, 0, 4.2, 1.15, .08)
    for x, y in ((1.9, -1.2), (5.4, -.95), (2.4, -1.05)):
        k.cyl("lightleaf", x, y, .08, .34, .08)
    k.ball("pink", 1.9, -1.25, .25, .17)
