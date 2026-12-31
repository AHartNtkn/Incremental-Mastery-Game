"""Cross out zeros first: the noughts-and-crosses house, 30 over 50 on its front with both noughts struck through. Its upgrades
give it two giant red pencils, paint, a big roof, a pencil tower and a games room."""

X, W = -.85, 3.1     # the main house: its middle and its width
RUNS = {  # (column, row from the foot, width) in pixels: digits eleven wide and fifteen tall
    "three": [(1, 14, 9), (0, 13, 11), (0, 12, 11), (8, 11, 3), (8, 10, 3), (8, 9, 3), (2, 8, 8), (2, 7, 8), (2, 6, 8), (8, 5, 3), (8, 4, 3), (8, 3, 3), (0, 2, 11), (0, 1, 11), (1, 0, 9)],
    "five": [(0, 14, 11), (0, 13, 11), (0, 12, 11), (0, 11, 3), (0, 10, 3), (0, 9, 3), (0, 8, 10), (0, 7, 11), (0, 6, 11), (8, 5, 3), (8, 4, 3), (8, 3, 3), (0, 2, 11), (0, 1, 11), (0, 0, 10)],
    "zero": [(3, 14, 5), (1, 13, 9), (0, 12, 4), (7, 12, 4), (0, 11, 3), (8, 11, 3), (0, 10, 3), (8, 10, 3), (0, 9, 3), (8, 9, 3), (0, 8, 3), (8, 8, 3), (0, 7, 3), (8, 7, 3), (0, 6, 3), (8, 6, 3), (0, 5, 3), (8, 5, 3), (0, 4, 3), (8, 4, 3), (0, 3, 3), (8, 3, 3), (0, 2, 4), (7, 2, 4), (1, 1, 9), (3, 0, 5)],
}


def draw(k):
    k.box("lightwood", X, 0, 0, W, 2.6, 2.05)
    k.door(X, 0, h=1.75, mat="red")
    k.windows((X - 1.12, X + 1.12), 0, .5, .6, 1.0)
    k.box("cream", X, 0, 2.05, W, 2.4, 5.45)
    k.box("cream", X, -.1, 4.55, W, .15, .38)          # the line between thirty and fifty
    k.box("cream", X, -.1, 7.38, W, 2.5, .14)
    k.box("card", X, .1, 7.52, W - .3, 2.2, .04)
    for name, x, z in (("three", -1.45, 5.14), ("zero", -.1, 5.14), ("five", -1.45, 2.29), ("zero", -.1, 2.29)):
        for col, row, n in RUNS[name]:      # each a run of pixels
            k.box("navy", x + (col + n / 2 - 5.5) * .1, -0.04, z + row / 7, n * .1, .02, 1 / 7, no_shadow=True)
    for zc in (6.21, 3.36):                              # a thin red stroke up through each nought
        k.leaning("red", -.8, zc - .56, .74, zc + .13, -.4, .15, .15, no_shadow=True, colour="#e2604f")
