"""The arithmetic page program gives the right answer to every kind of problem in problems.py.

python3 procedure/tests/test_page.py [how many problems of each kind] [tasks ...]"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "content/grade4/methods"))
from pages import PROGRAM, P, check, count  # noqa: E402


def test():
    runs, wrong, idle, _ = check(1)
    assert not wrong, wrong[:5]
    assert set(runs) == set(P.TASKS), set(P.TASKS) ^ set(runs)
    assert not idle, idle


if __name__ == "__main__":
    runs, wrong, idle, sizes = check(int(sys.argv[1]) if len(sys.argv) > 1 else 4, sys.argv[2:])
    print(count(PROGRAM), "rules;", sum(runs.values()), "problems of", len(runs), "tasks;", len(wrong), "wrong")
    print({t: (n, sizes[t]) for t, n in runs.items()})
    seen = Counter(w[0] for w in wrong)
    print(seen, *[next(w for w in wrong if w[0] == t) for t in seen], sep="\n")
    print("idle:", idle)
