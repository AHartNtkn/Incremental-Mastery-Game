"""The wide window in the pig's side, with three stacks of everything saved so far."""


def draw(k):
    k.box("cream", -.35, -.36, 3.1, 3.1, .5, 2.05)
    k.box("navy", -.35, -.47, 3.25, 2.8, .2, 1.75)
    for x, n in ((-1.2, 3), (-.35, 4), (.5, 5)):
        for i in range(n):
            k.box("yellow", x, -.62, 3.25 + i * .32, .65, .15, .2, no_shadow=True)
            k.box("crust", x, -.59, 3.45 + i * .32, .65, .12, .12, no_shadow=True)
