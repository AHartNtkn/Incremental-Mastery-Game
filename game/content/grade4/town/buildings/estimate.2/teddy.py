"""The top prize: a great big teddy, waiting for a winner."""


def draw(k):
    x, y, fur = -3.0, -1.18, "#cf9d62"
    k.ball("card", x, y, .62, .62, colour=fur)
    k.ball("card", x, y - .05, 1.55, .5, colour=fur)
    for side in (-1, 1):
        k.ball("card", x + side * .42, y, 1.95, .2, colour=fur)
        k.ball("card", x + side * .52, y - .35, .28, .3, colour=fur)
        k.ball("card", x + side * .62, y - .15, .85, .22, colour=fur)
    k.ball("cream", x, y - .5, 1.42, .23)
    k.ball("black", x, y - .72, 1.5, .09)
    for side in (-1, 1):
        k.ball("black", x + side * .18, y - .5, 1.7, .08)
        k.box("red", x + side * .2, y - .64, .98, .34, .1, .22)
