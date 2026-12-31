"""The giant's mallet, standing on the pad."""


def draw(k):
    k.leaning("darkwood", 2.85, .5, 3.7, 2.6, -1.55, .3, .2)
    k.ball("red", 3.72, -1.5, 2.65, .22)
    k.rod("purple", 2.8, -1.5, .55, .33, 1.5)
    for dx in (-.64, .64):
        k.rod("cream", 2.8 + dx, -1.52, .55, .36, .22)
