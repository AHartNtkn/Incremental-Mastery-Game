"""A big blue pot brimming with white spot paint."""
def draw(k):
    k.cyl("blue", -2.15, -1.35, 0, .55, .6)
    k.cyl("white", -2.15, -1.35, .6, .48, .08)
    k.box("white", -2.15, -1.93, .1, .24, .08, .52)
    k.on_ground(lambda: k.cyl("white", -1.75, -1.7, 0, .24, .04))
