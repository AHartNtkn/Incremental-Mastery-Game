"""The arithmetic program gives the right answer to every kind of problem in problems.py, in every way it can, on one page.

python3 procedure/tests/test_page.py [how many problems of each kind] [tasks ...]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "content/grade4/methods"))
from pages import PROGRAM, P, check, digits, draw, scatter  # noqa: E402


def test_answers():
    runs, _, big, idle = check(2)         # fails at the first wrong answer
    assert set(runs) == set(P.TASKS), set(P.TASKS) ^ set(runs)
    assert not big, big
    assert not idle, idle


def test_facts_can_be_worked_out():
    for _, ask in digits():
        ways = PROGRAM.ways(ask)
        assert any(not w.steps[0].startswith("know ") for w in ways), ask


def test_nothing_wrong_can_be_read():
    """However the statements are strewn over the page"""
    asks = [a for i in range(0, 60, 2) for a in draw(i, 1)]
    assert sum(scatter(asks[k::10], k) for k in range(10)) > 1000


if __name__ == "__main__":
    runs, most, big, idle = check(int(sys.argv[1]) if len(sys.argv) > 1 else 2, sys.argv[2:])
    print(sum(runs.values()), "problems of", len(runs), "tasks, all right in every way;", len(big), "don't fit:", big[:5])
    print("the most squares:", most.most_common(12), "\nidle:", *idle, sep="\n")
