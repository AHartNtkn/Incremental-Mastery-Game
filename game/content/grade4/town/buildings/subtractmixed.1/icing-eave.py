"""A thick eave of white icing with pink dabs along the shop roof."""


def draw(k):
    k.box("white", -2.53, -.15, 2.67, 4.44, .25, .6)
    for i in range(7):
        k.box("pink", -4.45 + i * .64, -.19, 2.67, .34, .04, .38)
