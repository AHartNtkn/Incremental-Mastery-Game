"""White trim along the eaves and a yellow front door."""


def draw(k):
    for s in (-1, 1):
        k.box("white", s * 3.1, -.12, 3.08, 3.0, .08, .44)
    k.door(0, -.22, 0, mat="yellow", step=False)
    k.box("yellow", 0, -.4, 0, 1.2, .06, 1.8, colour="#fff23c")
