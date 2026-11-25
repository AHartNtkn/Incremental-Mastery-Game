// The annotated-solution guide (brainstorm 07 §8). It never plays a move: it
// has no access to any spec's apply. It shows the goal at the step's onset and
// the direction only after a delay; before the reveal, a refused move gets
// the goal again, never the direction. A commit before the reveal is unaided.
// Moves are compared by the spec's canonical key, so an equivalent move
// (premises in another order) is accepted. Undo steps the guide back.

import type { Move, ScriptStep } from "./types";

export const sameMove = (a: Move, b: Move) =>
  a.kind === b.kind && a.args.length === b.args.length && a.args.every((x, i) => String(x) === String(b.args[i]));

/** Key of a move in the current state; supplied by the session (never apply). */
export type KeyOf = (m: Move) => string;

export class Guide {
  step = 0;
  private onset: number;
  /** When the current step's direction became visible (Infinity until then). */
  private revealedAt = Infinity;
  /** The why of the last step the player completed, shown after the commit. */
  lastWhy?: string;
  constructor(readonly script: ScriptStep[], readonly delayMs: number, start: number) {
    this.onset = start;
  }
  get done(): boolean {
    return this.step >= this.script.length;
  }
  private revealed(t: number): boolean {
    const s = this.script[this.step];
    if (!s || !s.instructional) return false;
    if (t >= this.onset + this.delayMs) this.revealedAt = Math.min(this.revealedAt, this.onset + this.delayMs);
    return this.revealedAt <= t;
  }
  /** What the guide shows at time t: the goal always, the direction only once revealed. */
  view(t: number): { goal?: string; direction?: string; why?: string; step: number } {
    const s = this.script[this.step];
    if (!s) return { step: this.step, why: this.lastWhy };
    return { step: this.step, goal: s.goal, direction: this.revealed(t) ? s.direction : undefined, why: this.lastWhy };
  }
  judge(m: Move, t: number, keyOf: KeyOf): { matches: boolean; message?: string; record: { step: number; revealAt: number; directed: boolean } } {
    const s = this.script[this.step];
    const shown = this.revealed(t);
    const record = { step: this.step, revealAt: Math.min(this.revealedAt, this.onset + this.delayMs), directed: !!s && shown };
    if (!s) return { matches: false, message: "The guide is finished.", record };
    if (m.kind === s.move.kind && keyOf(m) === keyOf(s.move)) return { matches: true, record };
    return { matches: false, message: `Not this one. ${s.goal ?? ""}${shown && s.direction ? ` ${s.direction}` : ""}`.trim(), record };
  }
  /** Called by the session after the player's matching commit was applied. */
  advance(t: number): void {
    this.lastWhy = this.script[this.step]?.why;
    this.step++;
    this.onset = t;
    this.revealedAt = Infinity;
  }
  /** Called by the session when the player undoes a guided step. */
  back(t: number): void {
    if (this.step > 0) this.step--;
    this.onset = t;
    this.revealedAt = Infinity;
    this.lastWhy = undefined;
  }
}
