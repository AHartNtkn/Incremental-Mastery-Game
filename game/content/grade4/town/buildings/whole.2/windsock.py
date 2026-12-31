"""The striped windsock."""


def draw(k):
    k.box("white", -2.08, .9, 2.2, .18, .18, 3.1)
    for i, m in enumerate(("red", "white", "red", "white")):
        k.box(m, -2.34 - i * .34, .85, 4.55 - i * .07, .34, .2, .74 - i * .11)
