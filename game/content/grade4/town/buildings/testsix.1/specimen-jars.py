# Two corked jars of wriggly green specimens.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    for x in (-4.45, 4.45):
        k.cyl("teal", x, -1.26, 0, .52, 1.05)
        k.cyl("glass", x, -1.26, 1.05, .52, .4)
        k.cyl("card", x, -1.26, 1.45, .38, .3)
        for dx, z, r in ((-.2, .35, .24), (.18, .72, .22), (-.05, 1.08, .17)):
            k.ball("lettuce", x + dx, -1.72, z, r)
