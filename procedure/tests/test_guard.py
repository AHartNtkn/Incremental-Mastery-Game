"""procedure/guard.provenance_findings counts only the stages before the one being run (PIPELINE_STAGE,
set by pipeline.py run): a stage cannot require itself to be current (dag-builder, note 67 §6)."""
import os, pathlib, sys, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import guard, verify  # noqa: E402

SUBJ = verify.ROOT / "content" / "grade4"


class GuardTest(unittest.TestCase):
    def findings(self, stage=None):
        old = os.environ.pop("PIPELINE_STAGE", None)
        try:
            if stage:
                os.environ["PIPELINE_STAGE"] = stage
            return guard.provenance_findings(SUBJ)
        finally:
            os.environ.pop("PIPELINE_STAGE", None)
            if old is not None:
                os.environ["PIPELINE_STAGE"] = old

    def test_only_earlier_stages_count(self):
        ids = [s["id"] for s in verify.pipeline("grade4")[1]["stages"]]
        last = ids[-1]
        mine = [f for f in self.findings(last) if f"stage {last} " in f]
        self.assertEqual(mine, [])
        for later in ids[ids.index("trace") + 1:]:
            self.assertFalse(any(f"stage {later} " in f for f in self.findings("trace")))


if __name__ == "__main__":
    unittest.main()
