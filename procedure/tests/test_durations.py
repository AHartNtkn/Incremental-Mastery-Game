"""Lesson and review minutes as the typical player's expected time (note 166; note 170): a problem is the mean
over the skill's problems of its replay's drops, Done and the prompt; the walk adds each worked step's reason
read once; a lesson is the walk, a practice problem and two scored ones; a review is a scored problem and the
walk on a miss, 1 - 0.9 of the time."""
import pathlib, sys, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from durations import DurationsError, item_par, item_row, node_minutes, table, write_minutes  # noqa: E402

KLM = {"drag": 0.1, "done": 0.05, "wpm": 100}


def step(rule, reason=""):
    return {"id": rule, "rule": rule, "inputs": [], "result": 0, "reason": reason}


def it(*problems, prompt="Find it."):
    """`problems`: each a list of (step, drops) pairs; drops is the step's replay entry."""
    return {"prompt": prompt,
            "problems": [{"givens": {}, "steps": [st for st, _ in p], "answer": f"step:{p[-1][0]['id']}"} for p in problems],
            "scripts": [[e for _, e in p] for p in problems]}


S = [(step("n", "one two three four five"), [0]), (step("copy"), []), (step("n"), [3])]   # copy: base, no drop
T = [(step("c"), [1, 2]), (step("c"), [0])]                                             # three drops


class Durations(unittest.TestCase):
    def test_problem_is_the_mean(self):
        r = item_row("q", it(S, T), KLM)
        self.assertAlmostEqual(r["problem"], (2 * 0.1 + 3 * 0.1) / 2 + 0.05 + 2 / 100)

    def test_walk_lesson_review(self):
        r = item_row("q", it(S), KLM)
        problem = 2 * 0.1 + 0.05 + 0.02
        walk = problem + 5 / 100                           # the worked example: each step's reason, read once
        self.assertAlmostEqual(r["walk"], walk)
        self.assertAlmostEqual(r["lesson"], walk + 3 * problem)
        self.assertAlmostEqual(r["review"], problem + 0.1 * walk)

    def test_refusals(self):
        with self.assertRaises(DurationsError):
            item_row("q", it([(step("copy"), [])]), KLM)                             # no drop
        with self.assertRaises(DurationsError):
            table({"items": {"p": it(S)}}, {"klm": {"drag": 0.1, "done": 0.05}})     # no reading speed

    def test_minutes_into_the_dag(self):
        tab = table({"items": {"p": it(S), "g": it(T)}}, {"klm": KLM})
        dag = {"nodes": [{"id": "p"}, {"id": "x", "gate": ["p", "g"]}, {"id": "none", "minutes": {"lesson": 1, "review": 1}}]}
        self.assertEqual(write_minutes(dag, tab), ["none"])
        p, g = tab["items"]["p"], tab["items"]["g"]
        self.assertEqual(dag["nodes"][0]["minutes"], {"lesson": p["lesson"], "review": p["review"]})
        self.assertAlmostEqual(dag["nodes"][1]["minutes"]["lesson"], (p["lesson"] + g["lesson"]) / 2)
        self.assertNotIn("minutes", dag["nodes"][2])
        self.assertIsNone(node_minutes(["p", "missing"], tab))

    def test_par(self):
        self.assertEqual(item_par(it(S), KLM), {"read": 0.02, "drop": 0.1})


if __name__ == "__main__":
    unittest.main()
