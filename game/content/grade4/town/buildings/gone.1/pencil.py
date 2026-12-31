"""A great yellow pencil, drawing the house back."""

def draw(k):
    ux, uz = .4, .9165
    for mat, a, b, thick in (("black", 0, .26, .2), ("bread", .26, .72, .4), ("yellow", .72, 2.0, .6), ("metal", 2.0, 2.2, .62), ("pink", 2.2, 2.5, .6)):
        k.leaning(mat, 3.6 + ux * a, 5.7 + uz * a, 3.6 + ux * b, 5.7 + uz * b, -.4, thick, .4)
