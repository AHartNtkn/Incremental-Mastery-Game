// A session runs one item in one mode. The mode changes only what happens
// after a commit (decision 2026-11-24 "Interfaces never perform a step that
// is a skill", Consequences: "differing only in feedback after a move";
// theory/110 2.5): lessons refuse a wrong commit with the
// reason, tests keep it, guides accept only the directed move. What is
// offered and what a move computes never depend on the mode (G2). A puzzle
// (puzzle.ts) runs in play mode: every offered move is kept and nothing is
// graded, since puzzle play is not study (note 76 Prop. 8 condition 2).

import type { Frame, Item, LogEntry, Move, MoveSpec, ScriptStep, SkillModule, UnitId, Verdict } from "./types";
import { Guide } from "./guide";
import { annotated } from "./annotate";

export type Mode = "lesson" | "test" | "guide" | "play";

export class Catalog<S> {
  readonly modules = new Map<UnitId, SkillModule<S>>();
  readonly specs = new Map<string, MoveSpec<S>>();
  /** `audit` reads what a commit actually changed (kit-declared, used by G3); it never decides anything. */
  constructor(readonly base: SkillModule<S>[], readonly skills: SkillModule<S>[], readonly audit?: (before: S, after: S) => { kind: string; unit?: UnitId }[]) {
    for (const m of [...base, ...skills]) {
      if (this.modules.has(m.unit)) throw new Error(`two modules own ${m.unit}`);
      this.modules.set(m.unit, m);
      for (const s of m.moves) {
        if (this.specs.has(s.kind)) throw new Error(`move kind ${s.kind} declared twice`);
        if (s.unit !== m.unit) throw new Error(`${s.kind} declared in ${m.unit} but owned by ${s.unit}`);
        this.specs.set(s.kind, s);
      }
    }
  }
  /** Specs visible under a palette: base units unless masked ("-unit", a palette mask, theory/37 Q3),
   *  skill units if listed. */
  visible(palette: UnitId[]): MoveSpec<S>[] {
    const allow = new Set(palette);
    return [...this.specs.values()].filter((s) => (this.base.some((b) => b.unit === s.unit) && !allow.has(`-${s.unit}`)) || allow.has(s.unit));
  }
  /** The units on a menu at state s: visible specs of that menu with at least one offer. */
  menuAt(palette: UnitId[], menu: string, s: S): UnitId[] {
    return [...new Set(this.visible(palette).filter((x) => x.menu === menu && x.offers(s).length > 0).map((x) => x.unit))].sort();
  }
  /** Decision events a commit of spec grades at s (empty if no menu or a single option): one choice,
   *  keyed by the picked unit and the menu class. Not picking the other cards is not graded: those can
   *  be rejected by complement (note 15 §7.15 item 5, revised). A negative judgment is a unit only
   *  where the interface asks for it as its own commit. */
  decisions(palette: UnitId[], spec: MoveSpec<S>, s: S): string[] {
    const opts = spec.menu ? this.menuAt(palette, spec.menu, s) : [];
    // A pick is graded only where another option on the menu concludes the same kind of statement:
    // otherwise the caption alone names the card, and no discrimination is made (review of authored batch C).
    const rival = !spec.concludes || this.visible(palette).some((x) => x.menu === spec.menu && x.unit !== spec.unit && x.concludes === spec.concludes && x.offers(s).length > 0);
    const rec = spec.recognition?.(s);
    return [...(opts.length < 2 || !rival ? [] : [`choose[${spec.unit}|${opts.join(",")}]`]), ...(rec ? [rec.unit] : [])];
  }
  spec(kind: string): MoveSpec<S> {
    const s = this.specs.get(kind);
    if (!s) throw new Error(`unknown move ${kind}`);
    return s;
  }
}

export type CommitResult = { accepted: boolean; verdict: Verdict; explanation?: string };

/** Refusals allowed at one commit site of a lesson or guided session before the next ends the item:
 *  three tries per site (theory/68 §5). The item then fails and the lesson is rescheduled for a later
 *  day, as note 42 Q3 ("a fail stops the lesson and reschedules it") and Math Academy do, rather than
 *  letting the player retry without end (decision 2026-12-01 "A lesson ends after three tries at a
 *  step and waits for a later day"). The session holds it, so it binds every item it runs. */
export const REFUSED_PER_SITE = 2;

/** Where the budget is enforced at commit: nowhere. The cap on kept commits is read at submission, where
 *  in a scored item it is the scoring rule that a wasted commit fails the item. Undo is free in every
 *  mode (Anthony, 2026-11-24: moves undone are recorded as evidence, not refused). */
export const KEPT_AT_COMMIT: Record<Mode, boolean> = { lesson: false, guide: false, test: false, play: false };

export class Session<S> {
  state: S;
  readonly log: LogEntry[] = [];
  readonly frames: Frame[] = [];
  private history: S[] = [];
  /** Whether a wrong commit is kept in the current state (test mode), parallel to history. */
  private afterWrong = false;
  private afterWrongHistory: boolean[] = [];
  private frameStack: number[] = [0];
  private lastOnset: number;
  readonly guide?: Guide;
  /** Set once a test is submitted: a test has exactly one submission (theory/110 3e). */
  submitted?: Verdict;
  /** Commits refused so far (lesson and guide modes). */
  refused = 0;
  /** Refusals so far at each commit site (theory/68 §5). */
  refusedAt = new Map<string, number>();
  /** Commits accepted so far, kept or later undone: what the budget counts (theory/110 rule 3). */
  accepted = 0;
  /** Undos made so far. */
  undos = 0;
  /** The kept commits, in order: what a puzzle's metrics read (puzzle.ts). */
  private keptMoves: Move[] = [];
  /** Whether a kept commit or an undo was made since the last failed submission (theory/110 rule 6). */
  private actSinceFail = true;

  /** The item as posed: at the session's seed's instance where the item has them (Item.at). */
  readonly item: Item<S>;

  constructor(
    readonly catalog: Catalog<S>,
    item: Item<S>,
    readonly mode: Mode,
    readonly clock: () => number = () => Date.now(),
    seed = 0,
    guideDelayMs = 4000,
    /** A guided correction (note 25 C5, correction.ts): the player's own sound commits to restore, and the
     *  script the guide directs from there. Restored commits are not this session's moves and cannot be undone. */
    resume?: { restore: Move[]; script: ScriptStep[] },
  ) {
    // the item posed on the seed's stored instance, where its family has them (Item.at)
    this.item = seed && item.at ? item.at(seed) : item;
    item = this.item;
    // every lesson and guided session is bounded at each commit site (theory/68 §5; note 44 item 4):
    // an item that cannot name the site a move tries cannot be run there
    // an item's budget is finite (theory/110 rule 4; note 44 item 4)
    if (mode !== "play" && (!Number.isInteger(item.budget) || item.budget < 1)) throw new Error(`${item.id}: the item's budget is ${item.budget}; it must be a whole number of commits (theory/110 rule 4)`);
    if ((mode === "lesson" || mode === "guide") && !item.site) throw new Error(`${item.id}: a ${mode} needs the item's commit site for each move (theory/68 §5)`);
    this.state = item.givens(seed);
    if (resume && mode !== "guide") throw new Error(`${item.id}: only a guide resumes from a restored state (note 25 C5)`);
    for (const m of resume?.restore ?? []) this.state = catalog.spec(m.kind).apply(this.state, m).state;
    this.lastOnset = clock();
    if (mode === "guide") this.guide = new Guide(resume?.script ?? annotated(catalog, item, seed), guideDelayMs, this.lastOnset);
  }

  get frame(): number {
    return this.frameStack[this.frameStack.length - 1];
  }

  /** Kept moves: the commits standing in the current state. */
  get kept(): number {
    return this.history.length;
  }

  /** The kept commits, in the order made. */
  get moves(): Move[] {
    return [...this.keptMoves];
  }

  /** The specs this item offers: its palette's, narrowed to its move kinds where it declares them (a puzzle). */
  private specs(): MoveSpec<S>[] {
    const all = this.catalog.visible(this.item.palette);
    const kinds = this.item.moves && new Set(this.item.moves);
    return kinds ? all.filter((s) => kinds.has(s.kind)) : all;
  }

  /** Why no commit is offered, or undefined while one is (theory/110 rules 3 and 5; F1: no act, a reason). */
  get closed(): string | undefined {
    if (this.submitted) return this.mode === "test" ? "This test has been submitted." : "This item has ended.";
    if (this.guide?.done) return "The walk is done. Press Done.";
    if (KEPT_AT_COMMIT[this.mode] && this.accepted >= this.item.budget) return `All ${this.item.budget} moves are used. Press Done.`;
    return undefined;
  }

  offers(): Move[] {
    if (this.closed) return [];
    return this.specs().flatMap((s) => s.offers(this.state));
  }

  /** Whether an undo is offered: whenever a kept commit stands and the item is not submitted. */
  canUndo(): boolean {
    return !this.submitted && this.history.length > 0;
  }

  /** Whether Done is offered (theory/110 rule 6): in a guide once the walk is done, in a lesson only
   *  after a kept commit or an undo since the last failed submission, in a test until it is submitted. */
  doneOffered(): boolean {
    if (this.submitted) return false;
    if (this.guide) return this.guide.done;
    return this.mode === "lesson" || this.mode === "play" ? this.actSinceFail : true;
  }

  private keyOf = (m: Move) => {
    try {
      return this.catalog.spec(m.kind).key(this.state, m);
    } catch {
      return `invalid:${m.kind}(${m.args.join(",")})`;
    }
  };

  commit(m: Move, timing: { dragStart?: number } = {}): CommitResult {
    // no commit is offered here, and one made through a typed entry is refused with the reason and
    // nothing logged (theory/110 rules 1, 3 and 5: F1)
    const closed = this.closed;
    if (closed) return { accepted: false, verdict: { ok: false, error: "closed" }, explanation: closed };
    const spec = this.catalog.spec(m.kind);
    const now = this.clock();
    const offered = this.offers().length;
    const visible = this.specs().includes(spec);
    if (!visible || !spec.accepts(this.state, m)) throw new Error(`move not offered: ${m.kind}(${m.args.join(",")})`);
    const verdict = spec.verdict(this.state, m);
    const menu = spec.menu ? this.catalog.menuAt(this.item.palette, spec.menu, this.state) : undefined;
    const rec = spec.recognition?.(this.state), bindings = rec?.bindings, recognition = rec?.unit;
    const holes = spec.holes?.(this.state, m);
    let accepted = true;
    let explanation: string | undefined;
    let guideRec: LogEntry["guide"];
    if (this.guide) {
      const g = this.guide.judge(m, now, this.keyOf);
      guideRec = g.record;
      if (!g.matches) {
        accepted = false;
        explanation = g.message;
      }
    } else if (this.mode === "lesson" && !verdict.ok) {
      accepted = false;
      explanation = this.catalog.modules.get(spec.unit)?.explain?.(this.state, m, verdict) ?? verdict.error;
    }
    // the act's mark for its unit (theory/79 §2.2): the verdict, until a wrong commit is kept in a
    // test; from then on, graded on the act's actual inputs, and unscored outside its bounds
    const graded = this.mode === "play" ? undefined : this.item.gradeAct?.(this.state, m);
    const right = this.mode === "play" ? undefined : this.afterWrong ? graded?.right : verdict.ok;
    if (this.afterWrong && !graded) throw new Error(`${this.item.id}: a wrong commit is kept, and the item cannot grade ${m.kind} on its actual inputs (theory/79 §2.2)`);
    const unscored = this.afterWrong ? graded!.unscored : false;
    const ungraded = this.afterWrong && graded!.ungraded ? true : undefined;
    let effects: LogEntry["effects"] = [];
    if (accepted) {
      const r = spec.apply(this.state, m);
      this.afterWrongHistory.push(this.afterWrong);
      if (!verdict.ok && this.mode !== "play") this.afterWrong = true;
      this.history.push(this.state);
      this.state = r.state;
      this.keptMoves.push(m);
      this.accepted++;
      this.actSinceFail = true;
      effects = r.effects;
      if (this.guide) this.guide.advance(now);
    }
    this.log.push({
      seq: this.log.length, move: m, unit: spec.unit, step: spec.step, frame: this.frame, accepted, verdict, effects,
      onset: this.lastOnset, dragStart: timing.dragStart, release: now, offered, menu, bindings, recognition, holes, guide: guideRec,
      inputs: graded?.inputs, right, unscored, ...(ungraded ? { ungraded } : {}),
    });
    if (accepted) this.lastOnset = now;
    else {
      // a try at a commit site: the guided walk's directed step, else the item's site for the move
      const site = guideRec ? `guide:${guideRec.step}` : this.item.site!(this.state, m);
      const atSite = (this.refusedAt.get(site) ?? 0) + 1;
      this.refusedAt.set(site, atSite);
      const overSite = atSite > REFUSED_PER_SITE;
      const overItem = ++this.refused >= (this.item.refusedCap ?? Infinity);
      if (overSite || overItem) {
        // the bound on refusals is reached: the item ends, failed (theory/68 §5; note 42 Q3)
        this.submitted = { ok: false, error: overSite ? `${atSite} refused tries at one commit site; ${REFUSED_PER_SITE} are allowed` : `${this.refused} refused commits; the bound is ${this.item.refusedCap}` };
        this.log.push({
          seq: this.log.length, move: { kind: "end", args: [] }, unit: "glue", step: "end", frame: this.frame, accepted: true,
          verdict: this.submitted, effects: [], onset: this.lastOnset, release: now, offered: 0,
        });
      }
    }
    return { accepted, verdict, explanation };
  }

  /** Withdraw the last kept commit, where an undo is offered; otherwise nothing is done or logged (F1). */
  undo(): boolean {
    if (!this.canUndo()) return false;
    const prev = this.history.pop()!;
    this.keptMoves.pop();
    this.undos++;
    this.actSinceFail = true;
    this.state = prev;
    this.afterWrong = this.afterWrongHistory.pop() ?? false;
    if (this.guide) this.guide.back(this.clock());
    this.log.push({
      seq: this.log.length, move: { kind: "undo", args: [] }, unit: "glue", step: "undo", frame: this.frame, accepted: true,
      verdict: { ok: true }, effects: [], onset: this.lastOnset, release: this.clock(), offered: 0,
    });
    return true;
  }

  /** Open a hole's expanded form in place (glue: no unit effect). */
  openFrame(callee: UnitId, input: (string | number)[]): number {
    const id = this.frames.length + 1;
    this.frames.push({ id, parent: this.frame, callee, input, form: "expanded", openedAt: this.clock() });
    this.frameStack.push(id);
    return id;
  }

  /** Return the player's output to its own slot; right or wrong, it is used. */
  closeFrame(output: (string | number)[], check: (out: (string | number)[]) => boolean): void {
    const id = this.frameStack.pop();
    if (!id) throw new Error("no open frame");
    const f = this.frames[id - 1];
    f.closedAt = this.clock();
    f.output = output;
    f.outputOk = check(output);
  }

  submit(): Verdict {
    if (this.submitted) return this.submitted;
    // Done where it is not offered does nothing and logs nothing (theory/110 rules 1 and 6)
    if (!this.doneOffered()) return { ok: false, error: this.guide ? "The walk is not done yet." : "Make a move before trying Done again." };
    // where the budget is not enforced at commit, the cap on kept commits is checked here (theory/110 4e)
    const v: Verdict = this.mode !== "play" && !KEPT_AT_COMMIT[this.mode] && this.kept > this.item.budget ? { ok: false, error: `uses ${this.kept} moves; the cap is ${this.item.budget}` } : this.item.grade(this.state);
    // a test has one submission; a passing submission ends the item in every mode (theory/110 rule 6)
    if (this.mode === "test" || v.ok) this.submitted = v;
    else this.actSinceFail = false;
    this.log.push({
      seq: this.log.length, move: { kind: "submit", args: [] }, unit: "glue", step: "submit", frame: this.frame, accepted: true,
      verdict: v, effects: [], onset: this.lastOnset, release: this.clock(), offered: 0,
    });
    return v;
  }
}
