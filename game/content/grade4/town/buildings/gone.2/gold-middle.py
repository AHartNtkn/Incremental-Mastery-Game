"""The middle of the wheel turns into a red and gold rosette round the 12."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    Y, CZ = W["Y"], W["CZ"]
    W["round_face"](k, "red", 0, Y - .25, CZ, 1.38)
    W["round_face"](k, "cheese", 0, Y - .3, CZ, 1.18, colour="#ffe860")
    W["hub_sign"](k, Y - .45)
