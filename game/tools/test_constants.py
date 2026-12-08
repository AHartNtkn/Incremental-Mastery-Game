"""Tests of game/tools/constants.py: its derivations reproduce the notes' stated values, and it refuses
bad inputs instead of writing. Run: python3 -m pytest game/tools/test_constants.py (or python3 -m unittest)."""
import importlib.util, json, pathlib, unittest
from fractions import Fraction as F

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("constants", HERE / "constants.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
V, _, _ = C.load_inputs()


class Derivations(unittest.TestCase):
    def test_fact_puts_recall_at_the_target_after_one_stability(self):
        fact, decay = float(C.fsrs_fact(V["DECAY"])), float(V["DECAY"])
        self.assertAlmostEqual((1 + fact) ** decay, 0.9, places=15)
        self.assertAlmostEqual(fact, 0.98035, places=4)

    def test_fsrs6_difficulty(self):
        # fsrs 6.3.4: D0(Again) = w4; D0(Easy) = w4 - e^(3 w5) + 1 < 1, clamped to 1; Good leaves D but for
        # w7's pull towards the unclamped D0(Easy); Hard raises it by w6 (10 - D) / 9 before that pull
        w = V["W"]
        self.assertAlmostEqual(C.fsrs_d0(w, 1), float(w[4]))
        self.assertEqual(C.fsrs_d0(w, 4), 1.0)
        raw = C.fsrs_d0(w, 4, clamp=False)
        self.assertAlmostEqual(C.fsrs_next_d(w, 5.0, 3), float(w[7]) * raw + (1 - float(w[7])) * 5.0)
        self.assertAlmostEqual(C.fsrs_next_d(w, 5.0, 2), float(w[7]) * raw + (1 - float(w[7])) * (5 + float(w[6]) * 5 / 9))

    def test_pool_problems_note_159(self):
        # note 159: a problem's answer, first rated Again (S = w0 = 0.212), falls below recall 1/2 after 19.2 days;
        # the densest schedule makes 14 posings before then (the next is on day 22.3)
        n = C.pool_problems(V["W"], 2, V["W"][15], C.FSRS_TARGET, C.lesson_posings(3, 2), V["REMEMBER_BOUND"],
                            C.fsrs_fact(V["DECAY"]), V["DECAY"], V["POOL_HORIZON_DAYS"])
        self.assertEqual(n, 14)

    def test_note_42(self):
        self.assertEqual(C.max_scored(2), 3)

    def test_lesson_posings(self):
        # worked example, then wrong, wrong, right practice and two scored, or wrong, right and three scored
        self.assertEqual(C.lesson_posings(3, 2), 6)

    def test_upper_bounds_round_up(self):
        for x in [F(1, 3), F("0.0000668358674414824224825"), F("4359.86260572050134195933"), F(5, 2)]:
            self.assertGreaterEqual(F(float(C.ts_upper(x))), x)
            self.assertLess(float(C.ts_upper(x)) - float(x), 1e-12 * max(1, float(x)))

    def test_ts_writes_exact_values(self):
        self.assertEqual(C.ts(F(1, 180)), "1 / 180")
        self.assertEqual(C.ts(F(48, 25)), "1.92")
        self.assertEqual(C.ts(F(-1, 2)), "-0.5")
        self.assertEqual(C.ts(F(3650)), "3650")


class Refusals(unittest.TestCase):
    def setUp(self):
        self.saved = C.INPUTS
        self.tmp = HERE / "_test_inputs.json"
        C.INPUTS = self.tmp

    def tearDown(self):
        C.INPUTS = self.saved
        self.tmp.unlink(missing_ok=True)

    def load(self, spec):
        self.tmp.write_text(json.dumps(spec))
        return C.load_inputs()

    def test_unresolved_source(self):
        with self.assertRaises(C.Refuse):
            self.load({"sourced": [{"name": "X", "value": 1, "source": "no/such/file", "why": "w"}]})

    def test_provisional_needs_an_open_note(self):
        with self.assertRaises(C.Refuse):
            self.load({"provisional": [{"name": "X", "value": 1, "source": "game/README.md", "why": "w"}]})
        with self.assertRaises(C.Refuse):
            self.load({"provisional": [{"name": "X", "value": 1, "open": "docs/theory/999-none.md", "source": "game/README.md", "why": "w"}]})

    def test_sourced_names_no_open_note(self):
        with self.assertRaises(C.Refuse):
            self.load({"sourced": [{"name": "X", "value": 1, "open": "docs/theory/161-coin-prices-without-a-reference-player.md", "source": "game/README.md", "why": "w"}]})

    def test_duplicate(self):
        e = {"name": "X", "value": 1, "source": "game/README.md", "why": "w"}
        with self.assertRaises(C.Refuse):
            self.load({"sourced": [e, e]})

    def test_the_stored_inputs_load(self):
        C.INPUTS = self.saved
        v, kind, _ = C.load_inputs()
        self.assertEqual(kind["DESIRED_RETENTION"], "sourced")
        self.assertEqual(v["DESIRED_RETENTION"], F(9, 10))


if __name__ == "__main__":
    unittest.main()


class Literals(unittest.TestCase):
    """game/tools/literals.py: the gate refuses a number typed into a core module."""
    def setUp(self):
        spec = importlib.util.spec_from_file_location("literals", HERE / "literals.py")
        self.L = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.L)

    def test_comments_and_strings_are_not_code(self):
        src = 'const a = 0; // 42\n/* 7 */ const s = "9" + `x ${3} y 5`;'
        self.assertEqual(sorted(self.L.NUM.findall(self.L.code_only(src))), ["0", "3"])

    def test_refuses_unlisted_and_excess(self):
        allow = [{"file": "*", "literal": "0", "count": None, "reason": "r"},
                 {"file": "a.ts", "literal": "4", "count": 1, "reason": "r"}]
        self.assertEqual(self.L.problems({"a.ts": {"0": 9, "4": 1}}, allow), [])
        self.assertTrue(self.L.problems({"a.ts": {"4": 2}}, allow))
        self.assertTrue(self.L.problems({"a.ts": {"4": 1, "42": 1}}, allow))

    def test_refuses_stale_or_unexplained_entries(self):
        self.assertTrue(self.L.problems({"a.ts": {}}, [{"file": "a.ts", "literal": "4", "count": 1, "reason": "r"}]))
        self.assertTrue(self.L.problems({}, [{"file": "*", "literal": "0", "count": None, "reason": ""}]))

    def test_the_core_modules_pass(self):
        self.assertEqual(self.L.problems(self.L.found(), json.loads(self.L.ALLOW.read_text())["allow"]), [])
