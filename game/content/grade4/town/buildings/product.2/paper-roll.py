"""A giant roll of paper, its end toward us in rings, ready for printing."""


def draw(k):
    k.disc("white", 3.6, -1.95, .68, .68, .5)
    for i, (mat, r) in enumerate((("bluechalk", .52), ("white", .39), ("bluechalk", .26), ("darkwood", .15))):
        k.disc(mat, 3.6, -1.96 - .01 * i, .68, r, .01)
