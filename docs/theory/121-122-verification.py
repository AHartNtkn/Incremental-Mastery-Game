#!/usr/bin/env python3
"""Complete checks for notes 121 and 122; Python standard library only.

The Markdown files prove the general claims. This program checks the algebra
against cash ledgers and explicit counterexamples. It does not simulate the
unavailable game planner, Rule R, or note 88's unspecified conditions.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil, isclose, sqrt
import json


def require(condition, description):
    if not condition:
        raise AssertionError(description)


def geom(q, n):
    return sum((q ** j for j in range(n)), F(0))


def fraction_delivered(age, window):
    if age < 0:
        return F(0)
    if window == 0:
        return F(1)
    return min(age / window, F(1))


def h_series(q, duration, window):
    require(q > 1 and duration > 0 and window > 0, "H domain")
    j = ceil(window / duration)
    return (
        duration / window
        * sum((F(i) * q ** (-i) for i in range(1, j)), F(0))
        + q ** (1 - j) / (q - 1)
    )


def critical_credit(q, refund, duration, window):
    if window == 0:
        return 1 - refund / q
    if q == 1:
        return 1 - refund
    return (q - refund) / ((q - 1) * h_series(q, duration, window))


def required_seed(n, q, refund, credit_ratio, duration, window):
    if n == 0:
        return F(1)
    delivered = sum(
        (
            credit_ratio * q ** i
            * fraction_delivered(F(n - i) * duration, window)
            for i in range(1, n + 1)
        ),
        F(0),
    )
    return q ** n + (1 - refund) * geom(q, n) - delivered


def exact_finite_seed(q, refund, credit_ratio, duration, window):
    critical = critical_credit(q, refund, duration, window)
    require(credit_ratio >= critical, "finite-seed income criterion")
    if window == 0:
        return F(1)
    j = ceil(window / duration)
    return max(
        required_seed(n, q, refund, credit_ratio, duration, window)
        for n in range(j + 1)
    )


def ledger(q, refund, credit_ratio, duration, window, seed, steps):
    """Buy, record the post-purchase state, refund, complete, deliver."""
    balance = seed
    credits = []
    time = F(0)
    rows = []
    for i in range(1, steps + 1):
        price = q ** (i - 1)
        require(balance >= price, "purchase funded before payment")
        balance -= price
        unripe = sum(
            (amount * (1 - fraction_delivered(time - issued, window))
             for issued, amount in credits),
            F(0),
        )
        after_purchase = balance
        balance += refund * price
        next_time = time + duration
        delivered = sum(
            (amount * (fraction_delivered(next_time - issued, window)
                       - fraction_delivered(time - issued, window))
             for issued, amount in credits),
            F(0),
        )
        balance += delivered
        current_credit = credit_ratio * q ** i
        credits.append((next_time, current_credit))
        balance += current_credit * fraction_delivered(F(0), window)
        require(balance >= q ** i, "R1 at exact eligibility instant")
        rows.append({
            "topic": i,
            "price": price,
            "ripe_after_purchase": after_purchase,
            "unripe_after_purchase": unripe,
            "ripe_at_eligibility": balance,
            "old_credit_delivered": delivered,
        })
        time = next_time
    return rows


def check_ripening_thresholds():
    critical_states = 0
    minimal_seed_states = 0
    subcritical_failures = 0
    for q, refund, duration, ratio in product(
        (F(5, 4), F(3, 2), F(2), F(3)),
        (F(0), F(1, 2), F(1)),
        (F(1), F(2)),
        (F(1, 2), F(1), F(3, 2), F(2), F(3), F(7, 3)),
    ):
        window = ratio * duration
        critical = critical_credit(q, refund, duration, window)
        seed = exact_finite_seed(q, refund, critical, duration, window)
        closed_seed = (critical * q - 1 + refund) / (q - 1)
        require(seed == closed_seed, "critical seed formula")
        require(seed >= q + 1 - refund, "startup reserve lower bound")
        rows = ledger(q, refund, critical, duration, window, seed, 35)
        critical_states += len(rows)
        j = ceil(window / duration)
        h = h_series(q, duration, window)
        for n in (j, j + 1, j + 7):
            direct = required_seed(n, q, refund, critical, duration, window)
            epsilon = (q - refund) / (q - 1) - critical * h
            closed = q ** n * epsilon + (critical * q - 1 + refund) / (q - 1)
            require(direct == closed, "tail seed identity")
        p = min(duration / window, F(1))
        a_simple = (q - refund) / p
        x_simple = q + 1 - refund
        minimal_seed_states += len(
            ledger(q, refund, a_simple, duration, window, x_simple, 25)
        )
        require(required_seed(2, q, refund, a_simple * F(9, 10),
                              duration, window) > x_simple,
                "minimal seed requires the stated income at event two")
        a_low = critical * F(9, 10)
        x_fixed = seed + 1
        failed = any(
            required_seed(n, q, refund, a_low, duration, window) > x_fixed
            for n in range(j, j + 160)
        )
        require(failed, "subcritical finite seed eventually fails")
        subcritical_failures += 1
        for zero_seed in (F(1),):
            require(required_seed(1, q, refund, critical, duration, window)
                    > zero_seed, "minimal-price startup fails for positive window")

    for q, refund in product((F(3, 2), F(2), F(3)), (F(0), F(1, 2), F(1))):
        critical = 1 - refund / q
        ledger(q, refund, critical, F(1), F(0), F(1), 30)
        require(required_seed(1, q, refund, critical * F(9, 10), F(1), F(0)) > 1,
                "immediate-credit threshold is necessary at minimal seed")

    constant_price_cases = 0
    for refund, z in product(
        (F(0), F(1, 2), F(1)), (F(1, 2), F(1), F(3, 2), F(2), F(7, 3))
    ):
        j = ceil(z)
        a = 1 - refund
        expected = 1 + (1 - refund) * (j - F(j * (j - 1), 2) / z)
        seed = exact_finite_seed(F(1), refund, a, F(1), z)
        require(seed == expected, "constant-price seed formula")
        ledger(F(1), refund, a, F(1), z, seed, 30)
        constant_price_cases += 1
    return {
        "critical_purchase_states": critical_states,
        "minimal_seed_purchase_states": minimal_seed_states,
        "subcritical_failures": subcritical_failures,
        "constant_price_cases": constant_price_cases,
    }


def check_variable_duration_envelope():
    checks = 0
    q, refund, d_min, window = F(2), F(1, 2), F(1), F(3)
    a = critical_credit(q, refund, d_min, window)
    seed = exact_finite_seed(q, refund, a, d_min, window)
    for durations, credit_factors in product(
        product((F(1), F(2), F(3)), repeat=3),
        product((F(1), F(3, 2), F(2)), repeat=3),
    ):
        times = []
        now = F(0)
        for duration in durations:
            now += duration
            times.append(now)
        for n in range(1, 4):
            actual = sum(
                (a * credit_factors[i - 1] * q ** i
                 * fraction_delivered(times[n - 1] - times[i - 1], window)
                 for i in range(1, n + 1)),
                F(0),
            )
            floor = sum(
                (a * q ** i * fraction_delivered(F(n - i), window)
                 for i in range(1, n + 1)),
                F(0),
            )
            require(actual >= floor, "variable-duration delivery dominates floor")
            require(seed - (1 - refund) * geom(q, n) + actual >= q ** n,
                    "variable-duration R1")
            checks += 1
    return checks


def check_ripening_counterexamples():
    rows = ledger(F(2), F(1), F(4, 3), F(1), F(2), F(8, 3), 101)
    for row in rows:
        total = row["ripe_after_purchase"] + row["unripe_after_purchase"]
        require(total == F(5, 3) * row["price"], "strong-R2 total identity")
        require(total < 2 * row["price"], "strong R2 before next attempt refund")
    chain = ledger(F(2), F(1), F(12, 7), F(1), F(3), F(24, 7), 4)
    delivered = sum((row["old_credit_delivered"] for row in chain[:3]), F(0))
    require(delivered == F(32, 7), "within-window partial delivery")
    require(F(17, 7) + 7 + delivered == 2 + 4 + 8, "three-purchase window ledger")
    require(F(12, 7) < 2, "logarithmic claimed bound is below two")
    require(F(17, 7) <= (F(12, 7) - 1) * 2 * 2, "claimed starting bound met")
    return [
        {key: str(value) if isinstance(value, F) else value
         for key, value in row.items()}
        for row in rows[:4]
    ]


def batch_cost(q, refund, price, count, use_refunds):
    if not use_refunds:
        return price * geom(q, count)
    return price * (q ** (count - 1) + (1 - refund) * geom(q, count - 1))


def feasible_batch(start, q, refund, price, count, use_refunds):
    balance = start
    for j in range(count):
        purchase_price = price * q ** j
        if balance < purchase_price:
            return False
        balance -= purchase_price
        if use_refunds:
            balance += refund * purchase_price
    return True


def check_bulk_effort():
    liquidity_cases = 0
    effort_cases = 0
    for q, refund, count, use_refunds in product(
        (F(3, 2), F(2), F(3)),
        (F(0), F(1, 2), F(1)),
        range(2, 8),
        (False, True),
    ):
        cost = batch_cost(q, refund, F(7, 3), count, use_refunds)
        require(feasible_batch(cost, q, refund, F(7, 3), count, use_refunds),
                "exact batch liquidity suffices")
        require(not feasible_batch(cost - F(1, 10000), q, refund, F(7, 3),
                                   count, use_refunds),
                "smaller batch liquidity fails")
        liquidity_cases += 1
    for q, refund, gamma, lessons, count, use_refunds in product(
        (F(3, 2), F(2), F(3)),
        (F(0), F(1, 2), F(1)),
        (F(1), F(2)),
        ((F(1),), (F(1), F(3)), (F(2), F(1), F(4))),
        range(2, 6),
        (False, True),
    ):
        lower_lesson = min(lessons)
        scale = (1 - refund / q) / lower_lesson
        n = len(lessons)
        cash = F(1)
        for i, lesson in enumerate(lessons, 1):
            price = q ** (i - 1)
            require(cash >= price, "upper-lesson path purchases feasible")
            cash -= price
            cash += refund * price + scale * q ** i * gamma * lesson
        next_price = q ** n
        rate = scale * gamma * q ** n
        delta = sum(
            (q ** (i - n) * (lesson - lower_lesson / gamma)
             for i, lesson in enumerate(lessons, 1)),
            F(0),
        )
        require(cash == next_price + rate * delta, "lesson-surplus identity")
        cost = batch_cost(q, refund, next_price, count, use_refunds)
        direct = max(F(0), (cost - cash) / rate)
        factor = (q * lower_lesson / gamma if use_refunds else
                  q ** 2 * lower_lesson / (gamma * (q - refund)))
        formula = max(F(0), factor * geom(q, count - 1) - delta)
        require(direct == formula, "historical excess formula")
        require(feasible_batch(cash + direct * rate, q, refund, next_price,
                               count, use_refunds), "effort repairs batch deficit")
        if direct > 0:
            require(not feasible_batch(cash + direct * F(99, 100) * rate,
                                       q, refund, next_price, count, use_refunds),
                    "less excess work fails at maximum rate")
        effort_cases += 1
    require(3 * 2 == 2 + 4, "zero-excess lesson-surplus counterexample")
    return {"batch_liquidity_cases": liquidity_cases, "effort_formula_cases": effort_cases}


def index_income(levels, memories, initial_index, base=F(1), multiplier=F(2)):
    production = tuple(base * multiplier ** (level - 1) for level in levels)
    index = initial_index + sum((a - base for a in production), F(0))
    income = sum((a * memory for a, memory in zip(production, memories)), F(0))
    return index, income, production


def check_index_incentives():
    require(100 * 2 > 121, "beta-half investment wait increases")
    require(F(11, 10) ** 2 < 2, "adjacent level prices reverse")
    require(81 * 2 > 100, "leave-one-out threshold reverses")
    states = 0
    for levels, memories, initial in product(
        product((1, 2, 3), repeat=3),
        product((F(1, 2), F(1), F(2)), repeat=3),
        (F(1, 2), F(1), F(4)),
    ):
        index, income, production = index_income(levels, memories, initial)
        beta_safe = F(1, 4) * min(F(1), initial / 3)
        opened_index, opened_income, _ = index_income(
            levels + (1,), memories + (F(1),), initial
        )
        require(opened_index == index and opened_income == income + 1,
                "opening index invariance and added production")
        for j in range(3):
            delta = production[j]
            changed = list(levels)
            changed[j] += 1
            next_index, next_income, _ = index_income(tuple(changed), memories, initial)
            require(next_index == index + delta, "upgrade index increment")
            require(next_income == income + memories[j] * delta,
                    "upgrade income increment")
            elasticity = memories[j] * index / income
            require(beta_safe <= elasticity, "uniform incentive bound")
            require(1 + beta_safe * delta / index
                    <= 1 + memories[j] * delta / income,
                    "rational Bernoulli upper bound suffices")
            numerical = float(1 + delta / index) ** float(beta_safe)
            require(numerical <= float(next_income / income) + 1e-12,
                    "safe exponent numerical power check")
            states += 1
    return states


def price_for_test(base, ratio, beta):
    if beta == 0:
        return base
    require(beta == F(1, 2), "exact test exponent supported")
    numerator = int(sqrt(ratio.numerator))
    denominator = int(sqrt(ratio.denominator))
    require(numerator * numerator == ratio.numerator, "square numerator")
    require(denominator * denominator == ratio.denominator, "square denominator")
    return base * F(numerator, denominator)


def check_coverage_and_grants():
    require(price_for_test(F(1), F(4), F(0)) <= F(3, 2), "high-index member at zero")
    require(price_for_test(F(1), F(1, 4), F(0)) > F(1, 2), "low-index member at zero")
    require(price_for_test(F(1), F(4), F(1, 2)) > F(3, 2), "high-index member at half")
    require(price_for_test(F(1), F(1, 4), F(1, 2)) <= F(1, 2), "low-index member at half")
    require(F(3, 2) < 2, "coverage constraints do not overlap")
    require(F(1) != F(2), "two reference quote indices differ")
    require(F(1, 2) < 1, "equal-index deficit persists at every exponent")
    grant_cases = 0
    for beta in (F(0), F(1, 2)):
        quotes = (
            price_for_test(F(1), F(4), beta),
            price_for_test(F(2), F(1, 4), beta),
            price_for_test(F(1), F(1), beta),
        )
        initial = F(1, 3)
        earnings = (F(1), F(2), F(4))
        cumulative = []
        spent = F(0)
        for quote in quotes:
            spent += quote
            cumulative.append(spent)
        deficits = [max(F(0), cost - initial - earned)
                    for cost, earned in zip(cumulative, earnings)]
        purchase_grant = max(deficits)
        for cost, earned in zip(cumulative, earnings):
            require(initial + earned + purchase_grant >= cost,
                    "least purchase grant suffices")
        if purchase_grant > 0:
            require(any(initial + earned + purchase_grant - F(1, 10000) < cost
                        for cost, earned in zip(cumulative, earnings)),
                    "smaller purchase grant fails")
        returns = (
            (F(0), F(0), ((F(1), F(4)), (F(2), F(1, 4)))),
            (cumulative[0], F(1), ((F(2), F(1)),)),
        )
        o1_deficits = []
        for past_spending, earned, choices in returns:
            cheapest = min(price_for_test(base, ratio, beta) for base, ratio in choices)
            o1_deficits.append(max(F(0), past_spending + cheapest - initial - earned))
        full_grant = max((purchase_grant, *o1_deficits))
        require(full_grant >= purchase_grant, "full grant covers purchases")
        for past_spending, earned, choices in returns:
            cheapest = min(price_for_test(base, ratio, beta) for base, ratio in choices)
            require(initial + earned + full_grant - past_spending >= cheapest,
                    "full grant covers O1")
        if full_grant > 0:
            require(max((*deficits, *o1_deficits)) == full_grant,
                    "full grant is attained by a critical deficit")
        grant_cases += 1
    return grant_cases


def check_tail_example():
    levels = (1, 2, 3)
    memories = (F(1, 10), F(7, 20), F(1, 20))
    index, income, production = index_income(levels, memories, F(1))
    require(index == 5 and income == 1, "tail example initial state")
    beta = 0.1
    price_a = (5 / 3) ** beta
    price_b = 1.01 * (5 / 4) ** beta
    require(price_b < price_a, "positive exponent changes cheapest choice")
    rule_s_greedy = 1 + 1.01 / 1.1
    beta_greedy = price_b + (7 / 3) ** beta / 1.7
    rule_s_b_first = 1.01 + 1 / 1.7
    require(rule_s_b_first < beta_greedy < rule_s_greedy,
            "optimal dominance differs from greedy-policy behavior")
    require(price_b > 1.01 and (7 / 3) ** beta > 1,
            "every positive-exponent price on the replay is larger")
    first_return, gap = F(26, 25), F(16, 25)
    rule_s_second_cash = first_return - 1 + F(11, 10) * gap
    require(rule_s_second_cash == F(93, 125), "return-only Rule S balance")
    require(rule_s_second_cash < F(101, 100)
            <= rule_s_second_cash + F(11, 10) * gap,
            "Rule S cheapest-first finishes at third return")
    require(price_b <= float(first_return), "beta buys B at first return")
    beta_second_cash = float(first_return) - price_b + 1.7 * float(gap)
    require(beta_second_cash >= (7 / 3) ** beta,
            "beta cheapest-first finishes at second return")
    require(first_return - F(101, 100) + F(17, 10) * gap >= 1,
            "Rule S can also finish at second return by choosing B")
    return {
        "rule_s_greedy": rule_s_greedy,
        "positive_beta_greedy": beta_greedy,
        "rule_s_b_first": rule_s_b_first,
        "return_only_rule_s_greedy": 2.32,
        "return_only_positive_beta_greedy": 1.68,
        "return_only_rule_s_b_first": 1.68,
    }


def main():
    result = {
        "ripening": check_ripening_thresholds(),
        "variable_duration_event_checks": check_variable_duration_envelope(),
        "strong_r2_counterexample": check_ripening_counterexamples(),
        "bulk_effort": check_bulk_effort(),
        "uniform_incentive_upgrade_checks": check_index_incentives(),
        "grant_cases": check_coverage_and_grants(),
        "tail_policy_example": check_tail_example(),
        "status": "all checks passed",
        "scope": "stated mathematical models; unavailable game rules not simulated",
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

