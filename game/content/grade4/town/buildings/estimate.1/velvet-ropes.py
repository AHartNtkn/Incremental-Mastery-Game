"""Gold posts and red ropes where the queue waits for the show."""


def draw(k):
    for side in (-1, 1):
        xs = [side * x for x in (1.45, 2.7, 3.95)]
        for x in xs:
            k.cyl("brass", x, -1.6, 0, .14, .9)
            k.ball("brass", x, -1.6, 1.0, .22)
        for a, b in zip(xs, xs[1:]):
            k.rope(a, .85, b, .85, -1.6, "red", sag=.25, r=.11)
