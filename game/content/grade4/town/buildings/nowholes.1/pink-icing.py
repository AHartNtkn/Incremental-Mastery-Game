"""Pink icing over the cake, dripping down the front, and one cherry on each cut piece."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
CW, RD, TOP, FRONT, ICE = (B[n] for n in ("CW", "RD", "TOP", "FRONT", "ICE"))


def ice(k, x, y, z):
    """One piece's icing and cherry, z its sponge's top."""
    front = .1 if y == FRONT else 0
    k.box("pink", x, y - front, z, CW, RD + front, .32, colour=ICE)
    if front:
        for dx, h in ((-.4, .24), (.1, .14), (.5, .2)):
            k.box("pink", x + dx, y - front, z - h, .28, .1, h, colour=ICE)
    k.ball("white", x, y + RD / 2, z + .4, .32, .7)
    k.ball("red", x, y + RD / 2 - .1, z + .7, .27)


def draw(k):
    for x, y in B["HAVE"]:
        ice(k, x, y, TOP + B["TALL"])
    B["cuts"](k, "pink", B["HAVE"], TOP + B["TALL"] + .32, front=.1, colour="#d9687e", low=TOP + B["TALL"])
