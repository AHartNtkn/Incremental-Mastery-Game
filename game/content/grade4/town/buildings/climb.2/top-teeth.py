"""Five big white teeth in the upper jaw."""


def draw(k):
    for i in range(5):
        x = -2.55 + i * .9
        z = 6.8 - (x + 2.7) * .457 - .85
        k.cone("white", x, .45, z - .95, 0, .4, 1.0)
