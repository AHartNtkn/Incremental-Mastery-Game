"""Grade 4: count_affordable's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Money and prices are whole numbers in one unit; a quotient with its
remainder is [quotient, remainder].
"""


def _most(money, price):
    if price < 1 or money < 0:
        raise ValueError("price")
    return money // price


def _from_quotient(division, price):
    q, r = division
    if not 0 <= r < price:
        raise ValueError("the remainder isn't less than the price")
    return q


def _between(tries, money):
    """tries: [[count, its cost]]: the count whose cost fits the money while the next count's doesn't."""
    cost = {n: c for n, c in tries}
    fit = [n for n, c in tries if c <= money and n + 1 in cost and cost[n + 1] > money]
    if len(fit) != 1:
        raise ValueError("no count that fits with the next one too dear")
    return fit[0]


def _count_takeaways(rests, price):
    """rests: what is left after each time the price is taken away, in turn."""
    if any(a - b != price for a, b in zip(rests, rests[1:])) or not 0 <= rests[-1] < price:
        raise ValueError("not the price taken away until less than the price is left")
    return len(rests)


def _count_multiples(multiples, money):
    ms = sorted(multiples)
    k = ms[0]
    if ms != [k * i for i in range(1, len(ms) + 1)] or ms[-1] <= money:
        raise ValueError("not the price's multiples counted past the money")
    return sum(1 for m in ms if m <= money)


RULES = {
    "count_affordable": {
        "result": {
            "words": "the most items the money pays for: the whole number of times the price fits into the money",
            "run": _most,
        },
        "from_quotient": {
            "words": "from the money divided by the price, the quotient: what is left is less than the price, not "
                     "enough for one more item",
            "run": _from_quotient,
        },
        "between": {
            "words": "from the costs of two counts of items one apart, the smaller cost at most the money and the "
                     "larger more than it: the smaller count",
            "run": _between,
        },
        "count_takeaways": {
            "words": "from what is left each time the price is taken away from the money, until less than the price "
                     "is left: how many times it was taken away",
            "run": _count_takeaways,
        },
        "count_multiples": {
            "words": "from the price's multiples counted up past the money: how many of them are at most the money",
            "run": _count_multiples,
        },
    },
}
