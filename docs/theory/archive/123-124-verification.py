#!/usr/bin/env python3
"""Exact checks for the mathematical models in notes 123 and 124.

Run with Python 3; only its standard library is required. Fraction arithmetic
is used for every assertion. Decimal output is explanatory only.

These are finite algebra, cash-ledger, and reference-replay checks. They do
not validate the actual course, its memory scheduler, or its player traces.
Batch-effort equalities use divisible extra study at the specified rate.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import ceil
import json


def require(condition, description):
    if not condition:
        raise AssertionError(description)


def geometric(q, count):
    return sum((q ** j for j in range(count)), F(0))


def delivered_fraction(age, window=F(1)):
    if age < 0:
        return F(0)
    if window == 0:
        return F(1)
    return min(age / window, F(1))


def delivered_between(credits, start, end, window=F(1)):
    require(end >= start, "calendar time cannot run backward")
    return sum(
        (amount * (delivered_fraction(end - issued, window)
                   - delivered_fraction(start - issued, window))
         for issued, amount in credits),
        F(0),
    )


def minimum_scale(first_price, q, refund, lower_reward,
                  lower_lesson, lower_duration, window):
    require(q > 1 and 0 <= refund <= 1, "topic-price domain")
    require(lower_reward > 0 and lower_lesson > 0, "positive credit floor")
    require(lower_duration > 0 and window > 0, "positive-window calibration")
    fraction = min(lower_duration / window, F(1))
    return first_price * (q - refund) / (lower_reward * lower_lesson * fraction)


def check_price_rate_identity():
    cases = 0
    for q, refund, lesson, fraction, first_price, lower_reward, reward_factor in product(
        (F(5, 4), F(3, 2), F(2), F(3), F(8), F(101)),
        (F(0), F(1, 2), F(1)),
        (F(33, 10), F(103)),
        (F(1, 100), F(1, 4), F(1)),
        (F(1), F(7, 3)),
        (F(1, 3), F(1)),
        (F(1), F(2)),
    ):
        reward = lower_reward * reward_factor
        scale = minimum_scale(first_price, q, refund, lower_reward,
                              lesson, fraction, F(1))
        expected = lower_reward * lesson * fraction / (reward * (q - refund))
        for count in (0, 1, 7, 299):
            next_price = first_price * q ** count
            rate = scale * q ** count * reward
            require(next_price / rate == expected,
                    "minimum-calibration price/rate identity")
            cases += 1

    for refund, fraction in product((F(0), F(1, 2), F(1)),
                                   (F(1, 100), F(1, 2), F(1))):
        costs = [fraction / (q - refund) for q in (F(2), F(3), F(10), F(100))]
        require(all(a > b for a, b in zip(costs, costs[1:])),
                "cross-calibration effort decreases with q")
    return cases


def batch_liquidity(q, refund, first_price, count, use_refunds):
    require(count >= 1, "nonempty batch")
    if use_refunds:
        return first_price * (q ** (count - 1)
                              + (1 - refund) * geometric(q, count - 1))
    return first_price * geometric(q, count)


def execute_batch(balance, q, refund, first_price, count, use_refunds):
    """No study or other income occurs between these purchases."""
    for j in range(count):
        price = first_price * q ** j
        if balance < price:
            return False, balance
        balance -= price
        if use_refunds:
            balance += refund * price
    return True, balance


def check_batch_liquidity():
    cases = 0
    old_price_cases = 0
    for q, refund, count, use_refunds in product(
        (F(5, 4), F(3, 2), F(2), F(5, 2), F(3), F(8)),
        (F(0), F(1, 2), F(1)),
        range(2, 9),
        (False, True),
    ):
        price = F(7, 3)
        exact = batch_liquidity(q, refund, price, count, use_refunds)
        require(execute_batch(exact, q, refund, price, count, use_refunds)[0],
                "exact batch liquidity succeeds")
        require(not execute_batch(exact - F(1, 10000), q, refund, price,
                                  count, use_refunds)[0],
                "strictly smaller batch liquidity fails")
        # Independent prefix-debit construction of the required initial cash.
        net_spent = F(0)
        prefix_requirements = []
        for j in range(count):
            current_price = price * q ** j
            prefix_requirements.append(net_spent + current_price)
            net_spent += current_price
            if use_refunds:
                net_spent -= refund * current_price
        require(max(prefix_requirements) == exact, "prefix liquidity maximum")
        cases += 1

        old_price_pile = count * price
        affordable = execute_batch(old_price_pile, q, refund, price,
                                   count, use_refunds)[0]
        if not use_refunds:
            require(not affordable, "q>1 defeats an exact k-old-prices pile")
        elif q > 1 + refund:
            require(not affordable, "q>1+f defeats every tested refunded batch")
        if count == 2 and use_refunds:
            require(affordable == (q <= 1 + refund),
                    "two-topic refunded threshold is exact")
        old_price_cases += 1

    for refund in (F(1, 4), F(1, 2), F(1)):
        q = 1 + refund
        require(batch_liquidity(q, refund, F(1), 2, True) == 2,
                "refund-threshold equality still permits both purchases")
    return {"liquidity_cases": cases, "old_price_pile_cases": old_price_cases}


def check_root_branch_effort():
    """One passed root opens k children; its credit fully ripens first."""
    cases = 0
    zero_excess_two_child_cases = 0
    for q, refund, fraction, lesson, first_price, count, use_refunds in product(
        (F(5, 4), F(2), F(3), F(10)),
        (F(0), F(1, 2), F(1)),
        (F(1, 100), F(1, 4), F(1)),
        (F(1), F(33, 10), F(103)),
        (F(1), F(5, 2)),
        (2, 3, 5),
        (False, True),
    ):
        reward = F(1)
        scale = minimum_scale(first_price, q, refund, reward,
                              lesson, fraction, F(1))
        seed = (q + 1 - refund) * first_price
        ripe_after_root = seed - first_price + refund * first_price
        root_credit = scale * q * reward * lesson
        require(ripe_after_root == q * first_price, "root startup ledger")
        balance = ripe_after_root + root_credit
        rate = scale * q * reward
        cost = batch_liquidity(q, refund, q * first_price, count, use_refunds)
        direct = max(F(0), (cost - balance) / rate)
        multiplier = fraction if use_refunds else fraction * q / (q - refund)
        formula = max(F(0), lesson * (multiplier * geometric(q, count - 1) - 1))
        require(direct == formula, "positive-window root effort formula")
        require(execute_batch(balance + direct * rate, q, refund, q * first_price,
                              count, use_refunds)[0], "root effort suffices")
        if direct > 0:
            require(not execute_batch(balance + direct * F(99, 100) * rate,
                                      q, refund, q * first_price,
                                      count, use_refunds)[0],
                    "less than exact fluid root effort fails")
        if count == 2 and refund == 0:
            require(direct == 0, "one mature required lesson can buy two children")
            zero_excess_two_child_cases += 1
        cases += 1
    return {"effort_cases": cases,
            "zero_excess_two_child_cases": zero_excess_two_child_cases}


def fork_ledger(q, refund, fraction, credit_scale):
    """Root opens A and B; A later opens C. Every lesson here passes.

    P1=m=L=w=1, lesson duration p=fraction, a=credit_scale=s.
    After the root passes, wait q/a days, buy A and B, then attempt A.
    """
    require(credit_scale >= q, "fork batch can be funded within root window")
    seed = q + 1 - refund
    balance = seed - 1 + refund
    root_time = fraction
    credits = [(root_time, credit_scale * q)]
    batch_time = root_time + q / credit_scale
    balance += delivered_between(credits, root_time, batch_time)
    require(balance == q + q ** 2, "fork batch starts with exact liquidity")
    balance -= q
    balance -= q ** 2
    require(balance == 0, "buying both children consumes the ripe reserve")
    balance += refund * q  # A's once-only refund; B has not been attempted.
    completion = batch_time + fraction
    balance += delivered_between(credits, batch_time, completion)
    own_credit = credit_scale * q ** 3
    balance += own_credit * delivered_fraction(F(0))
    expression = q * (refund + min(credit_scale * fraction, credit_scale - q))
    require(balance == expression, "fork completion cash identity")
    require((balance < q ** 3)
            == (refund + min(credit_scale * fraction, credit_scale - q) < q ** 2),
            "fork G1 failure criterion")
    return balance, q ** 3


def check_all_pass_forks():
    cases = 0
    failures = 0
    minimum_scale_cases = 0
    for q, refund, fraction, enlargement in product(
        (F(5, 4), F(3, 2), F(2), F(3), F(5)),
        (F(0), F(1, 2), F(1)),
        (F(1, 100), F(1, 4), F(1, 2), F(1)),
        (F(1), F(2), F(10)),
    ):
        a = enlargement * (q - refund) / fraction
        if a < q:
            continue
        cash, price = fork_ledger(q, refund, fraction, a)
        cases += 1
        failures += int(cash < price)
        if enlargement == 1:
            require(cash < price, "minimum chain calibration fails this feasible fork")
            minimum_scale_cases += 1
    require(failures > 0 and minimum_scale_cases > 0, "nonvacuous fork failures")
    example_cash, example_price = fork_ledger(F(2), F(0), F(1, 2), F(4))
    require(example_cash == 4 and example_price == 8, "concrete fork shortage")
    return {"fork_cases": cases, "fork_shortages": failures,
            "minimum_scale_fork_shortages": minimum_scale_cases,
            "example_cash": str(example_cash), "example_price": str(example_price)}


def retry_chain(q, refund, duration, cooldown, failures):
    """Free failed retries add time, not purchases, refunds, or credit."""
    p = min(duration, F(1))
    scale = (q - refund) / p
    balance = q + 1 - refund
    time = F(0)
    credits = []
    successful_balances = []
    purchase_spending = F(0)
    refund_total = F(0)
    failed_attempts = 0
    for i, failure_count in enumerate(failures, 1):
        price = q ** (i - 1)
        require(balance >= price, "retry-chain purchase funded")
        balance -= price
        purchase_spending += price
        balance += refund * price
        refund_total += refund * price
        for _ in range(failure_count):
            next_time = time + duration + cooldown
            balance += delivered_between(credits, time, next_time)
            time = next_time
            failed_attempts += 1
        next_time = time + duration
        balance += delivered_between(credits, time, next_time)
        time = next_time
        # Both credited length and reward may exceed their guaranteed floor.
        lesson = F(1 + i % 3)
        reward = 1 + F(i % 2, 4)
        credits.append((time, scale * q ** i * lesson * reward))
        require(balance >= q ** i, "retry-chain R1 at eventual successful eligibility")
        successful_balances.append(balance)
    require(len(credits) == len(failures), "failed attempts issue no lesson credit")
    require(purchase_spending == geometric(q, len(failures)), "no retry purchase charge")
    require(refund_total == refund * purchase_spending, "refund is paid only once")
    require(failed_attempts == sum(failures), "all prescribed failures executed")
    return successful_balances, failed_attempts


def check_free_failed_retries():
    patterns = ((0, 0, 0, 0, 0, 0), (1, 1, 1, 1, 1, 1),
                (0, 1, 3, 2, 0, 4), (4, 0, 2, 0, 1, 3))
    runs = 0
    events = 0
    attempts = 0
    for q, refund, duration, cooldown, failures in product(
        (F(3, 2), F(2), F(3)),
        (F(0), F(1, 2), F(1)),
        (F(1, 10), F(1, 2), F(1), F(2)),
        (F(0), F(1, 3)),
        patterns,
    ):
        baseline, _ = retry_chain(q, refund, duration, cooldown, (0,) * len(failures))
        actual, failed = retry_chain(q, refund, duration, cooldown, failures)
        require(all(a >= b for a, b in zip(actual, baseline)),
                "free failed retries do not reduce corresponding eligibility cash")
        runs += 1
        events += len(actual)
        attempts += failed
    return {"chains": runs, "successful_eligibility_checks": events,
            "failed_attempts": attempts}


def check_stochastic_fork():
    """Policy-specific example, not a universal wait rate for the game."""
    state_cases = 0
    probability_cases = 0
    expected_wait_cases = 0
    for q, p, cooldown_ratio in product(
        (F(5, 4), F(2), F(3), F(5)),
        (F(1, 10), F(1, 4), F(1, 2), F(1)),
        (F(0), F(1, 2), F(2)),
    ):
        cooldown = p * cooldown_ratio
        alpha = 1 + cooldown / p
        remaining_horizon = 1 / p - 1
        threshold = ceil((q - 1) / alpha)
        for failures in range(9):
            root_credit = q ** 2 / p
            root_completion = p
            batch_time = 2 * p
            success_time = batch_time + (failures + 1) * p + failures * cooldown
            root_credits = [(root_completion, root_credit)]
            cash = delivered_between(root_credits, batch_time, success_time)
            v = min(1 + alpha * failures, remaining_horizon)
            require(cash == q ** 2 * v, "stochastic fork pre-repair cash")
            shortage = cash < q ** 3
            require(shortage == (remaining_horizon < q or failures < threshold),
                    "stochastic fork shortage event")
            new_credit = q ** 4 / p
            repair = p * max(F(0), (q - v) / (q ** 2 + 1),
                             (q - remaining_horizon) / q ** 2)
            require(0 <= repair <= p / q < 1, "repair-time bound")

            def cash_after(extra_time):
                old_delivery = delivered_between(root_credits, success_time,
                                                 success_time + extra_time)
                return cash + old_delivery + new_credit * delivered_fraction(extra_time)

            require(cash_after(repair) >= q ** 3, "repair time funds C")
            if repair > 0:
                require(cash_after(repair * F(999, 1000)) < q ** 3,
                        "smaller repair time fails")
            state_cases += 1

        for probability in (F(0), F(1, 5), F(1, 2), F(9, 10)):
            if remaining_horizon < q:
                prefix = sum(((1 - probability) * probability ** j for j in range(12)), F(0))
                exact_probability = prefix + probability ** 12
                formula = F(1)
            else:
                exact_probability = sum(
                    ((1 - probability) * probability ** j for j in range(threshold)), F(0))
                formula = 1 - probability ** threshold
            require(exact_probability == formula, "geometric shortage probability")
            probability_cases += 1

            saturation = max(0, ceil((remaining_horizon - 1) / alpha))

            def repair_from_rates(failures):
                v = min(1 + alpha * failures, remaining_horizon)
                deficit = max(F(0), q ** 3 - q ** 2 * v)
                old_remaining = q ** 2 * (remaining_horizon - v)
                new_rate = q ** 4 / p
                old_rate = q ** 2 / p
                old_duration = old_remaining / old_rate
                combined_rate = new_rate + old_rate
                first_piece = deficit / combined_rate
                if first_piece <= old_duration:
                    return first_piece
                return old_duration + (deficit - combined_rate * old_duration) / new_rate

            cutoff = saturation + 5
            direct_mean = sum(
                ((1 - probability) * probability ** j * repair_from_rates(j)
                 for j in range(cutoff)), F(0)
            ) + probability ** cutoff * repair_from_rates(cutoff)
            tail_wait = p * max(F(0), q - remaining_horizon) / q ** 2
            formula_mean = sum(
                ((1 - probability) * probability ** j
                 * p * max(F(0),
                           (q - min(1 + alpha * j, remaining_horizon)) / (q ** 2 + 1),
                           (q - remaining_horizon) / q ** 2)
                 for j in range(saturation)), F(0)
            ) + probability ** saturation * tail_wait
            require(direct_mean == formula_mean, "exact geometric mean repair time")
            expected_wait_cases += 1
    return {"repair_ledger_states": state_cases,
            "geometric_probability_cases": probability_cases,
            "exact_expected_wait_cases": expected_wait_cases}


def town_income(levels, memories, k, puzzle_factor=F(1), base=F(1)):
    return puzzle_factor * sum(
        (base * k ** (level - 1) * memory for level, memory in zip(levels, memories)), F(0))


def check_town_income_ratios():
    cases = 0
    for levels, memories, k, puzzle_factor in product(
        product((1, 4, 8), repeat=3),
        product((F(1, 10), F(1)), repeat=3),
        (F(1009, 1000), F(2)),
        (F(1), F(3, 2)),
    ):
        old_income = town_income(levels, memories, k, puzzle_factor)
        raw_total = old_income / puzzle_factor
        for building in range(3):
            updated = list(levels)
            updated[building] += 1
            new_income = town_income(updated, memories, k, puzzle_factor)
            old_building_income = k ** (levels[building] - 1) * memories[building]
            expected_ratio = 1 + (k - 1) * old_building_income / raw_total
            production_increment = k ** (levels[building] - 1) * (k - 1)
            require(new_income / old_income == expected_ratio, "town income ratio")
            require(new_income - old_income
                    == puzzle_factor * memories[building] * production_increment,
                    "puzzle factor belongs in the town-income increment")
            require(1 < expected_ratio < k,
                    "upgrading one of three positive producers does not multiply town income by k")
            cases += 1
    k = F(1009, 1000)
    require(town_income((2, 1, 1), (F(1),) * 3, k) / 3 == F(1003, 1000),
            "first upgrade town ratio is 1.003, not 1.009")
    return cases


@dataclass(frozen=True)
class Transaction:
    day: int
    building: int
    target_level: int
    prior_purchases: int
    quote: F
    base_quote: F
    income_before: F
    cumulative_spending: F


@dataclass(frozen=True)
class ReturnState:
    day: int
    purchases: int
    earned: F
    spent: F
    balance: F
    cheapest_base: object
    levels: tuple


def simulate_small_town(theta=F(1), ratio=F(1)):
    """Three buildings open initially; all gates open; returns daily.

    Each building has memory 1, F*u=1, and levels 1 through 12. Ties use
    building number. The reference base quote for target level l is
    b_l=3*k^(l-2). A perturbed quote is theta*ratio^U*b_l.
    """
    k = F(1009, 1000)
    levels = [1, 1, 1]
    balance = F(0)
    earned = F(0)
    spent = F(0)
    purchases = 0
    transactions = []
    returns = []
    for day in range(1, 1001):
        income = town_income(levels, (F(1),) * 3, k)
        balance += income
        earned += income
        while True:
            choices = []
            for building, level in enumerate(levels):
                if level < 12:
                    target = level + 1
                    base_quote = 3 * k ** (target - 2)
                    quote = theta * ratio ** purchases * base_quote
                    choices.append((quote, building, target, base_quote))
            if not choices:
                break
            quote, building, target, base_quote = min(choices)
            if balance < quote:
                break
            income_before = town_income(levels, (F(1),) * 3, k)
            balance -= quote
            spent += quote
            transactions.append(Transaction(day, building, target, purchases, quote,
                                            base_quote, income_before, spent))
            levels[building] = target
            purchases += 1
        open_bases = [3 * k ** (level - 1) for level in levels if level < 12]
        cheapest = min(open_bases) if open_bases else None
        require(balance == earned - spent, "continuous-coin cash ledger")
        returns.append(ReturnState(day, purchases, earned, spent, balance,
                                   cheapest, tuple(levels)))
        if all(level == 12 for level in levels):
            return transactions, returns
    raise AssertionError("finite small reference simulation did not terminate")


def check_reference_mismatch_and_perturbation():
    k = F(1009, 1000)
    reference, stops = simulate_small_town()
    require(len(reference) == 33, "three buildings require 33 level increments")
    require(all(item.quote == item.base_quote for item in reference), "Rule S reference quotes")
    first_by_level = {}
    for item in reference:
        first_by_level.setdefault(item.target_level, item)
    require(len(first_by_level) == 11, "every upgrade level has a first transaction")
    for level, item in first_by_level.items():
        require(item.base_quote == item.income_before == 3 * k ** (level - 2),
                "base quote equals income before the first transaction at that level")

    level_two = [item for item in reference if item.target_level == 2]
    require(len(level_two) == 3, "three same-level reference purchases")
    require([item.quote for item in level_two] == [F(3)] * 3,
            "Rule S has a common level-two price")
    require([item.income_before for item in level_two]
            == [F(3), F(3009, 1000), F(3018, 1000)],
            "transaction-time income differs for purchases of the same level")
    require(level_two[1].income_before != level_two[1].quote,
            "transaction-indexed income quote fails to reproduce Rule S")

    nonterminal_stops = [state for state in stops if state.cheapest_base is not None]
    require(nonterminal_stops, "reference has affordability stops")
    stop_ratios = []
    for state in nonterminal_stops:
        require(state.balance < state.cheapest_base, "reference really stops buying")
        stop_ratios.append(state.earned / (state.spent + state.cheapest_base))
    lam = max(stop_ratios, default=F(0))
    require(0 <= lam < 1, "strict finite-reference stopping margin")
    theta = (1 + lam) / 2
    max_purchases = 33
    ratio = 1 + (1 - theta) / (2 * max_purchases)
    require(lam < theta < 1 and ratio > 1, "nontrivial purchase-dependent perturbation")
    # For x=(1-theta)/(2M), (1+x)^M <= 1/(1-Mx)=2/(1+theta).
    # This also gives theta*ratio^M < 1; check it here with exact powers.
    require(ratio ** max_purchases <= 2 / (1 + theta), "finite binomial/geometric bound")
    require(theta * ratio ** max_purchases < 1, "uniform multiplier upper bound")

    quote_checks = 0
    for purchase_count, target in product(range(max_purchases), range(2, 13)):
        baseline = 3 * k ** (target - 2)
        changed = theta * ratio ** purchase_count * baseline
        require(theta * baseline <= changed < baseline,
                "every possible finite-course quote is below Rule S")
        if purchase_count < max_purchases - 1:
            next_quote = theta * ratio ** (purchase_count + 1) * baseline
            require(next_quote / changed == ratio,
                    "one purchase multiplies all fixed-target quotes uniformly")
        if target < 12:
            next_level = theta * ratio ** purchase_count * (3 * k ** (target - 1))
            require(next_level / changed == k, "higher target level has a higher price")
        quote_checks += 1

    perturbed, changed_stops = simulate_small_town(theta, ratio)
    require([(x.day, x.building, x.target_level) for x in perturbed]
            == [(x.day, x.building, x.target_level) for x in reference],
            "entire reference purchase order and times are replayed exactly")
    require(len(stops) == len(changed_stops), "reference completion return is preserved")
    for original, changed in zip(reference, perturbed):
        require(changed.quote < original.quote, "each replayed purchase is cheaper")
        require(changed.cumulative_spending < original.cumulative_spending,
                "replayed prefix spending is lower")
    for original, changed in zip(stops, changed_stops):
        require(original.day == changed.day and original.levels == changed.levels,
                "levels agree at every return")
        require(original.earned == changed.earned, "income trajectory is identical")
        require(changed.balance >= original.balance, "cash need not equal reference cash")
        if original.cheapest_base is not None:
            require(original.earned < theta * (original.spent + original.cheapest_base),
                    "strict stopping-margin inequality")
            current_quote = theta * ratio ** changed.purchases * original.cheapest_base
            require(changed.balance < current_quote, "perturbed policy buys no extra item")

    return {
        "transactions": len(reference),
        "completion_day": stops[-1].day,
        "nonterminal_return_stops": len(nonterminal_stops),
        "all_possible_quote_checks": quote_checks,
        "lambda_exact": str(lam),
        "theta_exact": str(theta),
        "r_exact": str(ratio),
        "lambda_decimal": float(lam),
        "theta_decimal": float(theta),
        "r_decimal": float(ratio),
        "same_level_rule_s_quotes": [str(item.quote) for item in level_two],
        "same_level_transaction_income_quotes": [str(item.income_before) for item in level_two],
    }, theta


def check_low_income_stalls(theta):
    """Abstract positive-memory samples; no claim of scheduler reachability."""
    results = []
    for length in (1, 7, 100, 10000):
        cheapest_price = 3 * theta
        memory = theta / (length + 1)
        require(0 < memory <= 1, "memory respects the stated numerical bounds")
        daily_income = town_income((1, 1, 1), (memory,) * 3, F(1009, 1000))
        require(daily_income == cheapest_price / (length + 1), "chosen low-income scale")
        balance = F(0)
        for _ in range(length):
            balance += daily_income
            require(balance < cheapest_price, "an open item remains unaffordable")
        balance += daily_income
        require(balance == cheapest_price, "first purchase becomes affordable next return")
        results.append({"consecutive_unaffordable_returns": length,
                        "first_affordable_return": length + 1,
                        "daily_income_over_price": str(F(1, length + 1))})
    return results


def check_finite_exclusion_margin():
    """Two required upgrades, two returns, and every legal completing trace.

    This is a finite counterfactual test of the general exclusion-margin
    theorem, not a full-course leave-one-out calibration.
    """
    k = F(1009, 1000)
    f_max = k ** 11
    omitted_income_factor = 1 / f_max
    traces = tuple(
        (order, days)
        for order in permutations(range(2))
        for days in combinations_with_replacement((1, 2), 2)
    )

    def prefix_deficits(order, days, income_factor, theta=F(1), ratio=F(1)):
        levels = [1, 1]
        earned = F(0)
        spent = F(0)
        current_day = 0
        deficits = []
        for count, (building, purchase_day) in enumerate(zip(order, days)):
            while current_day < purchase_day:
                earned += income_factor * sum((k ** (level - 1) for level in levels), F(0))
                current_day += 1
            spent += theta * ratio ** count * 2
            deficits.append(spent - earned)
            levels[building] += 1
        return deficits

    baseline_deficits = [
        max(prefix_deficits(order, days, omitted_income_factor))
        for order, days in traces
    ]
    gamma = min(baseline_deficits)
    require(gamma > 0, "all omitted-puzzle completion traces fail before the deadline")
    total_base_cost = F(4)
    reference_stop_ratio = F(1, 2)
    lower = max(F(0), reference_stop_ratio, 1 - gamma / total_base_cost)
    theta = (1 + lower) / 2
    ratio = 1 + (1 - theta) / 4
    require(theta * ratio < 1, "two-purchase perturbation stays below Rule S")
    require(gamma - (1 - theta) * total_base_cost >= gamma / 2,
            "positive exclusion margin is retained")
    for order, days in traces:
        changed = max(prefix_deficits(order, days, omitted_income_factor, theta, ratio))
        require(changed > 0, "every omitted-puzzle completing trace remains infeasible")
    require(max(prefix_deficits((0, 1), (1, 2), F(1), theta, ratio)) <= 0,
            "the full-score reference still buys at both returns")
    first_return_balance = 2 - 2 * theta
    require(first_return_balance < 2 * theta * ratio,
            "the full-score reference still stops after its first purchase")
    return {"complete_counterfactual_traces": len(traces),
            "baseline_exclusion_margin": str(gamma),
            "retained_margin_lower_bound": str(gamma - (1 - theta) * total_base_cost)}


def main():
    reference_result, theta = check_reference_mismatch_and_perturbation()
    result = {
        "123": {
            "calibrated_price_rate_identity_checks": check_price_rate_identity(),
            "batch_liquidity": check_batch_liquidity(),
            "positive_window_root_branch": check_root_branch_effort(),
            "all_pass_fork": check_all_pass_forks(),
            "free_failed_retry_chains": check_free_failed_retries(),
            "policy_specific_stochastic_fork": check_stochastic_fork(),
        },
        "124": {
            "town_income_ratio_checks": check_town_income_ratios(),
            "reference_replay": reference_result,
            "low_income_stall_samples": check_low_income_stalls(theta),
            "finite_exclusion_margin": check_finite_exclusion_margin(),
        },
        "status": "all checks passed",
        "scope": ("Exact finite checks of the stated mathematical models. "
                  "The actual course, memory scheduler, and player population are not validated."),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
