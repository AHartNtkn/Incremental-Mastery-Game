"""Percy, the great post pigeon, a sealed letter in his beak."""

INK = {"b": "bluechalk", "w": "chalk", "d": "blue", "k": "black", "o": "orange", "t": "teal", "r": "red", "c": "cream", "e": "wood"}


def big():
    W, H = 30, 27
    g = [["."] * W for _ in range(H)]

    def oval(c, cx, cy, rx, ry):
        for j in range(H):
            for i in range(W):
                if ((i - cx) / rx) ** 2 + ((j - cy) / ry) ** 2 <= 1:
                    g[j][i] = c

    def bar(c, i0, j0, w, h):
        for j in range(j0, j0 + h):
            for i in range(i0, i0 + w):
                g[j][i] = c

    for i in range(9):   # tail
        bar("d", i, 11 + i // 2, 1, 5)
    oval("b", 14, 16, 9, 6.6)        # body
    oval("b", 18, 11, 5, 7)          # neck
    oval("t", 18.5, 10.5, 4.6, 2.4)
    oval("w", 19, 16.5, 4.4, 4.6)    # breast
    oval("b", 19, 5.5, 5.4, 5.2)     # head
    oval("d", 11.5, 15, 6.5, 3.8)    # wing
    bar("b", 8, 14, 8, 1)
    bar("b", 9, 17, 7, 1)
    bar("w", 20, 3, 3, 3)
    bar("k", 21, 4, 2, 2)
    bar("o", 24, 6, 3, 2)
    bar("e", 20, 7, 9, 9)            # the letter
    bar("c", 21, 8, 7, 7)
    for n in range(3):
        bar("e", 21 + n, 8 + n, 1, 1)
        bar("e", 27 - n, 8 + n, 1, 1)
    bar("r", 23, 11, 3, 2)
    for i in (11, 16):               # feet
        bar("o", i, 22, 2, 4)
        bar("o", i - 1, 25, 5, 2)
    return ["".join(row)[3:-1] for row in g]


def draw(k):
    for j, row in enumerate(reversed(big())):
        for i, c in enumerate(row):
            if c != ".":
                k.box(INK[c], (i - 12.5) * .1, 1.0, 6.35 + j / 7, .1, .05, 1 / 7, no_shadow=True)
