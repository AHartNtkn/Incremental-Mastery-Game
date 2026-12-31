"""A plank bridge with a post at each outer corner and a chain from each post up to the wall."""


def draw(k):
    k.box("lightwood", 0, -1.95, .06, 1.6, 1.4, .14)
    for s in (-1, 1):
        k.box("wood", s * .84, -1.95, .06, .18, 1.4, .24)
        k.box("darkwood", s * .84, -1.95, .06, .24, .24, .7)
        for i in range(9):                                     # its chain, link by link
            t = i / 8
            k.ball("black", s * (.84 - .36 * t), -1.83 + 1.62 * t, .74 + .88 * t, .085, no_shadow=True)
