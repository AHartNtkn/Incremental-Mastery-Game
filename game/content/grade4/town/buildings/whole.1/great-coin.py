"""The great gold plus coin, dropping into a slot as wide as it is."""


def draw(k):
    k.box("black", -.35, 1.28, 5.7, 3.0, .84, .29)
    k.disc("brass", -.35, 1.45, 7.2, 1.5, .45)
    k.disc("lamp", -.35, 1.3, 7.2, 1.18, .2)
    k.box("navy", -.35, 1.15, 7.0, 1.3, .15, .4, no_shadow=True)
    k.box("navy", -.35, 1.15, 6.55, .4, .15, 1.3, no_shadow=True)
