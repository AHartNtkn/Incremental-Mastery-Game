#!/usr/bin/env python3
"""Exact arithmetic checks for the conditional theorems in note 118.

Run with Python 3. This program uses only the standard library.
The finite checks exercise the algebra and counterexamples; the Markdown
document supplies the general proofs. No unavailable game planner is simulated.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil, isclose
import json


def geometric_sum(q, n):
    return sum((q ** i for i in range(n)), F(0))


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def check_weighted_bound():
    checked = 0
    alphas = (F(1, 2), F(2, 3), F(1))
    betas = (F(0), F(1, 3))
    reward_ratios = (F(1), F(3, 2), F(4))
    bases = (F(1), F(3, 2), F(2), F(5))
    for lessons in product((F(1), F(2), F(5)), repeat=3):
        lower_lesson = min(lessons)
        for alpha, beta, gamma, q in product(
            alphas, betas, reward_ratios, bases
        ):
            bound = gamma * (1 / alpha + beta / lower_lesson)
            intervals = []
            for lesson in lessons:
                lower = lesson
                upper = gamma * (lesson / alpha + beta)
                intervals.append((lower, (lower + upper) / 2, upper))
            for integrals in product(*intervals):
                receipts = F(0)
                floor = F(0)
                for i, (lesson, integral) in enumerate(zip(lessons, integrals)):
                    receipts += q ** i * integral
                    floor += q ** i * lesson
                    require(1 <= receipts / floor <= bound,
                            "weighted receipt bound")
                    checked += 1
    return checked


def check_calibrated_prices():
    checked = 0
    alphas = (F(1, 2), F(2, 3), F(1))
    betas = (F(0), F(1, 3))
    reward_ratios = (F(1), F(3, 2), F(4))
    p1 = F(7, 3)
    m = F(2, 5)
    for lessons in product((F(1), F(2), F(5)), repeat=3):
        lower_lesson, upper_lesson = min(lessons), max(lessons)
        for alpha, beta, gamma in product(alphas, betas, reward_ratios):
            upper_reward = gamma * m
            upper_time = upper_lesson / alpha + beta
            rho = upper_reward * upper_time / (m * lower_lesson)
            scale = p1 / (m * lower_lesson)
            for q in (rho, rho + 1):
                intervals = tuple(
                    (m * lesson, upper_reward * (lesson / alpha + beta))
                    for lesson in lessons
                )
                for integrals in product(*intervals):
                    balance = F(0)
                    receipts = F(0)
                    spent = F(0)
                    for i, integral in enumerate(integrals):
                        earned = scale * q ** i * integral
                        earned_by_eligibility = scale * q ** i * m * lessons[i]
                        price = p1 * q ** i
                        next_price = p1 * q ** (i + 1)
                        require(price <= earned <= rho * price,
                                "per-epoch receipt envelope")
                        require(price <= earned_by_eligibility <= earned,
                                "funding credits occur by eligibility")
                        balance += earned_by_eligibility
                        require(balance >= price, "R1 at eligibility")
                        balance += earned - earned_by_eligibility
                        balance -= price
                        receipts += earned
                        spent += price
                        require(balance == receipts - spent,
                                "balance identity")
                        require(0 <= balance <= next_price - p1,
                                "uniform strict price margin")
                        require(balance < next_price, "single-slot R2")
                        checked += 1
    return checked


def check_finite_horizon_condition():
    checked = 0
    for n_topics, rho, q in product(
        range(2, 10),
        (F(1), F(4, 3), F(3, 2), F(2), F(3), F(5)),
        (F(1), F(5, 4), F(3, 2), F(2), F(3), F(5)),
    ):
        every_prefix = all(
            (rho - 1) * geometric_sum(q, n) < q ** n
            for n in range(1, n_topics)
        )
        last_prefix = (
            (rho - 1) * geometric_sum(q, n_topics - 1)
            < q ** (n_topics - 1)
        )
        ratio_form = rho < q + 1 / geometric_sum(q, n_topics - 1)
        require(every_prefix == last_prefix == ratio_form,
                "finite-horizon equivalence")
        checked += 1
    require(not ((F(3, 2) - 1) * geometric_sum(F(1), 2) < 1),
            "strict equality is excluded")
    return checked


def check_counterexamples():
    rows = []
    q = F(2)
    floor = spent = F(0)
    for i, lesson in enumerate((F(1), F(2))):
        floor += lesson * q ** i
        receipts = 2 * floor
        spent += q ** i
        balance = receipts - spent
        next_price = q ** (i + 1)
        require(receipts / floor == q, "fixed receipt ratio")
        rows.append({
            "purchase": i + 1,
            "floor": str(floor),
            "receipts": str(receipts),
            "spending": str(spent),
            "balance": str(balance),
            "next_price": str(next_price),
        })
    require(F(rows[0]["balance"]) < F(rows[0]["next_price"]),
            "first counterexample purchase satisfies R2")
    require(F(rows[1]["balance"]) == 7 >= F(rows[1]["next_price"]),
            "second counterexample purchase violates R2")

    mean_jump = F(6, 5) * (F(4) + 1) / (2 * 4)
    require(mean_jump == F(3, 4), "mean dilution")

    alternate_prices = (F(1), F(11, 10), F(11, 5))
    for n in (1, 2):
        total = sum(alternate_prices[:n], F(0))
        require(total < alternate_prices[n], "nongeometric strict bound")
        require(alternate_prices[n] < 2 ** n,
                "nongeometric price below proposed pointwise minimum")

    success_balance = F(5, 2) - 1
    failure_balance = F(1) - 1
    require(0 <= success_balance < 2 and 0 <= failure_balance < 2,
            "both plays satisfy the purchase event conditions")
    require(2 - success_balance == F(1, 2), "successful second wait")
    require(2 - failure_balance == 2, "failed second wait")

    eligibility_receipts, purchase_receipts, price = F(0), F(1), F(1)
    require(eligibility_receipts < price <= purchase_receipts,
            "eventual purchase affordability does not prove R1 at eligibility")

    funding_lesson, max_review, unrelated_lesson = F(1), F(1), F(10)
    require(funding_lesson + unrelated_lesson > 2 * funding_lesson + max_review,
            "review-only quota must exclude or bound unrelated paid lessons")

    ratios = []
    for k in (1, 2, 10, 100, 1000):
        budget = F(15) + F(1, k)
        review_count = ceil(1 / (budget - 15))
        require(review_count == k, "budget-dependent finite review count")
        ratios.append((1 + q * (1 + review_count)) / (1 + q))
    require(all(x < y for x, y in zip(ratios, ratios[1:])),
            "unbounded-family sample is strictly increasing")

    for q in (F(1), F(3, 2), F(2), F(8), F(20)):
        require(1 + 2 * q > q, "zero lesson coefficient obstruction")
        require((1 + q * (q + 2)) / (1 + q) == q + 1,
                "finite at each parameter without supersolution")
    return rows


def check_fixed_points():
    def k_value(q):
        return (100 + q + 20 * q ** 2) / (100 + q + q ** 2)

    bases = (F(1), F(2), F(8), F(20))
    values = tuple(k_value(q) for q in bases)
    require(values == (F(121, 102), F(91, 53), F(347, 43), F(203, 13)),
            "multiple-root exact values")
    require(tuple(value > q for value, q in zip(values, bases))
            == (True, False, True, False), "three root intervals")

    for q in (F(1), F(3, 2), F(199, 100), F(2), F(3), F(20)):
        discontinuous = F(2) if q < 2 else F(1)
        require(discontinuous != q, "sample discontinuous no-root values")
        if q < 2:
            require(discontinuous > q, "left of jump")
        else:
            require(discontinuous < q, "at or right of jump")
    return {str(q): str(value) for q, value in zip(bases, values)}


def check_fsrs_interval_algebra():
    checked = 0
    for retention, stability in product((0.5, 0.8, 0.9, 0.99), (1.0, 5.0, 3650.0)):
        interval = (81.0 / 19.0) * (retention ** -2 - 1.0) * stability
        recovered = (1.0 + 19.0 * interval / (81.0 * stability)) ** -0.5
        require(isclose(recovered, retention, rel_tol=1e-12, abs_tol=1e-12),
                "FSRS-4.5 interval inversion")
        if retention == 0.9:
            require(isclose(interval, stability, rel_tol=1e-12),
                    "90 percent interval equals stability")
        checked += 1
    high_target_interval = (81.0 / 19.0) * (0.99 ** -2 - 1.0) * 20.0
    require(high_target_interval < 10.0,
            "higher stability need not mean higher interval at changed target")
    return checked


def main():
    result = {
        "weighted_prefix_checks": check_weighted_bound(),
        "calibrated_purchase_checks": check_calibrated_prices(),
        "finite_horizon_checks": check_finite_horizon_condition(),
        "ratio_counterexample": check_counterexamples(),
        "multiple_fixed_point_signs": check_fixed_points(),
        "fsrs_interval_checks": check_fsrs_interval_algebra(),
        "status": "all checks passed",
        "scope": "algebraic bounds and counterexamples; actual game planner unverified",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
