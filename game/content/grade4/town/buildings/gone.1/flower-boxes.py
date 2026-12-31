"""Boxes of pink flowers under all the windows that are left."""
def draw(k):
    for x, z in ((-1.95, .28), (1.95, .28), (-1.6, 3.38)):
        k.box("darkwood", x, -.55 if z < 1 else -.45, z, 1.45, .45 if z < 1 else .4, .34)
        for i in range(3):
            k.ball("pink", x - .42 + i * .42, -.4 if z < 1 else -.35, z + .45, .2)
