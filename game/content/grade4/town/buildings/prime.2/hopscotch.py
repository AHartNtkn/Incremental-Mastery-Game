"""Prime Hopscotch: squares 4 to 7 drawn on the ground; hop on the orange primes."""
from scene import GLYPHS

LIFE = dict(does="hopscotch", at=(-2.9, -1.0, 0), face="right")


def draw(k):
    for i, n in enumerate("4567"):
        x = -4.33 + i * .72
        k.box("orange" if n in "57" else "navy", x, -1.2, 0, .68, 1.15, .06)
        for row, bits in enumerate(GLYPHS[n]):
            for col, b in enumerate(bits):
                if b == "1":
                    k.box("white", x + (col - 1) * .2, -.2 - (row + 1) * .18, .06, .2, .18, .02, no_shadow=True)
