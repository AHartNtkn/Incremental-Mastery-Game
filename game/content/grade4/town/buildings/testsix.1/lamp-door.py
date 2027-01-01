# A teal front door with a glowing lamp each side.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.door(0, -.08, mat="teal", step=False)
    for x in (-.82, .82):
        k.ball("lamp", x, -.34, 1.55, .26)
