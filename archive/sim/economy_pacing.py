"""Toy check that the economy-pacing problem of docs/theory/11 has a real
trade-off, in the scale-free economy of 11 section 3.

Normalised wealth w = money / price of the next topic. Income and topic
prices both grow by factor h per learned topic, so normalised time income is a
constant c (next-topic prices per day). Design levers:
  c     time-accrued income, in next-topic prices per day
  q     lump paid per completed lesson, in next-topic prices (action-indexed)
  h     price (and income) growth per learned topic
  C     storage cap in next-topic prices (inf = none)
  mode  'purchase': each further topic in a session costs h times more;
        'session' : topics bought in one session all cost the price posted at
                    session start (price indexed by lagged knowledge).

Environment: lesson readiness accrues at lam lessons/day, at most LBAR
pending; sessions follow a gap pattern. A ready lesson the player can't
afford is lost (the scheduler gives the time to reviews).

Measured, worst case over environments:
  blocked   fraction of ready lessons lost for lack of money
  abundant  fraction of lesson sessions where, after buying every lesson the
            scheduler offers, the player could still afford one more topic
  forfeit   fraction of time income lost to the cap
  idle      share of income that is time-accrued (1 = pure idle economy),
            summed in a common currency, reported as the minimum over
            environments. (Before 2026-11-24 this summed each payment in the
            next-topic price at the time it was paid, which mixes units and
            overstated the idle share of steep designs; see
            docs/theory/12, "Reading the numerical illustration".)
Run: python3 archive/sim/economy_pacing.py
"""
import itertools, math

LBAR = 2
LAMS = [0.3, 0.5, 0.7, 1.0]          # pace ratio kappa = 3.3
GAPS = {'daily': [1], 'skip1': [1, 1, 1, 1, 1, 2], 'alt': [2],
        'away7': [1] * 13 + [7]}


def run(c, q, h, C, mode, lam, gaps, days=3000, burn=200):
    w = tok = t = 0.0
    k = slots = blocked = lsess = abundant = 0
    forfeit = acc_time = acc_lump = 0.0
    cost = (lambda j: sum(h ** i for i in range(j))) if mode == 'purchase' else (lambda j: j)
    while t < days:
        d = gaps[k % len(gaps)]; k += 1; t += d
        gain = c * d
        neww = min(w + gain, max(w, C))
        if t >= burn:
            forfeit += w + gain - neww; acc_time += gain
        w = neww
        tok = min(LBAR, tok + lam * d)
        l = int(tok + 1e-9); tok -= l
        if l == 0:
            continue
        if t >= burn:
            lsess += 1; slots += l
            abundant += w >= cost(l + 1) - 1e-12
        # acc_* are kept in units of the current next-topic price, so every
        # price rise rescales them: the shares are then common-currency shares.
        if mode == 'purchase':
            for _ in range(l):
                if w >= 1 - 1e-12:
                    w = (w - 1) / h + q          # lesson done: lump paid in new units
                    acc_time /= h; acc_lump /= h; forfeit /= h
                    acc_lump += q * (t >= burn)
                else:
                    blocked += t >= burn
        else:
            j = min(l, int(w + 1e-12))
            w = (w - j) / h ** j + q * j
            acc_time /= h ** j; acc_lump /= h ** j; forfeit /= h ** j
            acc_lump += q * j * (t >= burn); blocked += (l - j) * (t >= burn)
    return (blocked / slots, abundant / lsess, forfeit / max(acc_time, 1e-12),
            acc_time / max(acc_time + acc_lump, 1e-12))


def worst(*design):
    rs = [run(*design, lam, g) for lam in LAMS for g in GAPS.values()]
    return (max(r[0] for r in rs), max(r[1] for r in rs), max(r[2] for r in rs),
            min(r[3] for r in rs))


def front(pts, keys):
    sign = [1, 1, 1, -1]
    f = [p for p in pts if not any(
        all(sign[i] * q[1][i] <= sign[i] * p[1][i] for i in keys) and
        any(sign[i] * q[1][i] < sign[i] * p[1][i] for i in keys) for q in pts)]
    return sorted(f, key=lambda p: tuple(sign[i] * p[1][i] for i in reversed(keys)))


def show(title, f):
    print(title)
    print('  %-34s %8s %8s %8s %6s' % ('c, q, h, C, pricing', 'blocked', 'abundant', 'forfeit', 'idle'))
    for d, m in f:
        print('  %-34s %8.3f %8.3f %8.3f %6.2f' % ('%.2f, %.2f, %g, %g, %s' % d, *m))


def main():
    grid = itertools.product([0.3, 0.5, 0.7, 1.0, 1.4], [0.0],
                             [1.0, 1.1, 1.3, 1.6, 2, 2.5, 3, 4, 6],
                             [1.5, 2, 3, math.inf], ['purchase', 'session'])
    pts = [(d, worst(*d)) for d in grid]
    show('A. Pure idle economy (q = 0): Pareto front of blocked / abundant / forfeit', front(pts, [0, 1, 2]))
    grid = itertools.product([0.0, 0.1, 0.2, 0.3], [0.0, 0.5, 0.8, 1.0, 1.2],
                             [1.0, 1.3, 2, 3, 4], [math.inf], ['purchase', 'session'])
    pts = [(d, worst(*d)) for d in grid]
    show('\nB. Adding a per-lesson lump q, no cap: front of blocked / abundant / idle share', front(pts, [0, 1, 3]))
    print('\nC. Highest idle share with no blocking and no abundance, by growth bound h')
    pts = [(d, worst(*d)) for d in itertools.product(
        [0.1 * i for i in range(1, 17)], [0.1 * i for i in range(0, 13)],
        [1.3, 1.6, 2, 3, 4, 6, 10], [math.inf], ['purchase', 'session'])]
    for hmax in [1.3, 1.6, 2, 3, 4, 6, 10]:
        ok = [p for p in pts if p[0][2] <= hmax and p[1][0] == 0 and p[1][1] == 0]
        if not ok:
            print('  h <= %-4g  none' % hmax); continue
        d, m = max(ok, key=lambda p: p[1][3])
        print('  h <= %-4g  idle share %.2f  (c=%.1f, q=%.1f, h=%g, %s)' % (hmax, m[3], d[0], d[1], d[2], d[4]))


if __name__ == '__main__':
    main()
