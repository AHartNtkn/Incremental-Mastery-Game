"""Name a triangle by its sides: three tents of white paper on plain card halls. Every side of every tent is a fat strip
of paper tape, and sides of one length have one colour: all alike, two alike, none alike."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    tent, up = T["tent"], T["up"]
    for side in (-1, 1):
        wall(k, 3.55 * side, .5, 2.8, 2.3, 2.4)
    tent(k, "left", [(-4.95, 0), (-2.35, 0), (-3.65, 3.7)], 2.3, .5, 2.0, ("red", "lamp", "lamp"), .38)
    tent(k, "right", [(2.3, 0), (4.95, 0), (4.5, 3.2)], 2.3, .5, 2.0, ("navy", "red", "lamp"), .36)
    wall(k, 0, 0, 4.4, 3.1, 2.8, "middle")
    k.box("wood", 0, -.08, 0, 1.6, .12, 2.0, part="trim")
    k.box("door", 0, -.16, 0, 1.2, .12, 1.8)
    k.on_ground(lambda: k.box("tape", 0, -.85, 0, 1.7, .72, .08))
    for x, y, z, wide, tall in T["WINDOWS"]:
        k.box("wood", x, y - .06, z - .14, wide + .3, .1, tall + .28, part="trim")
        k.box("darkwood", x, y - .12, z, wide, .1, tall, part="shutter")   # closed
        k.box("wood", x, y - .15, z, .1, .06, tall, part="trim")
        if y:
            k.box("darkwood", x, y - .3, z - .5, 1.4, .3, .22)
    k.awning(0, 0, 2.78, 2.4, "card", "tape", .4)
    for s in k.solids[-8:]:
        if s["mat"] in ("card", "tape") and s["lo"][2] > 1.5:
            s["part"] = "awning-" + s["mat"]
    tent(k, "middle", [(-2.35, 0), (2.35, 0), (0, 4.7 * 3 ** .5 / 2)], 3.1, -.1, 2.2, ("navy", "navy", "navy"), .5, .42)
    for x, y, z, h in T["POLES"].values():
        k.box("black", x, y, z, .14, .14, h)


def wall(k, x, y, w, h, d, name="wings"):
    k.box("card", x, y, 0, w, d, h, part="wall-" + name)
    k.box("wood", x, y - .12, h - .28, w + .1, .2, .28, part="trim")
    k.box("darkwood", x, y - .1, 0, w + .08, .12, .22)
