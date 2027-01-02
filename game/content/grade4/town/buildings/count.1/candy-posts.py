"""Two candy-striped posts holding up the ends of the duck stream."""


def draw(k):
    for s in (-1, 1):
        for i in range(6):
            k.cyl("white" if i % 2 else "red", s * 3.22, -.75, i * .46, .22, .46)
