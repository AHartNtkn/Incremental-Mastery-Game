"""Three cardboard boxes in a row, like a terrace. It stands in for a building 12 units wide that isn't drawn yet."""


def draw(k):
    for x, w, h, mat in ((-3, 3, 4.4, "card"), (0, 3, 5.6, "lightwood"), (3, 3, 3.8, "card")):
        k.box(mat, x, 0, 0, w - .06, 4, h)
        k.gable(mat, x, -.2, h, w + .2, 4.3, 1.4)
        k.window(x - .7, 0, h - 1.5, h=.9)
        k.window(x + .7, 0, h - 1.5, h=.9)
        k.door(x, 0, mat="white")
