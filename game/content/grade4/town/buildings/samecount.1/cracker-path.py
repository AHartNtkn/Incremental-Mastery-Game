"""Square crackers laid before the door, for the ants to march home over."""


def draw(k):
    def tiles():
        for i in range(5):
            x = -2.2 + i * 1.1
            k.box("bread", x, -1.92, 0, 1.0, .95, .16, colour="#f9cc69")
            for dx in (-.22, .22):
                for dy in (.25, .65):
                    k.box("crust", x + dx, -1.92 + dy, .15, .13, .13, .03)
    k.on_ground(tiles)
