"""Certify the two infinite-horizon action gaps with outward integer rounding."""
from fractions import Fraction
from math import isqrt

SCALE = 1 << 26
HORIZON = 160
BETA = Fraction(23, 25)
INITIAL_K = 3  # s = 2**k
INITIAL_E = 1


def ceil_div(n, d):
    return -(-n // d)


def recall_intervals(k_min, k_max, max_age):
    # Bracket 2**(-1 / 2**k) by squaring or taking square roots from k=0.
    unit = {0: (SCALE // 2, SCALE // 2)}
    for k in range(-1, k_min - 1, -1):
        lo, hi = unit[k + 1]
        unit[k] = (lo * lo // SCALE, ceil_div(hi * hi, SCALE))
    for k in range(1, k_max + 1):
        lo, hi = unit[k - 1]
        unit[k] = (isqrt(lo * SCALE), isqrt(hi * SCALE - 1) + 1)
    recalls = {}
    for k, (base_lo, base_hi) in unit.items():
        ages = [(SCALE, SCALE)]
        for age in range(1, max_age + 1):
            lo, hi = ages[-1]
            ages.append((lo * base_lo // SCALE, ceil_div(hi * base_hi, SCALE)))
        recalls[k] = ages
    return recalls


def gap_interval(price, recalls):
    # Values and probabilities use the same fixed-point denominator.
    total = HORIZON
    beta_num, beta_den = BETA.numerator, BETA.denominator
    price_lo = price.numerator * SCALE // price.denominator
    price_hi = ceil_div(price.numerator * SCALE, price.denominator)
    max_age = INITIAL_E + total
    previous = {k: [(0, 0)] * (max_age + 1)
                for k in range(INITIAL_K - 2 * total, INITIAL_K + total + 1)}
    for remaining in range(1, total + 1):
        depth = total - remaining
        current = {}
        for k in range(INITIAL_K - 2 * depth, INITIAL_K + depth + 1):
            good_lo, good_hi = previous[k + 1][0]
            bad_lo, bad_hi = previous[k - 2][0]
            ages = []
            for e in range(INITIAL_E + depth + 1):
                q_lo, q_hi = recalls[k][e]
                passive_lo, passive_hi = previous[k][e + 1]
                passive_lo = beta_num * passive_lo // beta_den
                passive_hi = ceil_div(beta_num * passive_hi, beta_den)
                # Each summand is nonnegative, allowing independent endpoint bounds.
                expected_lo = q_lo * good_lo + (SCALE - q_hi) * bad_lo
                expected_hi = q_hi * good_hi + (SCALE - q_lo) * bad_hi
                active_lo = beta_num * expected_lo // (beta_den * SCALE) - price_hi
                active_hi = ceil_div(beta_num * expected_hi, beta_den * SCALE) - price_lo
                if depth == 0 and e == INITIAL_E:
                    gap_lo = active_lo - passive_hi
                    gap_hi = active_hi - passive_lo
                ages.append((q_lo + max(active_lo, passive_lo),
                             q_hi + max(active_hi, passive_hi)))
            current[k] = ages
        previous = current
    tail = BETA**total / (1 - BETA)
    return (Fraction(gap_lo, SCALE) - tail,
            Fraction(gap_hi, SCALE) + tail)


if __name__ == '__main__':
    recalls = recall_intervals(INITIAL_K - 2 * HORIZON, INITIAL_K + HORIZON,
                               INITIAL_E + HORIZON)
    for p, lower, upper in ((Fraction(2), -4_000, -3_500),
                            (Fraction(119, 50), 1_400, 1_900)):
        lo, hi = gap_interval(p, recalls)
        assert Fraction(lower, 10**6) <= lo <= hi <= Fraction(upper, 10**6)
        print(p, lower, upper, '(millionths, certified)')
