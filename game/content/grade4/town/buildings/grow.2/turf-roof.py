"""A turf roof, full of flowers, on the burrow with the door."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["sprite"](k, P["turf"](P["mound"](P["MOUND"]), -10, 18), P["MOUND_Y"] - .03)
