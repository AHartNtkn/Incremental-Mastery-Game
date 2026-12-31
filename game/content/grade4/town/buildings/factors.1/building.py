"""Every factor pair: a gem museum that steps up like a treasure mountain. Its three cases hold twelve each, in one row
of twelve, two rows of six and three rows of four: grey stones at first, diamonds later."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    k.box("white", 0, 0, 0, 7.8, 3.0, P(m["GROUND"]), colour="#ffeea2")
    k.box("cream", 0, -.1, P(m["GROUND"]), 7.8, 3.1, P(m["CORNICE"]))
    k.door(0, 0, 0)
    for x in m["WINDOWS"]:
        k.window(x, 0, .55, .7, 1.0)
    for case, (cols, rows, w, d, z, rw) in enumerate(m["CASES"]):
        k.box("navy", 0, 0, P(z), w, d, P(rows * 8 + 1))
        m["stones"](k, case)
        m["roof"](k, case, "#b4abc2")
