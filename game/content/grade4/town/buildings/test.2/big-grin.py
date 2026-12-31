"""A great big grin with teeth and a pink tongue."""


def draw(k):
    k.box("black", -2.55, -1.44, 2.42, 1.3, .08, .42, no_shadow=True)
    for x in (-3.3, -1.8):
        k.box("black", x, -1.42, 2.68, .2, .08, .2, no_shadow=True)
    for x in (-2.83, -2.27):
        k.box("white", x, -1.47, 2.62, .4, .05, .22, no_shadow=True)
    k.box("pink", -2.55, -1.48, 2.42, .7, .05, .16, no_shadow=True)
