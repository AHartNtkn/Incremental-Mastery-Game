"""A blue porch under a blue and white striped awning."""


def draw(k):
    k.box("navy", -.35, -.37, 0, 2.02, 1.0, 2.36)
    k.door(-.35, -.35, step=False)
    k.awning(-.35, -.35, 2.9, 2.6, "navy", "white", .7)
