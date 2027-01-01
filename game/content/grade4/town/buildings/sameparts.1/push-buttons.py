"""The blender's three big push buttons."""

def draw(k):
    for x, mat in ((-1.0, "red"), (0, "white"), (1.0, "yellow")):
        k.box("black", x, -.04, 2.78, .8, .12, .56)
        k.box(mat, x, -.16, 2.86, .62, .14, .44)
