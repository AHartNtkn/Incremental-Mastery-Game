"""Fat cream laces, criss-crossed up every tongue and tied in a bow."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    y = b["Y"] - .08
    for x0 in b["BOOTS"]:
        x, z = x0 + .66, b["TOP"] + 1.3
        for i in range(3):                                   # zigzag, eyelet to eyelet
            s = 1 if i % 2 else -1
            k.leaning("white", x - .24, z + i * .36 + (.3 if s < 0 else 0), x + .24, z + i * .36 + (.3 if s > 0 else 0), y, .13, .03, no_shadow=True)
        for s in (-1, 1):                                    # the bow's two loops
            k.box("white", x + s * .2, y - .01, z + 1.08, .24, .03, .26, no_shadow=True)
        k.box("white", x, y - .02, z + 1.08, .2, .03, .16, no_shadow=True)
