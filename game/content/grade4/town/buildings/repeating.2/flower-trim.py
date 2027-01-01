"""A garland of pink and yellow flowers along the whole edge of the seed box."""
def draw(k):
    for i in range(19):
        x = -4.65 + i * .505
        k.ball("leaf", x, -.05, 3.18, .2)
        k.ball("pink" if i % 2 else "yellow", x + .25, -.08, 3.22, .24)
