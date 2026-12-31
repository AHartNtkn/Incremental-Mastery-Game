"""Blue rims for the two plates."""

TILT, PIVOT, END = .38, 5.15, 3.05


def draw(k):
    for s in (-1, 1):
        k.cyl("blue", s * END, 1.5, PIVOT + s * TILT * END + .43, 1.9, .42)
