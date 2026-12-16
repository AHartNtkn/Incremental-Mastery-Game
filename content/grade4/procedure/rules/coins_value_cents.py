"""Grade 4: coins_value_cents's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. Coins are given as a record of how many of each kind; a value is a
number of cents.
"""

_CENTS = {"penny": 1, "nickel": 5, "dime": 10, "quarter": 25, "half dollar": 50, "dollar": 100}

RULES = {
    "coins_value_cents": {
        "result": {
            "words": "the cents all the coins are worth together: for each kind, how many times the cents one coin "
                     "of it is worth, added up",
            "run": lambda coins: sum(n * _CENTS[c] for c, n in coins.items()),
        },
        "coin_value": {
            "words": "the cents some coins of one kind are worth: how many there are times the cents one is worth "
                     "(a penny 1, a nickel 5, a dime 10, a quarter 25)",
            "run": lambda coin, count: count * _CENTS[coin],
        },
    },
}
