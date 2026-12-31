"""The giant gavel standing on its sounding block."""


def draw(k):
    k.cyl("darkwood", -3.8, -1.4, 0, .48, .35)
    k.leaning("lightwood", -3.8, .35, -3.8, 1.5, -1.5, .26, .2)
    k.rod("wood", -3.8, -1.4, 1.75, .42, .94)
    for x in (-4.1, -3.5):
        k.rod("brass", x, -1.4, 1.75, .45, .16)
