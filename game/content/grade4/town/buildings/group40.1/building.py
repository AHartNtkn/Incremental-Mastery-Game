"""Add one column: a depot whose crane sets one more cube on the rod while ten loose ones are packed into it."""


def draw(k):
    k.box("yellowblock", 0, 0, 0, 6.8, 4, 3.4)
    k.door(-1.4, 0, w=1.9, h=2.2, mat="blue")
    k.windows((1.1, 2.5), 0, 1.1)
    # the rod being built on the roof: cubes in place, and the gap the next one fills
    for i in range(3):
        k.box("blueblock", -2.5 + .9 * i, 1.2, 3.4, .86, .86, .86)
    k.box("cream", .2, 1.2, 3.4, .86, .86, .12)
    # the crane
    k.box("redblock", 2.5, 1.7, 3.4, .75, .75, 4.4)
    k.box("orange", .7, 1.8, 7.2, 5.4, .5, .5)
    k.box("metal", 3.1, 1.6, 6.8, .8, .9, .9)
    k.box("black", .2, 1.95, 5.9, .1, .1, 1.3)
    k.box("greenblock", .2, 1.6, 5.1, .86, .86, .86)
