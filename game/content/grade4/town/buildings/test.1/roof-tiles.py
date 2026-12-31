"""The roof gets its teal tiles, a cream ridge, and two little windows that match."""


def draw(k):
    k.gable("teal", -.6, -.01, 5.21, 9.4, 3.1, 1.71, ridge="x")
    for i in range(1, 4):
        k.box("teal", -.6, 3.1 * i / 8 - .12, 5.21 + 1.71 * i / 4, 9.4, .1, .07, colour="#2f7080", no_shadow=True)
    k.box("cream", -.6, 1.39, 6.85, 9.6, .31, .22)
    for x in (-4.4, -1.3):
        k.box("navy", x, .1, 5.2, 1.4, 1.6, 1.5)
        k.gable("orange", x, -.1, 6.7, 1.7, 1.5, .85)
        k.window(x, .1, 5.45, .7, .95)
