"""The red and cream squares in front."""


def draw(k):
    k.on_ground(lambda: [k.box("red" if (i + j) % 2 else "cream", -4.25 + .85 * i, -1.9 + .7 * j, 0, .85, .7, .1) for i in range(11) for j in range(2)])
