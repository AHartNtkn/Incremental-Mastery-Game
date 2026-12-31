"""A bed of tulips."""


def draw(k):
    k.box("soil", 2.95, -.95, 0, 2.5, .45, .14)
    for i in range(5):
        x = 1.9 + i * .5
        k.ball("leaf", x, -.75, .18, .25)
        k.ball(("red", "yellow", "pink")[i % 3], x, -.82, .42, .23)
