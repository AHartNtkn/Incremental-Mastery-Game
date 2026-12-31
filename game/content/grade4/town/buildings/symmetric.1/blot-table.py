"""Fold-a-Print Table: paint one half, fold, open, and both halves match."""

LIFE = dict(does="fold prints", at=(2.35, -.05, 0), face="front")


# one half of the print; folding the sheet makes the other
PRINT = ("OOO..", "OOOO.", ".OOOO", "..PPP", ".PPP.")


def draw(k):
    x = 2.37
    for side in (-.55, .55):
        k.box("darkwood", x + side, -1.0, 0, .2, .5, .55)
    k.box("lightwood", x, -1.2, .55, 1.5, .95, .16)
    k.box("white", x, -1.16, .71, 1.34, .86, .05)
    for r, row in enumerate(PRINT):   # from the back of the sheet to the front
        for i, c in enumerate(row[:5] + row[:5][::-1]):
            if c != ".":
                k.box("orange" if c == "O" else "purple", x + (i - 4.5) * .12, -.46 - .142 * r, .76, .12, .142, .02, no_shadow=True)
    k.box("black", x, -1.1, .79, .11, .78, .02, no_shadow=True)
