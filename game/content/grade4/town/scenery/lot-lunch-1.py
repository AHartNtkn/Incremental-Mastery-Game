"""A stall of fruit."""


def draw(k):
    k.box("lightwood", 0, 1, 0, 5.4, 2, 1.3)
    k.box("cream", 0, .9, 1.3, 5.6, 2.2, .14)
    for i in range(10):
        k.ball(("red", "orange", "lightleaf")[i // 2 % 3], -2.2 + .49 * i, 1.4 + .8 * (i % 2), 1.75, .33)
    for side in (-1, 1):
        k.box("darkwood", side * 2.6, 2.6, 1.3, .16, .16, 2.7)
    k.awning(0, 3, 4.6, 5.8, "red", "white", 2)
