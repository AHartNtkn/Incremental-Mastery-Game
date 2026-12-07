// The skill-interface contract (brainstorm 08 §2). Subject-free.
//
// A workspace state S is plain data. Each unit (registry production, or a
// declared base operation) owns move specs. A move spec offers committable
// instances, right and wrong, and applies them. Nothing in this file takes a
// mode: lessons, tests and guides offer the same moves and compute the same
// things (G2). Lesson feedback and the oracle live in separate fields that
// sessions and views reach only where allowed.

import type { Draw } from "./skillfree";
export type UnitId = string;
export type Role = "base" | "execute" | "infer" | "recognize" | "choose" | "scope" | "glue";

/** A committable move instance: model-level operands only. */
export type Move = { kind: string; args: (string | number)[] };

/** A primitive effect. `unit` is set only on effects that perform a unit's step:
 *  those must come from a commit of that same unit (G3). Floor effects have none. */
export type Effect = { kind: string; unit?: UnitId; detail?: string };

export type Verdict = { ok: boolean; error?: string };

export interface MoveSpec<S> {
  kind: string;
  unit: UnitId;
  /** Step label, unique within the unit. */
  step: string;
  /** For a joint gesture: its declared ordered parts. It still commits once. */
  bundle?: string[];
  /** The effect kinds this move may produce (audited by G3). */
  effects: string[];
  /** Menu this move is picked from (a shelf of cards). When the menu at the commit site has two
   *  or more options, the commit grades a choice plus a negative judgment of each other option
   *  (note 15 §7.15 items 5 and 10). Options are the visible specs of the menu with an offer. */
  menu?: string;
  /** Kind of statement the move concludes (for checks that compare statements across cards). */
  concludes?: string;
  /** Recognition graded with this move (note 15 §7.12 item 3, §7.15 item 10): the registry's
   *  recognition unit when the state offers more than one type-correct binding of the premises, so
   *  the player had to locate them among foils; with the number of bindings as a distraction field. */
  recognition?(s: S): { unit: UnitId; bindings: number } | undefined;
  /** Compact hole fills (brainstorm 07): units whose result this commit's value needs, filled in place
   *  without opening the callee's interface (a column digit needs a times-table fact and, when a carry
   *  comes in, the carry). Each is an event on the route just before the commit's own unit. */
  holes?(s: S, m: Move): UnitId[];
  /** Upper bound on how many earlier commits one instance depends on (search pruning). */
  maxDeps: number;
  /** All committable instances in s, right and wrong. */
  offers(s: S): Move[];
  /** Whether m is committable in s (type-correct operands). Cheaper than searching offers. */
  accepts(s: S, m: Move): boolean;
  apply(s: S, m: Move): { state: S; effects: Effect[] };
  /** Scores a committed move. May look at correctness; never decides an open move. */
  verdict(s: S, m: Move): Verdict;
  /** Earlier commits' products this move consumes, as product ids. */
  deps(s: S, m: Move): string[];
  /** Product ids this move creates (after apply, in the new state). */
  products(before: S, after: S, m: Move): string[];
  /** Canonical, label-free key of the instance (for search dedupe). */
  key(s: S, m: Move): string;
  describe(s: S, m: Move): string;
  /** The commit's result as the worked solution records it (note 15 §7.16 rule 5): a canonical,
   *  label-free value, compared with the trace step's result by G10. */
  result?(before: S, after: S, m: Move): string | number;
  /** How the player commits: always a drag (P §7.18 rule 8: no text input). Must equal the mode the
   *  subject's translation record assigns this step type (G11). */
  mode?: "drag";
  /** The visible carriers this commit picks up and drops onto, or the objects its field is bound to:
   *  ids from Item.display (G12). */
  operands?(s: S, m: Move): string[];
  /** What is shown while the move is being dragged, before it is committed (G13). */
  preview?(s: S, m: Move): Carrier[];
  /** The visible carrier holding this commit's product after it is committed (G12). */
  productCarrier?(before: S, after: S, m: Move): string;
  /** The published template (procedure/translation_types.json conventions) this move instantiates. */
  template?: string;
  /** A choice's options as the move language writes them: the chips its component shows, the same on every
   *  problem of the skill. */
  vocabulary?: string[];
  /** Distinct responses m and accepted a at this commit's context, from the template's declared
   *  language (§7.18 rules 8-9), where the language is too large for `offers` to list (a field).
   *  When absent, G14 counts the offers. */
  counts?(s: S, m: Move): { m: number; a: number };
  /** How many distinct responses this offer stands for in the play tree (§7.18 rule 11); default 1.
   *  A listed wrong response of a field stands for itself and the unlisted wrong ones. */
  weight?(s: S, m: Move): number;
}

/** The translation record of note 15 §7.18 rule 14 (content/<subject>/procedure/translation.json),
 *  as far as the interface gates read it. */
export type Translation = {
  conventions?: { carriers?: string[]; bounds?: { epsilon?: number; N?: number; item_g?: number };
    /** Each template's pick and drop law (theory/69 §5): what a commit picks and where it drops. */
    laws?: Record<string, { pick: { binds: string; order?: string; state: string }; drop: null | { on: string; among: string } }>;
    /** Each field template's declared parse: how what the player builds in the field is read into the result. */
    field_templates?: Record<string, { parse?: string }>;
    /** A supposition's relation-chips (a subject that publishes them: Book I's TRANSLATE.md §1), each with the
     *  ports its fact's terms are carried on, in port tokens: the step type `suppose` takes its ports from them. */
    relations?: Record<string, { words?: string; ports: string[] }> };
  types: Record<string, { mode: "drag"; template: string; min_evidence?: number }>;
  /** Recorded gate columns E_v (§7.18 rule 4): node -> other whole nodes executed on every admitted route. */
  columns?: Record<string, string[]>;
  families?: Record<string, { layout_id?: string; chart?: ChartLayout; rows?: Record<string, ChartCell["row"]>; tray?: unknown[] }>;
};

/** A visible object (note 15 §7.18 rules 7, 13): what the player sees, never what the model knows.
 *  `origin` says where its content comes from: `given:<name>`, `product:<product id>` (a commit's
 *  product), `floor:<kind>` (a declared floor effect), `goal`, or `prompt` (incidental text). */
export type Carrier = { id: string; template: string; value?: string | number; origin: string;
  /** The chart cell the carrier sits in (ChartLayout), or `row:<k>` for the k-th number written into
   *  the chart; absent off a chart. */
  at?: string };

/** A chart the method writes into (theory/79 §2): drawn in full from the start, its cells fixed per
 *  family (the maxima over the certified Θ), each the reserved place of one product. */
/** `member`: the problem of a group (compile.ts together) the cell belongs to, 0-based; absent for one problem. */
export type ChartCell = { id: string; column: number; row: "given" | "working" | "carry" | "regroup" | "answer"; index: number; member?: number };
/** `given_rows`: the rows the numbers are written into; when absent, the given cells' rows. */
export type ChartLayout = { columns: number; given_rows?: number; cells: ChartCell[] };
export const givenRows = (c: ChartLayout) => c.given_rows ?? Math.max(0, ...c.cells.filter((x) => x.row === "given").map((x) => x.index + 1));

/** A declared menu at a choice or recognition site (G8). */
export type MenuDecl = {
  site: string;
  options: string[];
  /** For each foil: the confusion it detects. */
  foils: Record<string, string>;
  /** Stated response model (theory/25 C3): what a player who wants an absent option does. */
  responseModel: string;
};

export type Annotation = { goal: string; direction: string; why: string };

export interface SkillModule<S> {
  unit: UnitId;
  role: Role;
  /** DAG node whose gate certifies this unit (registry/containment naming). */
  node: string;
  moves: MoveSpec<S>[];
  menus?: MenuDecl[];
  /** Annotation templates per step label; `{0}`, `{1}`… are filled from move args. */
  annotations: Record<string, Annotation>;
  /** Lesson-only: why a refused commit is wrong. Called after the commit, never before. */
  explain?(s: S, m: Move, v: Verdict): string;
  /** Gates and search only: the sound instances in s. Sessions and views never call it. */
  oracle?: (s: S) => Move[];
}

export type ScriptStep = {
  move: Move;
  /** The compiled trace step this directs (CompiledStep.key), where the move names a binding rather
   *  than the step (theory/69 §4). */
  step?: string;
  /** Instructional steps are directed move by move; others only name the goal. */
  instructional: boolean;
  /** Overrides of the module's annotation template for this item. */
  goal?: string;
  direction?: string;
  why?: string;
};

export interface Item<S> {
  id: string;
  /** The DAG node this item is a gate (or lesson) item of. */
  node: string;
  /** The unit the gate's scored claim is about. */
  claim: UnitId;
  kind: "gate" | "lesson";
  prompt: string;
  /** Units whose moves are offered (base units are always offered). */
  palette: UnitId[];
  /** Where set, only these move kinds of the palette are offered: a puzzle's move set (puzzle.ts). */
  moves?: string[];
  /** Move cap on the kept construction (undo is free). Infinity when uncapped. */
  budget: number;
  /** Givens for a seed; seed 0 is the canonical figure. */
  givens(seed: number): S;
  grade(s: S): Verdict;
  /** The end state judged (decision 2026-12-01 "Items are playgrounds, not replays of one stored method", rules
   *  3 and 5): whether it passes, and on a failure the units of the wrong acts the standing answer attempts
   *  were made from (`faulty`) and the units every stored method uses that the state shows nowhere (`missing`). */
  judge?(s: S): { ok: boolean; error?: string; faulty: UnitId[]; missing: UnitId[] };
  /** The carriers made validly in a state, each with the act that made it: a stored step's product, or a right
   *  act whose inputs are valid back to the givens (the end state's reading, compile.ts). A puzzle reads its
   *  solutions off these (engine/puzzle.ts). Inputs name carriers: "given:<name>[#k]", "product:<sig>[#k]", "act:<k>". */
  made?(s: S): { id: string; rule: UnitId; inputs: string[]; value: string }[];
  /** Number of leaf commits a success needs (goal facts + required drawings), for pruning. */
  goalLeaves: number;
  /** Set only where naming the goal is the item (a choice gate: the goal is known, the rule is the
   *  question). Its text is the reason; G8 then allows the prompt to name the statement. */
  goalNamed?: string;
  script: ScriptStep[];
  /** The solution for a seed, where the answer itself depends on the seed (a recognition item whose
   *  right decisions are drawn per seed, so a remembered answer pattern does not pass). Seed 0 is script. */
  scriptFor?(seed: number): ScriptStep[];
  /** For a recognition item: its right decisions for a seed, as text (statement or question → answer). */
  answersOf?(seed: number): string;
  /** A compiled problem's stored steps, every method's, each with its rule and right response
   *  (compileItem): what a pattern remembered from this problem would answer (G4 via answersOf). */
  rightSteps?: { rule: string; response: string; on?: string[] }[][];
  /** The prompt for a seed, where the letters are drawn per seed. */
  promptFor?(seed: number): string;
  /** Everything visible in state s (G12, G13). Computed from the state only: never from a checker. */
  display?(s: S): Carrier[];
  /** Where a supposition's argument is running in s (note 51; Book I's TRANSLATE.md §1 "The supposition"):
   *  the carrier of the fact supposed, and how many suppositions deep the argument is. The display is then
   *  the supposition's own figure and what the argument carries in; undefined in the problem's own figure. */
  supposing?(s: S): { carrier: string; depth: number } | undefined;
  /** The suppositions argued out in the scope shown in s: each one's carrier, which now holds its negation,
   *  and the carrier of the contradiction its argument reached (shown with it, as its reason). */
  concluded?(s: S): { carrier: string; by: string }[];
  /** The words a carrier of a template shows for a value, from the subject's kit (compile.ts
   *  TemplateKit.face); absent or undefined: the value shown plainly. */
  face?(carrier: string, value: unknown): string | undefined;
  /** The item's fixed layout beyond its carriers (theory/79 §2): the chart and the digit tray. */
  layout?: { chart?: ChartLayout; tray?: string[] };
  /** The chart cell a commit key's product goes to: public, since each cell is bound to one product. */
  cellOf?(key: string): string | undefined;
  /** The sampled family this item realizes. */
  family?: string;
  /** The item posed on a seed's stored instance of its family: its own givens, budget, script and
   *  grade, from that instance's stored, step-checked traces (the subject's instances stage). Seed 0 is
   *  the item itself. The session poses the item at its seed (G4's fresh seeds; the game's draws). */
  at?(seed: number): Item<S>;
  /** How many stored instances `at` poses before it repeats (seeds 1..stored); G4 replays that many. */
  stored?: number;
  /** The stored problems at these seeds posed side by side as one item (`together`), seed 0 the bank
   *  problem: the members the game draws for a posing (theory/136; game/src/core/problems.ts scoredSeeds).
   *  Where the whole set does not compile, the longest leading part that does: `seeds` says which. */
  group?(seeds: number[]): { item: Item<S>; seeds: number[] };
  /** How the game draws the family's stored problems for a posing, and what a player without the skill
   *  passes on them (engine/skillfree.ts; theory/136). */
  draw?: Draw;
  /** The seeds of the problems the item poses at seed 0 (the worked example's group; [0] for one problem). */
  members?: number[];
  /** The problem at a seed posed alone, seed 0 the bank problem even where the item is a group (G4). */
  one?(seed: number): Item<S>;
  /** The act graded on its actual inputs (theory/79 §2.2, rule of review 8 DD1): `inputs` are the
   *  values the act's operands hold, `right` is whether the response is its production's `run` on
   *  them, and `unscored` is set when they are outside the production's bounds. The session uses it
   *  for every act after a wrong commit kept in a test. */
  gradeAct?(s: S, m: Move): { inputs: unknown[]; right: boolean; unscored: boolean; ungraded?: boolean };
  /** A key such that two states with equal keys have the same offers, effects and grade from here on
   *  (the play tree below them is the same). Lets the guess rate of §7.18 rule 11 be counted exactly
   *  over a play tree too large to walk. */
  stateKey?(s: S): string;
  /** The value a carrier holds in s (a component that takes a value as it is reads it here). */
  valueOf?(s: S, id: string): unknown;
  /** The bank problem whose stored worked solutions this item poses (content/<subject>/procedure/bank,
   *  note 15 §7.16). G10 fails an item without one. */
  problem?: string;
}

/** A worked-solution step as stored by procedure P (note 15 §7.16 rules 1, 8–12; procedure/README.md). */
export type TraceStep = {
  id: string;
  rule: string;
  inputs: string[];
  result: unknown; // as the trace stores it: a number, a word, a list (the digits by place), …
  reason: string;
  kind?: "op" | "decision" | "call" | "suppose";
  options?: (string | number)[];
  feature?: string;
  /** A pick among rival results at an inference site (note 54 C1): the goal kind and the menu. */
  pick?: { goal: string; menu: string[] };
  /** Steps this one follows without consuming their results: the decision that settles it (grade 4 LOG item 87). */
  after?: string[];
  node?: string;
  /** A call's steps, or a supposition's argument (note 51 N1): inside it `arg:0` is the supposed fact,
   *  `arg:k` the step's k-th input carried in, and `fig:<name>` an item of the supposition's figure. */
  expansion?: TraceStep[];
  /** A supposition (kind "suppose", note 51 N1): the fact supposed, and the figure its argument runs in. */
  supposed?: unknown;
  figure?: Record<string, unknown>;
};
export type BankProblem = { id: string; family: string; givens: Record<string, unknown>; traces: { method: string; steps: TraceStep[] }[] };

/** One log entry per committed or refused move (theory/25 C1a, brainstorm 07 §6). */
export type LogEntry = {
  seq: number;
  move: Move;
  unit: UnitId;
  step: string;
  frame: number; // frame instance id (0 = root)
  accepted: boolean;
  verdict: Verdict;
  effects: Effect[];
  onset: number; // when the opportunity began (previous commit or frame open)
  dragStart?: number;
  release: number;
  offered: number; // size of the offer set at commit time
  /** Menu options at the commit site (units), when the move is picked from a menu. */
  menu?: UnitId[];
  /** Type-correct premise bindings at the commit, when the move grades a recognition (distraction field). */
  bindings?: number;
  /** The recognition that commit graded, if any. */
  recognition?: UnitId;
  /** Units filled compactly inside this commit (MoveSpec.holes). */
  holes?: UnitId[];
  guide?: { step: number; revealAt: number; directed: boolean };
  /** The values the act's operands held (theory/79 §2.2), when the item states them. */
  inputs?: unknown[];
  /** The act's mark for its unit (theory/79 §2.2): the verdict until a wrong commit is kept in a
   *  test; after one, the act graded on its actual inputs (Item.gradeAct). Unset on glue entries. */
  right?: boolean;
  /** After a wrong commit kept in a test, the act's inputs are outside its production's bounds: it
   *  carries no evidence for its unit, and blame skips it (theory/79 §2.2). */
  unscored?: boolean;
  /** The item cannot run the act's production on its actual inputs (a typed input, or a production the
   *  subject's bounds table does not tabulate; decision 2026-11-26 "Column digits are committed at their
   *  chart cell": "typed inputs need in_bounds and run as code or a declared field-language bound"). The
   *  act is then unscored too, and this says why. */
  ungraded?: boolean;
};

export type Frame = {
  id: number;
  parent: number;
  callee: UnitId;
  input: (string | number)[];
  form: "compact" | "expanded";
  openedAt: number;
  closedAt?: number;
  output?: (string | number)[];
  outputOk?: boolean;
};
