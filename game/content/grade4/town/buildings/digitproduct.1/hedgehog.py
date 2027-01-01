"""The hedgehog grown big and round, snoring on its pillow in a striped nightcap."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x, z = S["COLS"][0], 3.54
    k.box("pink", x, .25, 3.5, 2.2, 1.2, .3)
    S["spines"](k, x, .95, z, 1.0)
    S["face"](k, S["BIG"], x, -.2, z + .1)
    # the nightcap, flopping over to one side
    k.box("white", x - .02, -.35, z + 1.6, 1.1, .3, .22)
    bits = ((0, 2.0, .6), (-.24, 2.24, .5), (-.54, 2.36, .4), (-.82, 2.26, .3), (-1.0, 2.0, .2))
    for i, ((a, b, s), (c, d, _)) in enumerate(zip(bits, bits[1:])):
        k.leaning("white" if i % 2 else "bluechalk", x + a, z + b, x + c, z + d, -.35, s, .2)
    k.leaning("bluechalk", x, z + 1.78, x, z + 2.06, -.33, .8, .2)
    k.ball("lamp", x - 1.02, -.4, z + 1.88, .24)
    S["zed"](k, 3.3, 49, 4)
    S["zed"](k, 3.3, 54, 5)
