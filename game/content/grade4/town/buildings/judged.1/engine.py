ORANGE = "#ff9a1f"


def draw(k):
    """The engine hood behind the arm, with its grille and tall smoke pipe."""
    k.box("yellow", -.85, .9, 3.6, 1.5, .9, 1.4, colour=ORANGE)
    for z in (3.95, 4.35):
        k.box("black", -.85, .86, z, 1.15, .05, .18)
    k.cyl("metal", -1.2, 1.35, 5.0, .3, 1.5)
    k.cyl("black", -1.2, 1.35, 6.5, .42, .45)
