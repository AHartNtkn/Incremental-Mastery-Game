"""Find the missing number: a theatre whose stage is a blackboard, with the number everyone came to see left out. Its upgrades
make it a grand opera house."""


def draw(k):
    k.box("wood", 0, 0, 0, 9, 2.6, 6.8)
    k.box("lightwood", 0, -.2, 6.9, 9.2, 3.0, .25)

    k.box("board", 0, -.12, 2.5, 8.4, .2, 3.8)
    k.box("board", -2.45, -.16, 3.3, 2.2, .1, 2.2, text="6x", ink="chalk", letter=3)
    k.box("board", -.6, -.16, 3.05, 1.3, .1, 2.3, text="?", ink="chalk", letter=3)
    k.box("board", 1.87, -.16, 3.3, 3.4, .1, 2.2, text="=42", ink="chalk", letter=3)

    k.box("lightwood", 0, -.45, 2.1, 9.0, .55, .4)
    k.box("chalk", -2.8, -.4, 2.5, .9, .3, .25)
    k.box("eraser", 2.8, -.42, 2.5, 1.0, .35, .42)

    k.door(0, 0, w=1.3, h=1.5)
    k.windows((-2.75, 2.75), 0, .5, .8, .8)
