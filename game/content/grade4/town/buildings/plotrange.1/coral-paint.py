"""The plank walls painted coral, with a striped awning over the shop windows."""


def draw(k):
    k.box("red", 0, -.02, 0, 7.1, .02, 2.45, colour="#ff8468", no_shadow=True)
    k.awning(1.35, 0, 2.45, 3.3, "purple", "white", .4)
