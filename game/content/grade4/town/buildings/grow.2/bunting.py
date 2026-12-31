"""A string of party flags round the carrot's shoulders."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    def dot(px, row, colour):
        P["dot"](k, px, row, colour, P["lean"](row) - .2)

    hang = lambda x: 63 + int((abs(x) / 32) ** 2 * 3)
    for px in range(-32, 32):
        dot(px, hang(px + .5) + 1, "#7c2938")
    for n in range(8):
        x = -31 + 8 * n
        colour = ("#3d6db5", "#faf3e0", "#368e90", "#ffeea2")[n % 4]
        for j, (a, b) in enumerate(((0, 6), (0, 6), (1, 5), (2, 4))):
            for i in range(a, b):
                dot(x + i, hang(x + 3) - j, colour)
