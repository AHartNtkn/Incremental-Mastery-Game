"""Compare two numbers: two towers of blocks, floor against floor, a little > on the bridge between. The taller one flies the flag."""

T = 2.55   # tower middles
F = 2.2    # a storey
D = 1.3    # towers are shallow, so that a roof never reaches up to look like another storey


def tower(k, x, mats):
    for i, mat in enumerate(mats):
        w = 3 - i * .2
        # the third storey a true yellow, so it is not taken for bare wood
        k.box(mat, x, i * .1, i * F, w, D, F, **({"colour": "#fff000"} if mat == "yellowblock" else {}))
        k.box("cream", x, i * .1 - .04, i * F, w + .04, D + .08, .12)
        if i:
            k.windows((x - .65, x + .65), i * .1, i * F + .92, .45, .55)
    # a plain grey lid, so that the top is not read as one more storey
    top = len(mats) - 1
    k.box("metal", x, top * .1, len(mats) * F, 3 - top * .2, D, .14)


def draw(k):
    tower(k, -T, ("blueblock", "redblock", "yellowblock"))
    tower(k, T, ("blueblock", "redblock"))
    k.door(-T, 0, mat="green")
    k.door(T, 0, mat="yellow")
    # the winner's flag
    a = 3 * F
    k.box("cream", -T, 1.0, a, .2, .2, 4.3)
    k.box("yellow", -T + .65, .97, a + 3.4, 1.1, .1, .8, colour="#ffdc20", no_shadow=True)
    # the bridge where the two are read against each other
    k.box("cream", 0, .35, 2.6, 2.1, 1.2, .24)
    k.box("cream", 0, .5, 2.84, 1.7, .3, 2.1)
    k.box("navy", 0, .42, 2.98, 1.44, .1, 1.84)
    k.leaning("yellow", -.45, 4.6, .5, 3.9, .3, .32, .12, no_shadow=True, colour="#ffdc20")
    k.leaning("yellow", -.45, 3.2, .5, 3.9, .3, .32, .12, no_shadow=True, colour="#ffdc20")
