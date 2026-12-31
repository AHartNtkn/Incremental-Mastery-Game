# A stripy teal trim along the top of the lab's front.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    for side in (-1, 1):
        for i in range(5):
            k.box("white" if i % 2 else "teal", side * (1.14 + i * .38), -.035, 1.86, .38, .08, .34)
