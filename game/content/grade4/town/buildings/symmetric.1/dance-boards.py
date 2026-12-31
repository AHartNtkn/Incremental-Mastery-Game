"""The dance floor's deck of boards, painted round its edge and folded down the middle."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def deck():
        half, near, far = W["DECK"]
        k.box("purple", 0, near, 0, 2 * half, far - near, .09)
        k.box("bread", 0, near + .16, 0, 2 * half - .32, far - near - .32, .1)
        for y in (near + .52, near + .92):
            k.box("lightwood", 0, y, .1, 2 * half - .32, .06, .005)
        for i in range(3):
            k.box("purple", 0, near + .2 + i * .4, .1, .3, .25, .02)
    k.on_ground(deck)
