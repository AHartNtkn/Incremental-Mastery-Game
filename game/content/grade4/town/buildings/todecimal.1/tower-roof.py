"""The great ruler's blue roof, with a red flag."""


def draw(k):
    k.gable("blue", 0, -.55, 10.7, 3.3, 2.2, 1.2, ridge="y")
    k.flag(0, .2, 11.7, "red", h=1.9)
