"""Light bulbs all round the three digits of the number."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    F = B["FIVE"]
    bulb = lambda x, z: k.box("white", x, -.24, z, .2, .08, .28, no_shadow=True, colour="#ffeea2")
    for x in (F - 1.45, F + 1.45):
        for dx in (-.52, -.18, .18, .52):
            for z in (.34, 2.2):
                bulb(x + dx, z)
    for z in (.72, 1.2, 1.68):
        bulb(F - 1.96, z)
        bulb(F + 1.96, z)
    for z in (.5, 1.2, 1.9):
        for x in (-.7, .7):
            k.box("orange", F + x, -.26, z, .24, .06, .34, no_shadow=True)
