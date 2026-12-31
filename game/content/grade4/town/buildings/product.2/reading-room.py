"""A reading room on the side, with a great open book standing on its roof."""


def draw(k):
    k.box("lightwood", 3.92, .1, 0, 2.0, 2.0, 2.4)
    k.window(3.92, .1, .5, 1.0, 1.3)
    k.box("cream", 3.93, 0, 2.4, 2.06, 2.1, .2)
    k.box("blue", 3.93, .35, 2.6, 2.06, .3, 1.9)
    for side in (-.47, .47):
        k.box("white", 3.93 + side, .28, 2.78, .86, .07, 1.7)
        for i, z in enumerate((3.1, 3.55, 4.0)):
            k.box("bluechalk", 3.93 + side, .25, z, .6, .03, .14)
    k.box("red", 3.93, .22, 2.45, .16, .05, 1.4)
