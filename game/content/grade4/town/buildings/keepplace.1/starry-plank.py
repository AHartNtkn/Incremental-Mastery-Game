"""The top bunk's long plank, painted blue with yellow stars."""


def draw(k):
    k.box("blue", 0, -.34, 3.2, 5.8, .06, .55)
    for i in range(7):
        x = -2.4 + i * .8
        k.box("yellow", x, -.37, 3.27, .14, .03, .42, no_shadow=True)
        k.box("yellow", x, -.37, 3.4, .4, .03, .16, no_shadow=True)
