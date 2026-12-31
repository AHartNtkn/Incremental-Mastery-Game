"""The cable runs on, down to a little pylon at each side."""
def draw(k):
    for side in (-1, 1):
        x = side * 4.55
        k.box("yellowblock", x, -.35, 0, .8, .8, .8, colour="#ffeea2")
        k.box("metal", x, -.1, .8, .3, .3, 4.5)
        k.disc("black", x, -.4, 5.3, .32, .3)
        k.disc("yellow", x, -.5, 5.3, .13, .15)
        a, b = (x, 5.55), (side * 3.54, 7.9)
        x0, x1 = (a, b) if side < 0 else (b, a)
        k.leaning("black", *x0, *x1, -.3, .14, .15, no_shadow=True)
