"""An enormous wedge of cheese waiting in the yard."""


def draw(k):
    x, y, w, h = -2.75, -1.76, 2.3, 1.5
    l = (h * h + w * w) ** .5
    n = (-h / l, 0, w / l)
    x0, x1 = x - w / 2, x + w / 2
    k.poly("cheese", [(n, n[0] * x0), ((1, 0, 0), x1), ((0, -1, 0), -y), ((0, 1, 0), y + .32), ((0, 0, -1), 0)], (x0, y, 0), (x1, y + .32, h))
    for a, b, r in ((.55, .45, .22), (-.15, .3, .18), (.7, 1.05, .13)):
        k.ball("crust", x + a, y, b, r, no_shadow=True)
