"""Two big golden wheels on candy-striped masts."""
def draw(k):
    for x in (-2.9, 2.9):
        for i in range(4):
            k.box("white" if i % 2 else "red", x, .5, 5.45 + i * .36, .56, .1, .36)
        k.disc("yellow", x, .12, 7.65, .56, .2)
        k.disc("black", x, .06, 7.65, .34, .1)
        k.disc("yellow", x, .0, 7.65, .18, .1)
