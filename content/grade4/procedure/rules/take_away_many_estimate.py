"""Grade 4: take_away_many_estimate's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. The givens are whole numbers: the start x, the amounts ys taken from
it, and the place-value unit u they are rounded to. Rounding each number (round), adding and subtracting the
rounded numbers use other skills whole, so the skill has no own steps: only its result.
"""


def _round(n, u):
    """n rounded to the nearest multiple of u, half-way rounding up."""
    for v in (n, u):
        if isinstance(v, bool) or not isinstance(v, int):
            raise ValueError(v)
    if u <= 0:
        raise ValueError(u)
    q, r = divmod(n, u)
    return (q + (1 if 2 * r >= u else 0)) * u


RULES = {
    "take_away_many_estimate": {
        "result": {
            "words": "an estimate of what remains: the start and every amount taken away each rounded to the unit "
                     "(half-way rounds up), then the rounded amounts taken from the rounded start (how far short it "
                     "falls, where they come to more)",
            "run": lambda x, ys, u: abs(_round(x, u) - sum(_round(y, u) for y in ys)),
        },
    },
}
