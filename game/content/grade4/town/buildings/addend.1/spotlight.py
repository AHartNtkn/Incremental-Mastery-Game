"""The gap for the missing number, lit up bright yellow."""


def draw(k):
    k.box("yellow", -.6, -.3, 2.9, 1.6, .2, 2.3, colour="#ff9c50")
    k.box("yellow", -.6, -.36, 2.95, 1.3, .1, 2.2, colour="#fffa60", text="?", ink="red", letter=3)
