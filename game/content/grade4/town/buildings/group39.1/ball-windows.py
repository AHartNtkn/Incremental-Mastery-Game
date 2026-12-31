"""The shop windows filled with bouncy balls."""


def draw(k):
    for x, mats in ((.4, ("red", "yellow", "green")), (2.3, ("yellow", "purple", "red"))):
        for dx, mat in zip((-.37, 0, .37), mats):
            k.ball(mat, x + dx, -.14, .72, .2, no_shadow=True)
        for dx, mat in zip((-.19, .19), mats[::-1]):
            k.ball(mat, x + dx, -.14, 1.03, .2, no_shadow=True)
