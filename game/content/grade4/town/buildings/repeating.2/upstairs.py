"""A whitewashed upstairs with four round red windows, like a storybook cottage."""
def draw(k):
    k.box("white", -.05, -.2, 2.08, 9.7, .18, .74)
    k.box("darkwood", -.05, -.26, 2.08, 9.7, .08, .12)
    for x in (-3.83, -1.9, 1.9, 3.8):
        k.disc("red", x, -.3, 2.52, .52, .08)
        k.disc("window", x, -.36, 2.52, .32, .08)
