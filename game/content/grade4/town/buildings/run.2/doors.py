"""Big red double doors with brass handles."""


def draw(k):
    k.door(0, -.04, w=1.4, h=1.8, mat="red", step=False)
    k.box("cream", 0, -.22, 0, .12, .1, 1.8)
    for x in (-.22, .22):
        k.box("brass", x, -.24, .8, .14, .1, .3)
