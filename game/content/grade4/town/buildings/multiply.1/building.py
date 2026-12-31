"""Long multiplication: a greenhouse of rows by columns, a bed of seedlings for each line, the panes ruled off in squares."""


def draw(k):
    k.box("lightwood", 0, 0, 0, 7, 4, .6)
    k.box("greenhouse", 0, .1, .6, 6.8, 3.8, 2.4)
    k.gable("greenhouse", 0, .1, 3, 6.8, 3.8, 2.2)
    for x in (-3.4, -1.7, 1.7, 3.4):
        k.box("white", x, 0, .6, .16, .14, 2.4 + (1 if abs(x) < 2 else 0))
    k.box("white", 0, 0, 2.95, 7, .14, .16)
    k.gable("white", 0, -.05, 3, 7.2, .18, 2.3)
    k.gable("greenhouse", 0, -.1, 3.05, 6.4, .1, 2.05)
    k.box("white", 0, -.14, 3, .16, .1, 1.9)
    k.box("white", 0, .1, 5.12, .2, 3.8, .15)
    k.door(0, .05, w=1.3, h=2.1, mat="green")
    # one tray of seedlings a side, in rows and columns
    for side in (-1, 1):
        k.box("terracotta", side * 2.4, -1, 0, 2.2, .9, .5)
        k.box("soil", side * 2.4, -.9, .4, 2, .7, .14)
        for i in range(4):
            for j in range(2):
                k.ball("lightleaf" if (i + j) % 2 else "leaf", side * 2.4 - .72 + i * .48, -.72 + j * .36, .72, .2, 1.3)
