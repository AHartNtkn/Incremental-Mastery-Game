"""Two little white tables and their red stools."""


def draw(k):
    for x in (-2.0, .1):
        k.cyl("darkwood", x, -.95, 0, .12, .55)
        k.cyl("white", x, -.95, .55, .45, .1)
        for s in (-.68, .68):
            k.cyl("red", x + s, -1.0, 0, .22, .35)
