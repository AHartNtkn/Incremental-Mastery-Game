"""Pink ears and rosy cheeks."""


def draw(k):
    for s in (-1, 1):
        k.ball("pink", s * 1.82, .08, 7.75, .42, no_shadow=True)
        k.ball("pink", s * 1.45, -1.4, 5.85, .42, .75, no_shadow=True)
