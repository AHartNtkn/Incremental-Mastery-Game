"""A green front door under a striped awning."""
def draw(k):
    k.door(0, .04, w=1.2, h=1.6, mat="green", step=False)
    k.box("cream", 0, -.13, 0, .12, .04, 1.3)
    for x in (-.24, .24):
        k.box("yellow", x, -.14, .6, .2, .04, .22)
    k.awning(0, .02, 2.0, 1.6, "red", "white", .32)
