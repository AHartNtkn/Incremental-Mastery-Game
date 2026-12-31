"""Compare two numbers: two towers of blocks beside each other, read from the top down. The left one wins its flag."""


def tower(k, x, mats, floor=2.3):
    for i, mat in enumerate(mats):
        k.block(mat, x, i * .12, i * floor, 3 - i * .24, 3 - i * .24, floor)
        if i:
            k.windows((x - .6, x + .6), i * .12, i * floor + .75, .65, .85)
    return len(mats) * floor


def draw(k):
    a = tower(k, -2.1, ("blueblock", "redblock", "yellowblock"))
    b = tower(k, 2.1, ("blueblock", "redblock"))
    k.door(-2.1, 0, mat="green")
    k.door(2.1, 0, mat="yellow")
    k.pyramid("redblock", -2.1, .2, a, 2.7, 2.7, 1.5)
    k.flag(-2.1, 1.5, a + 1.3, "yellow")
    k.pyramid("greenblock", 2.1, 0, b, 3, 3, 1.4)
    # the bridge where the two are read against each other
    k.box("cream", 0, 1, 3.1, 1.6, 1, .3)
    k.box("lightwood", 0, .95, 3.4, 1.6, .12, .45)
