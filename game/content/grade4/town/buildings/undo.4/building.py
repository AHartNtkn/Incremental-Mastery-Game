"""Undo dividing: a pigeon post. Three flights of four walk home along three boards into one loft: twelve birds again."""

BIRD = ["....ww..",
        "...wwkw.",
        "...wwwoo",
        "...www..",
        "wwwwwww.",
        ".wbbbbw.",
        "..wwww.."]
INK = {"w": "chalk", "b": "bluechalk", "k": "black", "o": "orange"}


def draw(k):
    # the plank post office below, the loft above
    k.box("lightwood", -.15, 0, 0, 6.5, 2.2, 2.2)
    k.box("wood", -.15, .4, 2.2, 6.5, 1.2, 4.15)
    k.door(0, 0, h=1.7, mat="red")
    for s in (-1, 1):
        k.window(s * 2.15, 0, .55, 1.0, 1.0)
    # the one door they all go in by
    k.box("black", 2.25, .34, 2.35, 1.3, .1, 3.0)
    k.disc("black", 2.25, .34, 5.35, .65, .1)
    # three boards, four birds on each
    for z in (2.35, 3.71, 5.07):
        k.box("darkwood", -1.05, .1, z, 4.4, .35, .14)
        # one pixel of art a dot: a unit of height is 7.071 pixels up the picture
        up = 7.0711
        base = round((z + .14 + .1) * up) / up - .1
        for x in (-2.6, -1.6, -.6, .4):
            for j, row in enumerate(reversed(BIRD)):
                for i, c in enumerate(row):
                    if c != ".":
                        k.box(INK[c], x + (i - 3.5) * .1, .1, base + j / up, .1, .01, 1 / up, no_shadow=True)
