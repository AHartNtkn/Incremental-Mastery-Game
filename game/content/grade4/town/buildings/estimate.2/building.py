"""Guess 9: the strength hall. However hard you swing, the puck goes to nine and no further."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    w = s["WINDOW"]
    for side in s["SIDES"]:
        k.box("lightwood", side * 2.35, .25, 0, 2.3, 2.3, 3.0)
        k.box("cream", side * 2.35, .2, 2.85, 2.45, 2.4, .25)
        k.box("purple", side * 2.35, .4, 3.1, 2.15, 2.0, .04)
        k.window(side * w["x"], .25, w["z"], w["w"], w["h"])
    # the foot of the tower, with the door in it
    k.box("lightwood", 0, -.1, 0, 3.0, 1.6, 2.4)
    k.box("cream", 0, -.2, 2.3, 3.2, 1.8, .3)
    k.door(0, -.1, mat="red")
    # the tower: nine steps, and the puck on the ninth
    k.box("purple", 0, .1, s["FOOT"], 1.4, .8, s["PUCK"] - s["FOOT"], colour=s["NIGHT"])
    for side in s["SIDES"]:
        k.box("darkwood", side * .8, 0, s["FOOT"], .3, .9, s["PUCK"] - s["FOOT"] + .1, no_shadow=True)
    s["cells"](k, "#d9cab2", .06)
    k.box("red", 0, -.4, s["PUCK"], 1.8, .5, 1.45, text="9", ink="white", letter=2, no_shadow=True)
    # a small round bell, on the tower's head
    k.box("darkwood", 0, .5, s["PUCK"], 1.0, .9, 1.52, no_shadow=True)
    s["bell"](k, s["PUCK"] + 1.5, .4, no_shadow=True)
    # the pad, on its lever to the tower
    k.box("metal", 1.45, -1.15, 0, .25, 1.1, .2)
    k.box("metal", 1.95, -1.25, 0, 1.2, .25, .2)
    k.cyl("red", 2.95, -1.2, 0, .72, .22)
