"""The big round snout."""


def draw(k):
    k.disc("ham", 3.05, -.75, 3.85, 1.0, .6)
    for x in (2.65, 3.45):
        k.box("red", x, -.83, 3.55, .3, .1, .65, no_shadow=True)
