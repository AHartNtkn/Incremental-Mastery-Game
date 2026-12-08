#!/usr/bin/env python3
"""Executable arithmetic check for the explicitly corrected economy in note 126.

Run with Python 3.10 or later; no third-party packages are required.
This integrates exactly between purchase thresholds and rate changes, apart
from floating-point rounding. It does not simulate or fit an FSRS course.
The price counter counts ALL purchases, including monuments.
"""

from dataclasses import dataclass
from math import exp, isclose, prod
import json


@dataclass(frozen=True)
class Economy:
    n: int
    bonuses: tuple[float, ...]
    initial_earnings: float = 1.00001
    coin_scale: float = 2.002
    theta: float = 0.1
    inflation_log: float = 0.7
    memory_floor: float = 0.8
    completion_window: float = 3.0
    omission_wait: float = 10.0

    def __post_init__(self):
        assert self.n >= 1 and len(self.bonuses) >= 1
        assert all(x > 0 for x in self.bonuses)
        assert 0 <= self.initial_earnings < self.coin_scale
        assert self.theta > 0 and self.inflation_log > 0
        assert 0 < self.memory_floor < 1
        assert self.completion_window > 0 and self.omission_wait > 0

    @property
    def p(self):
        return len(self.bonuses)

    @property
    def fmax(self):
        return 1 + sum(self.bonuses)

    @property
    def u(self):
        return self.fmax ** (1 / 12)

    @property
    def total_items(self):
        return 12 * self.n + self.p

    @property
    def cheap_items(self):
        return 11 * self.n

    @property
    def g(self):
        return exp(self.inflation_log / self.total_items)

    def upgrade_base(self, level):
        assert 0 <= level < 12
        return self.coin_scale * (1 + self.theta * level)

    def monument_base(self, index):
        assert 0 <= index < self.p
        return self.coin_scale * (
            1 + 10 * self.theta + self.theta * (index + 1) / (self.p + 1)
        )

    def prices(self):
        bases = [
            self.upgrade_base(level)
            for level in range(11)
            for _ in range(self.n)
        ]
        bases += [self.monument_base(p) for p in range(self.p)]
        bases += [self.upgrade_base(11)] * self.n
        assert all(a <= b for a, b in zip(bases, bases[1:]))
        assert self.upgrade_base(10) < min(
            self.monument_base(p) for p in range(self.p)
        )
        assert max(self.monument_base(p) for p in range(self.p)) < self.upgrade_base(11)
        return [base * self.g ** rank for rank, base in enumerate(bases)]

    def multipliers(self, purchases, omitted):
        """Town-average building multiplier and actual puzzle multiplier."""
        assert 0 <= purchases <= self.total_items
        if purchases <= self.cheap_items:
            tier, within = divmod(purchases, self.n)
            a = self.u ** tier * (1 + (self.u - 1) * within / self.n)
            return a, 1.0
        bought_monuments = min(purchases - self.cheap_items, self.p)
        f = 1 + sum(
            bonus
            for index, bonus in enumerate(self.bonuses[:bought_monuments])
            if index != omitted
        )
        final_upgrades = max(0, purchases - self.cheap_items - self.p)
        a = self.u ** 11 * (1 + (self.u - 1) * final_upgrades / self.n)
        return a, f

    def phases(self):
        """Return (end of memory clock interval, raw town rate) pairs."""
        a = self.memory_floor * self.completion_window / 3
        d = self.memory_floor * self.completion_window / (3 * self.p)
        z = self.memory_floor * self.completion_window / 3
        prices = self.prices()
        result = []
        start = 0.0
        for rank, cost in enumerate(prices):
            if rank < self.cheap_items:
                end = a * (rank + 1) / self.cheap_items
            elif rank < self.cheap_items + self.p:
                end = a + (rank - self.cheap_items + 1) * d
            else:
                end = a + self.p * d + (
                    rank - self.cheap_items - self.p + 1
                ) * z / self.n
            building, puzzle = self.multipliers(rank, None)
            needed = cost - self.initial_earnings if rank == 0 else cost
            result.append((end, needed / ((end - start) * building * puzzle)))
            start = end
        return result

    def final_upgrade_cost(self):
        return sum(self.prices()[-self.n:])

    def tail_rate(self):
        q_min = min(self.bonuses) / self.fmax
        return q_min * self.final_upgrade_cost() / (self.fmax ** 2 * self.omission_wait)


def run(economy, omitted=None, memory=1.0):
    """Integrate one purchase path with constant memory in the permitted range."""
    assert economy.memory_floor <= memory <= 1
    prices = economy.prices()
    wallet = economy.initial_earnings
    earned = wallet
    rank = 0
    clock = 0.0
    purchase_times = []
    tolerance = 2e-10

    for end, base_rate in economy.phases():
        while clock < end - 1e-14:
            if rank == economy.total_items:
                building, puzzle = economy.multipliers(rank, omitted)
                earned += (end - clock) * base_rate * building * puzzle
                wallet += (end - clock) * base_rate * building * puzzle
                clock = end
                break
            building, puzzle = economy.multipliers(rank, omitted)
            rate = base_rate * building * puzzle
            need = max(0.0, prices[rank] - wallet)
            elapsed = need / rate
            remaining = end - clock
            if elapsed <= remaining + tolerance * max(1.0, remaining):
                # Rounding can place a mathematically exact endpoint a few ulps
                # beyond the interval. Snap only within the stated tolerance.
                elapsed = min(elapsed, remaining)
                earned += need
                wallet = 0.0
                clock += elapsed
                rank += 1
                purchase_times.append(clock / memory)
            else:
                amount = rate * remaining
                earned += amount
                wallet += amount
                clock = end
        clock = end

    full_clock = economy.phases()[-1][0]
    full_finish = full_clock / memory
    deficit = sum(prices) - earned
    tail = economy.tail_rate()

    while rank < economy.total_items:
        building, puzzle = economy.multipliers(rank, omitted)
        rate = tail * building * puzzle
        need = max(0.0, prices[rank] - wallet)
        clock += need / rate
        earned += need
        wallet = 0.0
        rank += 1
        purchase_times.append(clock / memory)

    finish = purchase_times[-1]
    if omitted is None:
        assert isclose(finish, full_finish, rel_tol=2e-8, abs_tol=2e-8)
        assert finish <= economy.completion_window + 2e-8
        monument_times = purchase_times[
            economy.cheap_items:economy.cheap_items + economy.p
        ]
        gaps = [b - a for a, b in zip(monument_times, monument_times[1:])]
        if gaps:
            assert max(gaps) <= min(gaps) / economy.memory_floor + 2e-8
    else:
        required = economy.bonuses[omitted] / economy.fmax * economy.final_upgrade_cost()
        assert deficit >= required - 2e-7 * max(1.0, required)
        assert finish - full_finish >= economy.omission_wait - 2e-6

    return {
        "omitted_puzzle": omitted,
        "memory": memory,
        "finish_days_after_mastery": round(finish, 9),
        "full_finish_days_after_mastery": round(full_finish, 9),
        "deficit_at_full_finish": round(max(0.0, deficit), 9),
    }


def main():
    cases = [
        Economy(1, (0.2,)),
        Economy(3, (0.4, 0.6)),
        Economy(7, (0.01, 0.49, 1.5)),
        Economy(285, (0.5, 1.0, 1.5)),
    ]
    checked = 0
    examples = []
    for economy in cases:
        assert isclose(prod([economy.u] * 12), economy.fmax, rel_tol=1e-12)
        for memory in (1.0, economy.memory_floor):
            for omitted in (None, *range(economy.p)):
                result = run(economy, omitted, memory)
                checked += 1
                if economy.n == 3 and memory == 1.0:
                    examples.append(result)

    # A proportional wait uses the observed mastery time only after mastery.
    for observed_mastery in (59.0, 549.0):
        economy = Economy(3, (0.4, 0.6), omission_wait=0.1 * observed_mastery)
        for omitted in range(economy.p):
            run(economy, omitted)
            checked += 1

    print(json.dumps({"checked_paths": checked, "example_N3_P2": examples}, indent=2))


if __name__ == "__main__":
    main()
