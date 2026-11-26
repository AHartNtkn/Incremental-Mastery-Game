"""Tests of game/tools/constants.py: its derivations reproduce the notes' stated values, and it refuses
bad inputs instead of writing. Run: python3 -m pytest game/tools/test_constants.py (or python3 -m unittest)."""
import importlib.util, json, pathlib, unittest
from fractions import Fraction as F

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("constants", HERE / "constants.py")
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
W = [F(str(x)) for x in [0.4872, 1.4003, 3.7145, 13.8206, 5.1618, 1.2298, 0.8975, 0.031, 1.6474, 0.1367, 1.0461,
                         2.1072, 0.0793, 0.3246, 1.587]]
GAME_LINE = "game ['0.0054752', '0.0073852', '0.0084677', '0.0092229', '0.0098176']\n"


class Derivations(unittest.TestCase):
    def test_target_is_exact(self):
        self.assertEqual(C.fsrs_target(F(19, 81), F(-1, 2)), F(9, 10))

    def test_target_refuses_irrational(self):
        with self.assertRaises(C.Refuse):
            C.fsrs_target(F(1, 3), F(-1, 2))

    def test_note_42(self):
        self.assertEqual(C.release_threshold([F(9), F(1)]), F(9, 10))
        self.assertEqual(C.max_scored(2), 3)

    def test_note_49_day_log_bound(self):
        # note 49: 'the 22 stage lengths sum to 8935', product below 2^48, so 2^-24 per unit
        self.assertEqual(C.hold_block(W, F(19, 81), F(5), F(3650), F(1, 1000), F(5), F(1, 4))[:2], (8935, 24))

    def test_day_log_values_must_be_the_certified_ones(self):
        cert = C.certified_day_log((C.ROOT / C.CERT_SCRIPT).read_text())
        self.assertEqual((cert["floor"], cert["cap"], cert["block"], cert["exponent"]), (F(1, 1000), 3650, 8935, 48))
        block, bits, stages = C.hold_block(W, F(19, 81), F(5), F(3650), F(1, 1000), F(5), F(1, 4))
        C.matches_certificate(cert, F(1, 1000), F(3650), block, bits, stages)
        other = C.hold_block(W, F(19, 81), F(5), F(3650), F(1, 2000), F(5), F(1, 4))   # the review's experiment
        with self.assertRaises(C.Refuse):
            C.matches_certificate(cert, F(1, 2000), F(3650), *other)
        with self.assertRaises(C.Refuse):
            C.matches_certificate(cert, F(1, 1000), F(3650), block, bits - 1, stages)

    def test_certificate_reader_refuses_another_shape(self):
        with self.assertRaises(C.Refuse):
            C.certified_day_log("def verify_game_exponent():\n    assert True\n")

    def test_sourced_values_are_read_not_copied(self):
        self.assertEqual(C.read_module_value("sim/mastery_sim.py", "FACT"), F(19, 81))
        self.assertEqual(C.read_module_value("sim/mastery_sim.py", "W")[2], F("3.7145"))
        with self.assertRaises(C.Refuse):
            C.read_module_value("sim/mastery_sim.py", "NO_SUCH_NAME")

    def test_day_log_bound_refuses_false_bounds(self):
        with self.assertRaises(C.Refuse):
            C.hold_block(W, F(19, 81), F(5), F(3650), F(1, 1000), F(6), F(1, 4))   # e^1.6474 < 6
        with self.assertRaises(C.Refuse):
            C.hold_block(W, F(19, 81), F(5), F(3650), F(1, 1000), F(5), F(1, 3))   # 3650^-0.1367 < 1/3

    def test_rotation(self):
        self.assertEqual(C.rotate_certificate("C2 [...]\n" + GAME_LINE, F(1, 100)), 6)
        with self.assertRaises(C.Refuse):
            C.rotate_certificate(GAME_LINE, F(1, 200))      # a certified value exceeds the bound
        with self.assertRaises(C.Refuse):
            C.rotate_certificate("no line\n", F(1, 100))

    def test_prefix_bounds_read_the_certified_line(self):
        line = ("game prefix capped-frame cost <= 0.0000668358674414824 mean frames <= 4359.8626 "
                "initial potentials (floor, lesson) <= 9.7742 1.7629\n")
        b = C.prefix_bounds("other\n" + line)
        self.assertEqual(b["PREFIX_FRAME_COST"], F("0.0000668358674414824"))
        self.assertEqual(b["PREFIX_MEAN_FRAMES"], F("4359.8626"))
        self.assertEqual((b["PREFIX_V_FLOOR"], b["PREFIX_V_LESSON"]), (F("9.7742"), F("1.7629")))
        for bad in ["", line + line, line.replace("9.7742", "-9.7742")]:
            with self.assertRaises(C.Refuse):
                C.prefix_bounds(bad)

    def test_upper_bounds_round_up(self):
        for x in [F(1, 3), F("0.0000668358674414824224825"), F("4359.86260572050134195933"), F(5, 2)]:
            self.assertGreaterEqual(F(float(C.ts_upper(x))), x)
            self.assertLess(float(C.ts_upper(x)) - float(x), 1e-12 * max(1, float(x)))

    def test_coin_ladder_admissible(self):
        C.coin_ladder_admissible(F(1, 2), F(2), F(9, 10), F(1, 10))  # note 82's example: b_c/b_G <= 0.193
        C.coin_ladder_admissible(F(1, 2), F(2), F(9, 10), F(19, 100))
        for bad in [(F(1), F(2), F(9, 10), F(1, 10)), (F(-1, 2), F(2), F(9, 10), F(1, 10)),
                    (F(1, 2), F(2), F(9, 10), F(1, 5)), (F(1, 2), F(1), F(9, 10), F(0))]:
            with self.assertRaises(C.Refuse):
                C.coin_ladder_admissible(*bad)

    def test_coin_goal_base(self):
        import math
        g = C.coin_goal_base(F(2), F(240), F(1, 2), F("3.7145"))
        self.assertAlmostEqual(float(g), 2 / 24 * math.sqrt(240) * math.log(4.7145), places=12)
        self.assertEqual(C.ts(g), repr(float(g)))
        with self.assertRaises(C.Refuse):
            C.coin_goal_base(F(0), F(240), F(1, 2), F("3.7145"))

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

    def test_provisional_needs_a_readme_choice(self):
        with self.assertRaises(C.Refuse):
            self.load({"provisional": [{"name": "X", "value": 1, "source": "game/README.md", "why": "w"}]})
        with self.assertRaises(C.Refuse):
            self.load({"provisional": [{"name": "X", "value": 1, "readme_choice": 999, "source": "game/README.md", "why": "w"}]})

    def test_sourced_cannot_claim_a_readme_choice(self):
        with self.assertRaises(C.Refuse):
            self.load({"sourced": [{"name": "X", "value": 1, "readme_choice": 5, "source": "game/README.md", "why": "w"}]})

    def test_duplicate(self):
        e = {"name": "X", "value": 1, "source": "game/README.md", "why": "w"}
        with self.assertRaises(C.Refuse):
            self.load({"sourced": [e, e]})

    def test_the_stored_inputs_load(self):
        C.INPUTS = self.saved
        v, kind, _ = C.load_inputs()
        self.assertEqual(kind["DELTA"], "provisional")
        self.assertEqual(v["DELTA"], F(1, 180))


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
