"""A red and white scalloped frill along the top of the booth."""

def draw(k):
    for i in range(10):
        x = -2.7 + i * .6
        mat = "white" if i % 2 else "red"
        k.box(mat, x, -.14, 2.0, .6, .08, .3, no_shadow=True)
        k.disc(mat, x, -.14, 2.0, .24, .08, no_shadow=True)
