"""A rolling board for a porch, its pin's handles at the ends."""


def draw(k):
    def board():
        k.box("lightwood", 0, -1.8, 0, 4.2, 1.0, .14)
        for x in (-2.3, 2.3):
            k.box("red", x, -1.6, 0, .5, .6, .3)
    k.on_ground(board)
