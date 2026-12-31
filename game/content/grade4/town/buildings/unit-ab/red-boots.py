"""All three boots polished cherry red."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x0 in b["BOOTS"]:
        b["upper"](k, x0, "red", .01)
        b["trim"](k, x0)
