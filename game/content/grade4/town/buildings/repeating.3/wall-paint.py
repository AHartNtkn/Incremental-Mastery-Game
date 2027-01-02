"""The walls painted rosy pink, round the windows."""


def draw(k):
    for side in (-1, 1):
        def paint(x0, x1, z0, z1):
            k.box("pink", side * (x0 + x1) / 2, -.03, z0, x1 - x0, .03, z1 - z0, colour="#ffc0b8", no_shadow=True)
        paint(1.9, 4.45, .14, .3)
        paint(1.9, 4.45, 1.69, 1.82)
        for x0, x1 in ((1.9, 1.98), (3.02, 3.18), (4.22, 4.45)):
            paint(x0, x1, .46, 1.69)
