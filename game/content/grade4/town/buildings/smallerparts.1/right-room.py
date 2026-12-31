"""The batter room: a wing under the iron's right end."""


def draw(k):
    x = 1 * 2.625
    k.box("teal", x, 0, 0, 1.85, 4.2, 3.2)
    k.box("cream", x, -.06, 0, 1.9, .1, .25)
    k.window(x, 0, 1.0, 1.25, 1.3)
    k.box("lightwood", x, -.4, .45, 1.6, .34, .4)
    for dx in (-.5, 0, .5):
        k.ball("leaf", x + dx, -.2, .98, .24)
        k.ball("red", x + dx, -.4, .98, .18)
