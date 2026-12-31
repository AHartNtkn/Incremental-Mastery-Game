"""Carry the One: a tall green flag with a 1, for the ten that moves on."""


def draw(k):
    k.box("black", -3.0, 3.1, 3.0, .14, .14, 4.4)
    k.sign("1", -2.4, 3.13, 6.0, .85, 1.1, "green", "white", letter=1)
