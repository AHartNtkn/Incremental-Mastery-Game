"""The marshmallow bathing in Lunchbox Row's cup of cocoa, a towel on its head: up it comes with a sigh, sees that it is
watched, and sinks to its eyes."""
from sprites import main, np, patch, put

BASE, MID = patch("mark-lunch", 20, 52, 18, 26)
C = dict(w="#faf3e0", W="#d8cfe0", k="#2b2140", c="#ee9aa6", b="#7cb3e0", B="#5c86c4", s="#ffffff", o="#a56a48")
LINE, X = 18, 5
yy, xx = np.mgrid[:26, :18]


def frame(t):
    a = BASE.copy()
    if t < .1 or t >= 6.2:
        return a
    up = round(8 * min(1, (t - .1) / .8)) if t < 3.6 else 4 if t < 5.4 else round(4 * (1 - (t - 5.4) / .8))
    if up <= 0:
        return a
    eyes = "wkwwkW" if (2.4 < t < 3.6 or 3.6 <= t < 5.4 and not 4.5 < t < 4.65) else "wwwwwW"
    low = "wkwwkW"
    rows = [".bbbB.", "bbwbbB", "wwwwwW", eyes, low, "cwwwwc" if t > 2.4 else "wwkkwW", "wwkkwW" if t > 2.4 and t < 3.6 else "wwwwwW", "wwwwwW"]
    put(a, C, rows, X + 1, LINE - up, yy < LINE)
    put(a, C, ["oooooooo" if int(t * 3) % 2 else ".oooooo."], X, LINE)
    if 1.1 < t < 2.4:  # the sigh
        u = (t - 1.1) / 1.3
        put(a, C, [".ss", "sss", "ss."] if u < .6 else ["s.", ".s"], X + 7 + round(3 * u), LINE - 7 - round(7 * u))
    return a


if __name__ == "__main__":
    main("marshmallow", frame, BASE, MID, 63, "mark-lunch", (2, 8, 14, 18), "bubbles", [.3, .6, 1.2, 1.8, 2.8, 4, 4.6, 5.8])
