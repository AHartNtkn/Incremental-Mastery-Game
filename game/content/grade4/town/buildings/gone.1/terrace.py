"""A slate terrace along the whole front, with hopscotch chalked on it."""


def draw(k):
    def slate():
        k.box("board", 0, -1.95, 0, 9.8, 1.25, .06)
        mark = dict(no_shadow=True)
        for i in range(14):                                   # its edge, chalked in dashes
            k.box("chalk", -4.55 + i * .7, -1.95, .02, .45, .15, .05, colour="#b4abc2", **mark)

        def square(x, y, d, colour):
            for bx, by, bw, bd in ((x, y, .7, .15), (x, y + d - .15, .7, .15), (x - .28, y, .14, d), (x + .28, y, .14, d)):
                k.box("chalk", bx, by, .03, bw, bd, .05, colour=colour, **mark)

        yellow, pink, blue = "#ffeea2", "#eeada4", "#b0d3db"
        square(1.65, -1.86, 1.0, yellow)
        square(2.35, -1.86, 1.0, pink)
        square(3.05, -1.95, .64, blue)
        square(3.05, -1.31, .62, blue)
        square(3.75, -1.86, 1.0, yellow)
        square(4.45, -1.86, 1.0, pink)
    k.on_ground(slate)
