"""Standard durations (note 44; note 67 §4; review 2 of durations): each skill item's shortest and typical
correct runs in each mode (lesson, test, guided walk), counted in drops of each problem's replay on its
component (note 170), refusal of a problem that takes no drop, and the protocols composed over a node's pool."""
import pathlib, sys, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from durations import DurationsError, item_par, item_row, node_minutes, table, write_minutes  # noqa: E402

BOX = {"commit:drag": [0.1, 0.5], "sentences": [0.05, 0.2], "done": [0.0, 0.0]}


def step(rule, reason=""):
    return {"id": rule, "rule": rule, "inputs": [], "result": 0, "reason": reason}


def it(*problems, prompt="Find it."):
    """`problems`: each a list of (step, drops) pairs; drops is the step's replay entry."""
    return {"prompt": prompt,
            "problems": [{"givens": {}, "steps": [st for st, _ in p], "answer": f"step:{p[-1][0]['id']}"} for p in problems],
            "scripts": [[e for _, e in p] for p in problems]}


S = [(step("n", "G."), [0]), (step("copy"), []), (step("n"), [3])]     # copy: a base step with no drop
T = [(step("c"), [1, 2]), (step("c"), [0])]                           # a call, then its step; three drops


class Durations(unittest.TestCase):
    def test_shortest_and_typical(self):
        r = item_row("q", it(S), BOX)
        self.assertAlmostEqual(r["shortest"]["lesson"], 0.1 + 0.1 + 0.05)
        self.assertAlmostEqual(r["typical"]["lesson"], 0.5 + 0.5 + 0.2)
        self.assertAlmostEqual(r["shortest"]["test_any"], 0.05)
        # the cheapest problem sets each run; a call's drop counts like any other
        r = item_row("q", it(T, S), BOX)
        self.assertAlmostEqual(r["shortest"]["test"], 0.1 + 0.1 + 0.05)
        self.assertAlmostEqual(r["typical"]["walk"], 3 * 0.5 + 0.2 * 1)

    def test_guided_walk(self):
        # the worked example: its drops, the prompt, and each step's reason as a goal and a direction line
        r = item_row("q", it(S), BOX)
        self.assertAlmostEqual(r["shortest"]["walk"], 0.2 + 0.05 * 3)
        self.assertAlmostEqual(r["typical"]["walk"], 1.0 + 0.2 * 3)

    def test_refusals(self):
        for bad, box in ((it([(step("copy"), [])]), BOX),                                    # no drop
                         (it(S), {k: v for k, v in BOX.items() if k != "done"})):            # no Done range
            with self.assertRaises(DurationsError):
                item_row("q", bad, box)

    def test_done(self):
        box = dict(BOX, done=[0.1, 0.3])
        a, b = item_row("q", it(S), BOX), item_row("q", it(S), box)
        self.assertAlmostEqual(b["typical"]["lesson"] - a["typical"]["lesson"], 0.3)
        self.assertAlmostEqual(b["shortest"]["test_any"] - a["shortest"]["test_any"], 0.1)

    def test_lesson_and_review(self):
        tab = table({"items": {"p": it(S)}}, {"box": BOX, "speed": [1, 2]})
        m = node_minutes(["p"], tab)
        self.assertAlmostEqual(m["lesson"]["L"], 0.35 + 0.25 + 2 * 0.25)
        # decision 2026-12-01 "Lessons are priced at a careful correct run": the typical run at the slow speed 2
        t = item_row("p", it(S), BOX)["typical"]
        self.assertAlmostEqual(m["lesson"]["tau"], 2 * (t["walk"] + t["lesson"] + 2 * t["test"]))
        self.assertAlmostEqual(m["lesson"]["H"], m["lesson"]["tau"] + 2 * t["walk"])   # a miss adds "Show me how"
        self.assertAlmostEqual(m["review"]["L"], 0.05)
        self.assertAlmostEqual(m["review"]["tau"], 2 * (t["test"] + t["walk"]))
        self.assertIsNone(node_minutes(["p", "missing"], tab))

    def test_minutes_into_the_dag(self):
        # each node's pool is its listed gate items, or else the item under its own id; τ of lesson and review
        tab = table({"items": {"p": it(S), "g": it(S, T)}}, {"box": BOX, "speed": [1, 2]})
        dag = {"nodes": [{"id": "p"}, {"id": "x", "gate": ["g"]}, {"id": "none", "minutes": {"lesson": 1, "review": 1}}]}
        self.assertEqual(write_minutes(dag, tab), ["none"])
        m = node_minutes(["p"], tab)
        self.assertEqual(dag["nodes"][0]["minutes"], {"lesson": m["lesson"]["tau"], "review": m["review"]["tau"]})
        self.assertEqual(dag["nodes"][1]["minutes"]["lesson"], node_minutes(["g"], tab)["lesson"]["tau"])
        self.assertNotIn("minutes", dag["nodes"][2])      # no item: stale minutes are dropped

    def test_zero_time_rejected(self):
        tab = table({"items": {"p": it([(step("n"), [0])], prompt="")}},
                    {"box": {"commit:drag": [0, 1], "sentences": [0, 1], "done": [0, 1]}, "speed": [1, 1]})
        with self.assertRaises(DurationsError):
            node_minutes(["p"], tab)

    def test_par(self):
        # one standard drop per step that takes one; a base step with no drop has no par
        p = item_par(it(S, T), {"commit:drag": 0.1, "sentences": 0.05})
        self.assertEqual(p, {"read": 0.05, "commit": {"c": 0.1, "n": 0.1}})


if __name__ == "__main__":
    unittest.main()
