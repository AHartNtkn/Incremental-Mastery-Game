"""Grade 4: relation_total's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. The amounts are a record {name: amount}, each amount a whole number or
[the name of another amount, how much more it is (negative where it is less)]. A step that only sets up a
calculation for a later step produces the list of values that calculation works on.
"""


def _total(amounts):
    vals = {}

    def value(name, seen=()):
        if name in seen:
            raise ValueError(f"{name} is defined from itself")
        if name not in vals:
            a = amounts[name]
            vals[name] = a if isinstance(a, int) else value(a[0], seen + (name,)) + a[1]
        return vals[name]

    return sum(value(n) for n in amounts)


def _cancel(base, up, down):
    if up != -down:
        raise ValueError("the amount added and the amount taken away are not the same")
    return [base, base]


RULES = {
    "relation_total": {
        "result": {
            "words": "the total of all the amounts: each amount defined from another is that amount plus (or minus) "
                     "its difference, found once the amount it is defined from is known; then all of them added",
            "run": _total,
        },
        "cancel": {
            "words": "two amounts made from the same amount, one by adding some amount to it and the other by taking "
                     "the same amount away: together they make that amount twice, the two values to add",
            "run": _cancel,
        },
    },
}
