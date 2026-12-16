"""Grade 4: digit_values_compare's step rules (P step 3, "Each step's rule"; format and checker in
procedure/rules.py).

Written by job 3 from the divided solutions. All of the skill's steps use other skills, so it has only its result.
"""


def _result(n, d):
    s = str(n)
    places = [10 ** (len(s) - 1 - i) for i, ch in enumerate(s) if ch == str(d)]
    if len(places) < 2:
        raise ValueError("d appears in n only once")
    ratios = [places[i] // places[i + 1] for i in range(len(places) - 1)]
    return ratios[0] if len(ratios) == 1 else ratios


RULES = {
    "digit_values_compare": {
        "result": {
            "words": "how many times the value of each d is the value of the next d to its right (one number where d "
                     "appears twice; a list, from the left, where it appears more often)",
            "run": _result,
        },
    },
}
