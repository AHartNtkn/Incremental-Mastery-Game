"""Three chalk trails on the pavement, meeting at the door."""


def draw(k):
    def lay():
        for mat, x0, y0 in (("pinkchalk", -3.4, -1.6), ("chalk", -1.3, -1.7), ("bluechalk", 2.9, -1.6)):
            x1, y1 = (-.35 if x0 < -2 else .1 if x0 < 0 else .35), -.95
            for i in range(5):
                t = i / 5 + .06
                k.turned(mat, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, .14, .46, .38, .04, __import__("math").atan2(y1 - y0, x1 - x0))
    k.on_ground(lay)
