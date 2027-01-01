"""A grand red door under a striped porch."""


def draw(k):
    k.box("white", 0, .1, 0, 1.9, .2, 1.9)
    k.door(0, .1, mat="red", step=False)
    k.box("yellow", .32, -.1, .8, .18, .06, .18)
    k.awning(0, .1, 2.05, 1.9, "red", "white", d=.35)
