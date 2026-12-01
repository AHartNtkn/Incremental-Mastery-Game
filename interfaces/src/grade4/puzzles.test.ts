// Grade 4's puzzles run on the shared components: any valid route is a solution and is scored by what it made.
import { describe, expect, it } from "vitest";
import { PUZZLES } from "./puzzles";
import { CATALOG, RULES } from "./index";
import { Session } from "../engine/session";
import { puzzleItem, scoresOf } from "../engine/puzzle";
import stored from "../../../content/grade4/procedure/puzzles/share.json";
// a solution no stored worked solution takes (the cards 7, 8, 2, 4 shared by 6), written by the subject's
// teacher (content/grade4/procedure/tools/puzzles.py Share.solve) for this test
import other from "./puzzles.test.route.json";

type Step = { id: string; rule: string; inputs: string[]; result: unknown };
const p = PUZZLES.share;
const item = puzzleItem(p, p.moves);
/** Commit a worked solution's steps as acts on the carriers the earlier ones made. */
function play(steps: Step[]) {
  const s = new Session(CATALOG, item, "play");
  const at = new Map<string, string>();
  for (const st of steps) {
    const ids = st.inputs.map((r) => { const m = /^step:([^#]+)(#\d+)?$/.exec(r); return m ? at.get(m[1])! + (m[2] ?? "") : r; });
    const done = Object.keys(s.state.done), acts = s.state.acts.length;
    expect(s.commit({ kind: st.rule, args: [`@${JSON.stringify(ids)}`, JSON.stringify(st.result)] }).accepted).toBe(true);
    const made = Object.keys(s.state.done).find((k) => !done.includes(k));
    at.set(st.id, made ? `product:${made}` : `act:${acts}`);
  }
  return s;
}

describe.skipIf(!RULES)("grade 4 puzzle: share it out", () => {
  it("the intended solution solves it at the curated best", () => {
    const s = play(stored.traces[0].steps as Step[]);
    expect(p.solved(s.state).ok).toBe(true);
    expect(scoresOf(p, s.state, s.moves)).toEqual(stored.curated[0]);
  });
  it("a route no trace stores solves it, scored by what it made", () => {
    const s = play(other.steps as Step[]);
    expect(s.state.acts.length).toBeGreaterThan(0);
    expect(p.solved(s.state).ok).toBe(true);
    expect(scoresOf(p, s.state, s.moves)).toEqual(other.scores);
  });
  it("an answer stated without dividing is no solution", () => {
    const s = new Session(CATALOG, item, "play");
    s.commit({ kind: "ans.state", args: [`@${JSON.stringify(["given:target", "given:c6"])}`, JSON.stringify([stored.givens.target, stored.givens.c6])] });
    expect(p.solved(s.state).ok).toBe(false);
  });
});
