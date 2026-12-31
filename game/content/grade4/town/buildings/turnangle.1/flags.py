"""Two red pennants at the back corners of the roof."""


def draw(k):
    for s in (-1, 1):
        x = s * 3.05
        k.box("darkwood", x, 2.8, 3.15, .2, .2, 4.75)
        k.ball("brass", x, 2.8, 7.9, .24)
        k.poly("red", [((0, -1, 0), -2.75), ((0, 1, 0), 2.9), ((-s, 0, 0), -3.15),
                       ((s * .55, 0, .83), .55 * 3.15 + .83 * 7.7), ((s * .55, 0, -.83), .55 * 3.15 - .83 * 5.9)],
               (min(s * 3.1, s * 5.0), 2.75, 5.9), (max(s * 3.1, s * 5.0), 2.9, 7.7))
