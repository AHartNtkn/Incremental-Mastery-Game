"""Giant sharpened pencils standing guard behind the two great dolls, red for one family and blue for the other."""


def draw(k):
    for s, mat in ((-1, "red"), (1, "blue")):
        k.pencil(s * 1.75, 3.1, 0, 6.6, mat, r=.33)
        k.pencil(s * 3.64, 3.1, 0, 5.8, mat, r=.33)
