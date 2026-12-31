"""A slate terrace along the whole front, with a great hopscotch chalked on it."""


def draw(k):
    def slate():
        k.box("board", 0, -1.97, 0, 9.8, 1.3, .06)

        def square(x, y, d, colour, w=1.2):
            mark = dict(colour=colour, no_shadow=True)
            for foot in (y, y + d - .17):
                k.box("chalk", x, foot, .03, w, .17, .05, **mark)
            for side in (-1, 1):
                k.box("chalk", x + side * (w - .2) / 2, y, .03, .2, d, .05, **mark)

        white, yellow, pink = "#ffffff", "#ffeea2", "#eeada4"
        for x, colour in ((-4.1, white), (-3.0, yellow), (-.8, white), (.3, pink), (2.5, white), (3.6, yellow)):
            square(x, -1.9, 1.15, colour)
        for x, colour in ((-1.9, pink), (1.4, yellow)):      # the pairs, for both feet
            square(x, -1.96, .68, colour)
            square(x, -1.33, .68, colour)
    k.on_ground(slate)
