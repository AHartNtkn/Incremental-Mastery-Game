"""A notebook lies open-faced on the top, ruled and ring-bound."""


def draw(k):
    k.box("purple", 0, -.15, 7.95, 4.35, 2.9, .12)
    k.box("lined", 0, .1, 7.95, 4.05, 2.4, .2)
    for i in range(7):
        k.box("black", -1.8 + i * .6, 2.25, 7.95, .22, .45, .42)
