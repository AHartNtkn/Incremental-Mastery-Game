"""Picnic Hamper: the cloth rolled on top, ready for the park."""
LIFE = dict(does="picnic", out=True)
X = -3.32


def draw(k):
    k.box("card", X, -1.15, 0, .95, .75, .65)
    k.box("darkwood", X, -1.19, .55, 1.03, .83, .14)
    for i in range(4):   # a checked cloth over the edge
        for j in range(2):
            k.box("red" if (i + j) % 2 else "white", X - .3 + i * .2, -1.24, .34 + j * .2, .2, .06, .2)
    pts = [(-.44, .65), (-.32, 1.3), (0, 1.5), (.32, 1.3), (.44, .65)]
    for (a, za), (b, zb) in zip(pts, pts[1:]):
        k.leaning("darkwood", X + a, za, X + b, zb, -.95, .18, .14)
