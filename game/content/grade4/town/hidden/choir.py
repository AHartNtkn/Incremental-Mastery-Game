"""The choir in the Window Garden's wheelbarrow: its flowers wake one by one and sing, until the yellow one holds its note so
long that the others turn to look."""
from sprites import main, patch, put, rgb

BASE, MID = patch("mark-garden", -2, 38, 46, 38)
FLOWERS = [(15, 21), (18, 18), (22, 22), (26, 18), (28, 21)]  # pink, white, yellow, purple, red
INK, NOTES = "#2b2140", ["#c34a48", "#3d6db5", "#7b5bb0", "#3a9c97"]


def dot(a, x, y, c=INK):
    a[y, x] = rgb(c)


def frame(t):
    a = BASE.copy()
    if t < 0 or t > 6.4:
        return a
    solo = 3.4 <= t < 5.2
    for k, (x, y) in enumerate(FLOWERS):
        yellow = k == 2
        wake = [.4, .2, 0, .6, .8][k]
        if t < wake or t > 6.3 - wake / 2:
            continue
        shut = t < wake + .2 or t > 6 - wake / 2 or (yellow and solo)
        turn = 0 if yellow or not solo or t < 3.9 else 1 if x < 22 else -1
        for e in (-1, 1):
            dot(a, x + e + turn, y)
            if not shut:
                dot(a, x + e + turn, y - 1)
        if shut and not yellow:
            continue
        sings = 1.2 <= t < 3.4 and int(t * 3 + k * .5) % 2 == 0
        if yellow and solo:
            for i in range(2):
                for j in range(1, 3):
                    dot(a, x + i, y + j, "#6f0f32")
        elif sings:
            dot(a, x, y + 1, "#6f0f32")
            dot(a, x, y + 2, "#6f0f32")
    # their notes drift up
    for n, (s, x) in enumerate([(1.3, 12), (1.8, 30), (2.3, 17), (2.8, 26), (3.6, 21), (4.3, 23)]):
        u = (t - s) / 1.5
        if 0 <= u < 1:
            put(a, dict(n=NOTES[n % 4]), [".nn", ".n.", "nn.", "nn."] if n % 2 else [".n.", ".nn", "nn.", "nn."], x + (1 if int(u * 4) % 2 else 0), round(12 - 11 * u))
    return a


if __name__ == "__main__":
    main("choir", frame, BASE, MID, 65, "mark-garden", (8, 14, 28, 14), "choir", [.1, .5, 1.1, 1.6, 2.4, 3.1, 4.4, 6])
