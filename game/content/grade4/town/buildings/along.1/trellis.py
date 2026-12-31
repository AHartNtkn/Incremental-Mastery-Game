"""A trellis wall, covered in climbing flowers."""


def draw(k):
    x = 4.12
    for dx in (-.75, 0, .75):
        k.box("white", x + dx, .1, 0, .16, .12, 4.2)
    for z in (.8, 1.9, 3.0, 4.0):
        k.box("white", x, .08, z, 1.66, .1, .14)
    for i, (dx, z, r) in enumerate(((-.45, .5, .5), (.4, 1.0, .48), (-.35, 1.75, .46), (.35, 2.4, .5), (-.4, 3.1, .48), (.3, 3.75, .46), (-.15, 4.3, .44))):
        k.ball("leaf" if i % 2 else "lightleaf", x + dx, .05, z, r)
        k.ball(("pink", "yellow", "white")[i % 3], x + dx, -.45, z + .05, .25)
        k.ball(("yellow", "white", "pink")[i % 3], x - dx * .8, -.2, z + .35, .16)
