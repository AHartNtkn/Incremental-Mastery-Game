"""The brick oven grows a tall chimney, puffing."""


def draw(k):
    k.box("terracotta", -3.63, .1, 1.35, .74, 1.2, 4.65, no_shadow=True)
    for i, h in enumerate((1.8, 2.9, 4.0, 5.1)):
        k.box("bread", -3.8 if i % 2 else -3.46, .05, h, .36, .08, .4, no_shadow=True)
    k.box("cream", -3.6, 0, 6.0, .78, 1.4, .35, no_shadow=True)
    for x, h, r in ((-3.64, 6.9, .34), (-3.56, 7.7, .42)):
        k.ball("white", x, .5, h, r, no_shadow=True)
