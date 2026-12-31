"""Golden sunbeams: the sun in the window shines out all round, on the hanging pane too."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for a, lift in ((146, 0), (189, 0), (232, 0), (275, 0), (318, 0), (357, 0), (35, 0), (90, H["LIFT"])):
        H["face"](k, "orange", [H["at"](1.33, a - 12, lift), H["at"](1.98, a, lift), H["at"](1.33, a + 12, lift)], front=.12, lift=lift, no_shadow=True)
