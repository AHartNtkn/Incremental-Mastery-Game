"""A path of golden waffle tiles from the door to the street."""


def draw(k):
    k.on_ground(lambda: [k.box("crust" if (i + j) % 2 else "cheese", -.6 + i * .6, -1.95 + j * .45, 0, .6, .45, .1) for i in range(3) for j in range(2)])
