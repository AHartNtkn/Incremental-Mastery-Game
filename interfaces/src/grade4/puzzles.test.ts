// Grade 4's puzzles run on the shared components: any valid route is a solution and is scored by what it made.
import { describe, expect, it } from "vitest";
import { PUZZLES } from "./puzzles";
import { CATALOG, RULES } from "./index";
import { Session } from "../engine/session";
import { puzzleItem, scoresOf } from "../engine/puzzle";
// per puzzle, a solution no stored worked solution takes, off the curated front, written by the subject's
// teacher (content/grade4/procedure/tools/puzzles.py, the puzzles stage) for this test
import routes from "./puzzles.test.routes.json";

type Step = { id: string; rule: string; inputs: string[]; result: unknown };
const stored = import.meta.glob<{ id: string; givens: Record<string, number>; traces: { steps: Step[] }[]; curated: number[][] }>(
  "../../../content/grade4/procedure/puzzles/*.json", { eager: true, import: "default" });

/** Commit a worked solution's steps as acts on the carriers the earlier ones made. */
function play(id: string, steps: Step[]) {
  const p = PUZZLES[id];
  const s = new Session(CATALOG, puzzleItem(p, p.moves), "play");
  const at = new Map<string, string>();
  for (const st of steps) {
    const ids = st.inputs.map((r) => { const m = /^step:([^#]+)(#\d+)?$/.exec(r); return m ? at.get(m[1])! + (m[2] ?? "") : r; });
    // a step with no component (a value taken as it is) is no act: its result is its input's carrier
    if (!p.moves.includes(st.rule)) { at.set(st.id, ids[0]); continue; }
    const acts = s.state.acts.length;
    expect(s.commit({ kind: st.rule, args: [`@${JSON.stringify(ids)}`, JSON.stringify(st.result)] }).accepted, `${id} ${st.id} ${st.rule}`).toBe(true);
    at.set(st.id, `act:${acts}`);
  }
  return s;
}

const recs = Object.values(stored).filter((r) => "traces" in r);
describe.skipIf(!RULES)("grade 4 puzzles", () => {
  it("every stored puzzle is posed", () => {
    expect(recs.length).toBeGreaterThan(0);
    expect(Object.keys(PUZZLES).sort()).toEqual(recs.map((r) => r.id).sort());
  });
  // a puzzle whose worked solutions use step types that are no longer skills is not posed; the test above names it
  for (const rec of recs.filter((r) => PUZZLES[r.id])) {
    const p = PUZZLES[rec.id];
    it(`${rec.id}: the intended solution solves it at the curated best`, () => {
      const s = play(rec.id, rec.traces[0].steps);
      expect(p.solved(s.state).ok).toBe(true);
      expect(scoresOf(p, s.state, s.moves)).toEqual(rec.curated[0]);
    });
    it(`${rec.id}: a route no trace stores solves it, scored by what it made`, () => {
      const r = (routes as Record<string, { scores: number[]; steps: Step[] }>)[rec.id];
      const s = play(rec.id, r.steps);
      expect(s.state.acts.length).toBeGreaterThan(0);
      expect(p.solved(s.state).ok).toBe(true);
      expect(scoresOf(p, s.state, s.moves)).toEqual(r.scores);
    });
    it(`${rec.id}: the target is not a piece, and a card stated as the answer is no solution`, () => {
      const s = new Session(CATALOG, puzzleItem(p, p.moves), "play");
      expect(Object.keys(rec.givens).filter((k) => k !== "target").every((k) => p.display!(s.state).some((c) => c.id === `given:${k}`))).toBe(true);
      expect(p.display!(s.state).some((c) => c.id === "given:target")).toBe(false);
      s.commit({ kind: "ans.state", args: [`@${JSON.stringify(["given:c1"])}`, JSON.stringify(rec.givens.c1)] });
      expect(p.solved(s.state).ok).toBe(false);
    });
  }
});
