"""A golden front door with a round window in it."""


def draw(k):
    k.box("yellow", -2.2, -.1, 0, 1.6, .02, 2.0, colour="#f9cc69")
    k.box("yellow", -2.2, -.17, 0, 1.2, .02, 1.8, colour="#ffeea2")
    k.box("window", -2.2, -.2, .95, .7, .02, .65)
    k.box("navy", -1.8, -.21, .55, .18, .02, .2)
