"""The big red roof, with its round window."""


def draw(k):
    k.gable("red", -.4, -.12, 7.52, 1.84, 2.5, 1.7, ridge="y")
    k.disc("cream", -.4, -.2, 8.15, .42, .08)
    k.disc("window", -.4, -.24, 8.15, .28, .04)
