"""The harvest: 243 threes over, column by column, is 729, on its own rack under the line."""


def draw(k):
    for x in (-1.07, .27, 1.62, 2.97):
        k.box("darkwood", x, -.22, .8, .16, .2, 1.85)
    k.box("darkwood", .95, -.32, 2.5, 4.2, .3, .18)
    for x, n in zip((-.4, .95, 2.3), "729"):
        k.box("wood", x, -.35, .8, 1.2, .35, 1.5)
        k.box("lamp", x, -.43, .84, 1.0, .1, 1.42, text=n, ink="black", letter=2)
        for i, dx in enumerate((-.32, 0, .32)):
            k.ball(("pink", "white")[i % 2], x + dx, -.3, 2.3, .14)
