"""Every pencil on all three storeys gets its point."""


def draw(k):
    for level, n in enumerate((12, 6, 3)):
        y, z = .2 + .55 * level, 2.34 + 1.45 * level
        w = 4.8 / n
        for i in range(n):
            x, v = -2.4 + i * w + (w - .1) / 2, w - .1
            k.gable("bread", x, y - .15, z + 1.0, v, .2, .55)
            k.gable("black", x, y - .17, z + 1.3, v * .45, .2, .27)
