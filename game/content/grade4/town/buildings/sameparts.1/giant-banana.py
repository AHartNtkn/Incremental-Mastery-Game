"""A banana as long as a resident."""

def draw(k):
    x, y = 4.1, -1.62
    for i in range(17):
        t = (i - 8) / 8
        k.ball("yellow", x + .65 * t, y, .32 + .72 * t * t, .34 - .13 * t * t)
    k.ball("cocoa", x + .72, y, 1.2, .15)
    k.ball("cocoa", x - .72, y, 1.12, .12)
