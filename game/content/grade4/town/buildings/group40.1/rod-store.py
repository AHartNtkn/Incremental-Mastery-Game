"""Rod Store: a little tower where the packed rods stand upright, ten cubes each."""


def draw(k):
    k.box("yellowblock", -4.2, .1, 0, 1.5, 1.8, .5)
    k.box("cream", -4.2, .8, .5, 1.5, 1.1, 3.7)
    for x in (-4.55, -3.85):
        k.box("blue", x, .25, .5, .55, .5, 3.7)
        for j in range(1, 10):
            k.box("cream", x, .22, .5 + .37 * j, .57, .05, .09)
    k.box("cream", -4.2, 0, 4.2, 1.56, 2.1, .2)
    k.pyramid("redblock", -4.2, .1, 4.4, 1.5, 1.9, 1.3)
