// The annotated-solution guide (brainstorm 07 §8). It never plays a move: it
// has no access to any spec's apply. It shows the goal at the step's onset,
// the direction after a delay, and judges whether the player's own commit is
// the directed one. A commit before the reveal is unaided.

import type { Move, ScriptStep } from "./types";

export const sameMove = (a: Move, b: Move) =>
  a.kind === b.kind && a.args.length === b.args.length && a.args.every((x, i) => String(x) === String(b.args[i]));

export class Guide<S> {
  step = 0;
  private onset: number;
  constructor(readonly script: ScriptStep[], readonly delayMs: number, start: number) {
    this.onset = start;
  }
  get done(): boolean {
    return this.step >= this.script.length;
  }
  /** What the guide shows at time t: the goal always, the direction only after the delay. */
  view(t: number): { goal?: string; direction?: string; step: number } {
    const s = this.script[this.step];
    if (!s) return { step: this.step };
    const revealed = !s.instructional ? false : t >= this.onset + this.delayMs;
    return { step: this.step, goal: s.goal, direction: revealed ? s.direction : undefined };
  }
  judge(m: Move, t: number): { matches: boolean; message?: string; record: { step: number; revealAt: number; directed: boolean } } {
    const s = this.script[this.step];
    const revealAt = this.onset + this.delayMs;
    const record = { step: this.step, revealAt, directed: !!s && s.instructional && t >= revealAt };
    if (!s) return { matches: false, message: "The guide is finished.", record };
    if (sameMove(m, s.move)) return { matches: true, record };
    return { matches: false, message: `Not this one. ${s.goal ?? ""} ${s.direction ?? ""}`.trim(), record };
  }
  /** Called by the session after the player's matching commit was applied. */
  advance(t: number): void {
    this.step++;
    this.onset = t;
  }
}
