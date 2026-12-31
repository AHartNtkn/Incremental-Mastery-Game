"""The left wing's second storey, under a blue roof."""


def draw(k):
    x = -1 * 2.9
    k.box("lightwood", x, 0, 2.4, 2.6, 1.6, .9)
    k.box("cream", x, -.08, 2.4, 2.7, .12, .2)
    k.box("cream", x, -.1, 3.3, 2.6, 1.7, .2)
    k.gable("blue", x, -.1, 3.5, 2.6, 1.7, .85, ridge="x")
    for dx in (-.62, .62):
        k.window(x + dx, 0, 2.65, .7, .6)
