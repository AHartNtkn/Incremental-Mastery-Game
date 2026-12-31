"""A purple warehouse roof rising behind the big crates."""
HIGH, EDGE, W, RISE = 5.6, -.2, .65, .5   # the tower's top, where the stairs start, and each tread


def draw(k):
    k.box("cream", -4.1, 1.85, HIGH + .3, 1.6, 1.15, 1.2)
    k.gable("purple", -4.1, 1.75, HIGH + 1.5, 1.8, 1.3, 1.7, ridge="y")
