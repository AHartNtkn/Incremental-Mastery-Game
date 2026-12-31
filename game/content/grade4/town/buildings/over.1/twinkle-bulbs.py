"""A string of coloured bulbs pinned along the foot of the number line, over the throwing wall."""

ROW = 2 ** .5 / 10      # one pixel of height
Y = -.23                # just in front of the numbers' board
COLOURS = ("#e16052", "#ffff60", "#5596c4")


def draw(k):
    z = 22 * ROW - Y        # on the pixels, just clear of where the awning goes
    k.box("black", 0, Y + .02, z + 2 * ROW, 8.2, .02, ROW, no_shadow=True)       # the string
    for i in range(17):
        x = -4 + i * .5
        for w, row in ((.2, 0), (.4, 1), (.4, 2), (.2, 3)):
            k.box("yellow", x, Y - .01, z + row * ROW, w, .03, ROW, colour=COLOURS[i % 3], no_shadow=True)
