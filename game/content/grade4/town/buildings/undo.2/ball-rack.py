"""A rack of bright balls beside the run-up."""


def draw(k):
    k.box("teal", 2.8, -1.9, 0, 2.1, .75, .4)
    for x, m in ((2.13, "blue"), (2.8, "red"), (3.47, "yellow")):
        k.ball(m, x, -1.55, .72, .38)
