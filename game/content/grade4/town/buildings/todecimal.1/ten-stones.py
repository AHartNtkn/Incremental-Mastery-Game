"""Ten paving stones before the door, six of them red."""


def draw(k):
    k.on_ground(lambda: k.box("darkwood", 0, -2.0, 0, 9.3, .7, .06))
    k.on_ground(lambda: [k.box("red" if i < 6 else "white", -4.05 + i * .9, -1.95, 0, .72, .55, .14) for i in range(10)])
