"""Two Thirds Sign: what every storey says, hung out where the whole street can read it."""

LIFE = dict(does="admire", at=(4.1, -1.15, 0), face="back")


def draw(k):
    y = .45
    k.box("wood", 3.5, y + .25, 4.75, 2.4, .2, .18)
    for x in (2.9, 4.1):
        k.box("black", x, y + .3, 4.4, .2, .1, .4)
    k.box("red", 3.5, y, 2.4, 2.4, .2, 2.05)
    k.box("white", 3.5, y - .06, 2.55, 2.3, .1, 1.75, text="2/3", ink="black", letter=2)
