"""All the marks up the great ruler, one at every tenth."""

Z0, T = 2.2, .8


def draw(k):
    for i in range(1, 11):
        w = 1.35 if i % 5 == 0 else .9
        k.box("darkwood", -1.55 + w / 2, -.53, Z0 + i * T - .07, w, .08, .15)
