"""Planks all along the front."""


def draw(k):
    def deck():
        k.box("wood", 0, -2.0, 0, 7.8, .55, .06)
        k.box("cream", 0, -2.0, 0, 7.8, .14, .1)
    k.on_ground(deck)
