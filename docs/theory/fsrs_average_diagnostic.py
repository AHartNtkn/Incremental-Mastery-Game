"""Numerical renewal-equation diagnostic for the capped FSRS-4.5 arm.

Example: OPENBLAS_NUM_THREADS=1 python3 fsrs_average_diagnostic.py --nodes 650
Requires NumPy and SciPy. Floating-point results are not error enclosures.
"""

import argparse
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nodes", type=int, default=650)
    parser.add_argument("--upper-log-stability", type=float, default=11)
    parser.add_argument("--upper-log-age", type=float, default=13)
    parser.add_argument("--age-step", type=float, default=0.008)
    parser.add_argument("--integer-ages", type=int, default=775)
    parser.add_argument("--linear", action="store_true")
    parser.add_argument("--split-first-review", action="store_true",
                        help="compare first reviews before and after age 57500 at stability 150000")
    args = parser.parse_args()

    stability, target_age, difficulty = 200.0, 645, 10
    if args.split_first_review:
        stability, target_age = 150000.0, 57500
    nodes = args.nodes
    log_step = (args.upper_log_stability + 3) / (nodes - 1)
    target = round((np.log10(stability) + 3) / log_step)
    log_grid = np.log10(stability) + log_step * (np.arange(nodes) - target)
    s = (10**log_grid)[:, None]
    s[target, 0] = stability
    dense = args.integer_ages
    sparse_ages = np.round(10**np.arange(np.log10(dense),
                            args.upper_log_age + args.age_step, args.age_step))
    base_ages = np.unique(np.r_[np.arange(dense + 1), sparse_ages, target_age - 1, target_age])
    ages = np.unique(np.r_[base_ages, base_ages + 1])
    duration = ages + 1
    age_index = int(np.searchsorted(ages, target_age))
    rows = np.arange(nodes)

    c = 19 / 81
    y = c * ages / s
    root = np.sqrt(1 + y)
    recall = 1 / root
    deficit = y / (root * (root + 1))
    sum_deficit = np.empty_like(deficit)
    sum_deficit[:, :dense+1] = np.cumsum(deficit[:, :dense+1], axis=1)

    # Sum the distant tail by Euler-Maclaurin through its first derivative.
    # Rationalize the integral to preserve precision when s is very large.
    tail = slice(dense+1, None)
    distance = ages[tail] - dense
    start, end = root[:, [dense]], root[:, tail]
    integral = distance * c / s * (dense/(start+1) + ages[tail]/(end+1)) / (start+end)
    endpoint = (deficit[:, tail] - deficit[:, [dense]]) / 2
    derivative = c / (24*s) * (end**-3 - start**-3)
    sum_deficit[:, tail] = sum_deficit[:, [dense]] + integral + endpoint + derivative

    success = s + np.exp(1.6474)*(11-difficulty)*s**(1-.1367)*np.expm1(1.0461*deficit)
    lapse = np.minimum(s, 2.1072*difficulty**(-.0793)*np.expm1(.3246*np.log1p(s))
                        *np.exp(1.587*deficit))

    def interpolate(destination, probability):
        position = np.clip((np.log10(destination)-log_grid[0])/log_step,
                           0, nodes-1.0000000001)
        left = position.astype(int)
        t = position-left
        if args.linear:
            return [(left, probability*(1-t)), (left+1, probability*t)]
        coefficients = (-.5*t*(1-t)**2, 1-2.5*t*t+1.5*t**3,
                        .5*t+2*t*t-1.5*t**3, -.5*t*t*(1-t))
        return [(np.clip(left+offset, 0, nodes-1), probability*coefficient)
                for offset, coefficient in zip((-1, 0, 1, 2), coefficients)]

    transitions = interpolate(success, recall) + interpolate(lapse, deficit)
    policy = np.full(nodes, 1)
    for price in (5000., 100000.):
        for iteration in range(120):
            columns = np.concatenate([idx[rows, policy] for idx, _ in transitions])
            entries = np.concatenate([w[rows, policy] for _, w in transitions])
            matrix = sparse.coo_matrix((entries, (np.tile(rows, len(transitions)), columns)),
                                       shape=(nodes, nodes)).tocsr()
            # Exclude the self-transition before differencing probabilities.
            matrix.setdiag(0)
            matrix.eliminate_zeros()
            system = (sparse.diags(np.asarray(matrix.sum(axis=1)).ravel()) - matrix).tolil()
            reference = nodes//2
            system[:, reference] = duration[policy, None]
            value = spsolve(system.tocsc(), sum_deficit[rows, policy]+price)
            loss_rate = value[reference]
            value[reference] = 0
            expected_next = sum(weight*value[idx] for idx, weight in transitions)
            # One fresh-to-fresh cycle's cost minus its average cost.
            score = sum_deficit+price+expected_next-loss_rate*duration-value[:, None]
            candidate = np.argmin(score[:, 1:], axis=1)+1
            improvement = score[rows, policy]-score[rows, candidate]
            change = improvement > 1e-9+2e-14*np.abs(value)
            if not np.any(change):
                break
            policy[change] = candidate[change]
        else:
            raise RuntimeError("Policy iteration has not converged")
        if not 0 < loss_rate < min(price, 1):
            raise RuntimeError("This diagnostic requires positive gain above daily review")
        row = score[target]
        if args.split_first_review:
            early = np.argmin(row[:age_index])
            late = age_index + np.argmin(row[age_index:])
            print(f"price={price:g} early_age={ages[early]:.0f} late_age={ages[late]:.0f} "
                  f"early_cost_minus_late={row[early]-row[late]:+.6f}")
            continue
        later = age_index+1+np.argmin(row[age_index+1:])
        # Positive means exercising now earns more than waiting.
        print(f"price={price:g} gain={1-loss_rate:.9f} "
              f"advantage={row[later]-row[age_index]:+.6f} "
              f"best_later_age={ages[later]:.0f} iterations={iteration+1}")


if __name__ == "__main__":
    main()
