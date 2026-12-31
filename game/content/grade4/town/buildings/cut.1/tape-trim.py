"""A yellow measuring tape run round the foot of the shop."""


def draw(k):
    for side in (-1, 1):
        k.box("yellow", side * 2.45, -.05, 0, 3.1, .06, .6, colour="#ffeea2")
        for i in range(6):
            tall = .4 if i % 2 else .25
            k.box("black", side * (1.15 + i * .5), -.08, .6 - tall, .12, .04, tall)
