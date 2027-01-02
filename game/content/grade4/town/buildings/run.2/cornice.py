"""The cream crown: a band along the top of the front, a rim round the roof."""


def draw(k):
    k.box("cream", 0, -.1, 3.12, 5.36, .22, .4)
    for side in (-1, 1):
        k.box("cream", side * 2.55, .12, 3.4, .22, 1.98, .14)
    k.box("cream", 0, 1.9, 3.4, 5.3, .2, .14)
