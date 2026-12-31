"""A long moat in front, parted before the door, with a crocodile in it: only its snail-stalk eyes and snout show."""


def draw(k):
    def water():
        for s in (-1, 1):
            k.box("cream", s * 3.45, -1.95, 0, 5.0, 1.25, .08)
            k.box("water", s * 3.42, -1.8, .02, 4.76, .95, .08)
    k.on_ground(water)
    crocodile(k, 3.3, -1.26)


def crocodile(k, x, y):
    """Looking toward the drawbridge: two eyes on stalks standing out of the water, and its long snout."""
    for i in range(7):                                       # its head and snout, just breaking the water
        k.ball("green", x + .2 - .25 * i, y, .03, .36, .6)
    for dx in (-1.38, -1.06):                                # its nostrils
        k.ball("green", x + dx, y - .08, .3, .15)
    for dx in (-.28, .46):
        k.cyl("green", x + dx, y - .4, .08, .14, .62)
        k.ball("white", x + dx, y - .4, .84, .3)
        k.ball("black", x + dx - .08, y - .6, .93, .14)
