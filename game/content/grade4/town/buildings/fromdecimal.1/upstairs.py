"""An upstairs tasting room under a red and white roof."""


def draw(k):
    k.box("teal", 2.3, 0, 5.0, 3.3, 1.5, 1.6)
    k.box("cream", 2.3, -.06, 5.0, 3.36, .1, .22)
    for x in (1.5, 3.1):
        k.window(x, 0, 5.5, .9, .85)
    for i in range(5):
        k.gable("red" if i % 2 == 0 else "white", .98 + i * .66, -.2, 6.6, .66, 1.9, 1.15, ridge="x")
