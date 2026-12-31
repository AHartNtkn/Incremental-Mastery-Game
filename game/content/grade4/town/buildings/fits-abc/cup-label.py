"""The pencil cup gets its label: red, yellow, blue, the same three."""


def draw(k):
    k.cyl("cream", 0, 1.4, 8.3, 1.02, .75)
    for x, mat in ((-.55, "red"), (0, "yellow"), (.55, "blue")):
        k.ball(mat, x, .38 + (.14 if x else 0), 8.68, .24)
