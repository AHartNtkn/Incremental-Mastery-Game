"""Two flowerpot drums, one at each end of the stage."""


def draw(k):
    for x in (-3.67, 3.67):
        k.cyl("red", x, -1.4, 0, .5, .9)
        k.cyl("yellow", x, -1.4, 0, .53, .18)
        k.cyl("yellow", x, -1.4, .72, .53, .18)
        k.cyl("cream", x, -1.4, .9, .46, .05)
