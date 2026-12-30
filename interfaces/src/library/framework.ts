// The framework that makes components fit inside each other (note 169; interfaces/README.md, "A skill's
// component goes wherever the skill goes"). Subject-free.
//
// A component is one skill's interface: its state starts from the problem's givens alone, every drop is one
// step and is recorded as it is made, a contained skill's component is held inside the caller's state and
// drawn there by its own drawing (dragology's `embed`), and the component names the piece of its state that
// is its result. Nothing here judges a step or a result: the interfaces stage judges own steps by the
// subject's rules (engine/rules.ts) and the result by the skill's checker. Nothing here blocks a move.

import { Children, cloneElement, createElement, isValidElement, type ReactNode } from "react";
import { Modifier, modifier, renderStateReadOnly, type DragFrame, type DragInitContext, type DragSpecData, type Draggable, type DraggableProps, type Svgx } from "dragology";

/** A value as the subject's rules take it (numbers, strings, lists, figures as plain data). */
export type Value = unknown;
export type Givens = Record<string, Value>;

/** The record of one drop (interfaces/README.md, "The interfaces"). A drop that works this skill's pieces belongs to
 *  one step of it and counts toward it; a step may take one drop or several. `part`: a drop of one of the skill's
 *  own steps that doesn't finish it, such as dealing one piece out, under the rule of the step it belongs to.
 *  `own`: the drop that finishes one of the skill's own steps (or the only one), its rule applied to `inputs`
 *  leaving `result`. The other two belong to no skill and count for nothing; they are kept only so the records
 *  read in order: `call`, which starts a contained skill's component on `givens`, held at `calls[at]` (whether by
 *  a drop or at the start), and `move`, any other drop that changes no skill's work, such as bringing earlier
 *  work back into view. */
export type StepRecord =
  | { kind: "own"; rule: string; inputs: Value[]; result: Value }
  | { kind: "part"; rule: string }
  | { kind: "call"; skill: string; at: string; givens: Givens }
  | { kind: "move" };

/** Whether a record counts toward its skill (`own` and `part`) or belongs to no skill (`call` and `move`). */
export const counts = (r: StepRecord): boolean => r.kind === "own" || r.kind === "part";

/** What every component's state holds besides its own pieces: which skill it is, the records of the drops
 *  made in it, in order, and the states of the contained components it has called, by place. */
export type ComponentState = {
  skill: string;
  steps: StepRecord[];
  calls: Record<string, ComponentState>;
  /** The givens the caller already shows, by name, set by `call`: the component doesn't draw these
   *  (interfaces/README.md, "Built to be contained": what a component shares with its caller appears on
   *  screen once). Test with `shows`. */
  shown?: string[];
};

/** Whether the component draws the given `name` itself: true unless its caller already shows it. */
export const shows = (state: ComponentState, name: string): boolean => !state.shown?.includes(name);

/** One skill's component, as its maker builds it (procedure/tasks.md, building components). */
export interface ComponentDef<S extends ComponentState = ComponentState> {
  /** The skill's id in the subject's graph (dag.json, skills.json). */
  skill: string;
  /** The starting state, from the givens alone (P step 5 rule 3: nothing worked out). Use `begin`. */
  start(givens: Givens): S;
  /** The drawing, with a drag spec on each piece the player can move. Every target state is built with
   *  `own` or `call`, so no drop changes the state without its record. Contained components are drawn
   *  with `drawCall`. */
  draggable: Draggable<S>;
  /** The piece that is the answer, once one has been made (interfaces/README.md: "the end state they reach
   *  is their answer"). */
  result(state: S): Value | undefined;
  /** Every state one drop of the component's own pieces can lead to from `state`, right or wrong: the union of
   *  the target states of all its drag specs there. Drops inside a contained component are that component's
   *  (`allMoves` adds them). The build replays worked solutions and measures guessing on these (note 170). */
  moves(state: S): S[];
  /** The id of the drawn piece whose drop leads to `to`, one of `moves(state)`: what the walk points at when it
   *  spells out that drop. */
  dragged(to: S): string;
  /** The canvas it is drawn on in its own interface, in pixels (900 by 600 if not given). A caller places and
   *  scales a contained component itself, with a `<g transform>` around `drawCall`. */
  size?: { w: number; h: number };
  /** The drawn pieces that make up the result, each with the value it holds: a caller's own steps act on
   *  these directly (`drawCall`'s `carry` and `place`), never on a copy (interfaces/README.md, "Built to be
   *  contained"). */
  resultPieces?(state: S): { id: string; value: Value }[];
}

/** Any skill's component, whatever its own state's pieces (a caller holds it without knowing them). */
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export type AnyDef = ComponentDef<any>;

/** The fields every starting state has. */
export function begin<P extends object>(skill: string, pieces: P): P & ComponentState {
  return { ...pieces, skill, steps: [], calls: {} };
}

/** The state a drop that applies one of the skill's own steps leads to: `next` (the pieces after the step),
 *  with the step's record appended. A wrong step is recorded the same way as a right one. */
export function own<S extends ComponentState>(state: S, rule: string, inputs: Value[], result: Value, next: Partial<S> = {}): S {
  return { ...state, ...next, steps: [...state.steps, { kind: "own", rule, inputs, result }] };
}

/** The state a drop that is part of one of the skill's own steps, without finishing it, leads to: `next` (the
 *  pieces after the drop), with a `part` record under the step's rule. The drop that finishes the step is `own`. */
export function part<S extends ComponentState>(state: S, rule: string, next: Partial<S> = {}): S {
  return { ...state, ...next, steps: [...state.steps, { kind: "part", rule }] };
}

/** The state a drop that belongs to no skill leads to, such as bringing earlier work back into view: `next`
 *  changes only how the work is laid out, never a skill's work, and the record counts for nothing. */
export function move<S extends ComponentState>(state: S, next: Partial<S> = {}): S {
  return { ...state, ...next, steps: [...state.steps, { kind: "move" }] };
}

/** The state a drop that calls a contained skill leads to: that skill's component started on `givens` and
 *  held at `calls[at]`, with the call's record appended. `at` is a place name the caller chooses, unique
 *  in its state. */
export function call<S extends ComponentState>(state: S, def: AnyDef, at: string, givens: Givens, next: Partial<S> = {}, shown: string[] = []): S {
  if (state.calls[at]) throw new Error(`${state.skill}: a call is already held at ${at}`);
  const child = def.start(givens);
  return {
    ...state, ...next,
    steps: [...state.steps, { kind: "call", skill: def.skill, at, givens }],
    calls: { ...state.calls, [at]: shown.length ? { ...child, shown } : child },
  };
}

/** Where a contained component sits in its caller: its top-left corner and its scale. */
export type Frame = { x: number; y: number; k: number };
export type CallOpts = {
  /** Where the contained component is drawn (default: the caller's origin, full size). */
  frame?: Frame;
  /** A drag of the caller's own for a piece of the contained component (one of its `resultPieces`), by the
   *  piece's id inside that component: the caller's step acts on that piece directly. */
  carry?: (id: string) => (() => unknown) | undefined;
  /** Where the caller has put a piece of the contained component, in the caller's coordinates, by the piece's
   *  id inside that component: it is drawn there, still by its own component, scaled by `k` (default the
   *  frame's), and raised above the caller's other pieces by `z` (a dragology z-index) where it would be hidden. */
  place?: (id: string) => { x: number; y: number; k?: number; z?: number } | undefined;
};

/** Draw the contained component held at `calls[at]` inside the caller, by its own drawing. Its drags and
 *  state changes are lifted back into the caller's state (dragology `embed`). Every id the contained
 *  component draws is namespaced as `<at>.<id>` (and `url(#…)` / `#…` references with it), so a caller never
 *  has to know or avoid the ids of anything it contains, however deep; the contained component still sees
 *  its own ids, including in `draggedId`. With `opts`, the caller's own steps can take up the contained
 *  component's result pieces (`carry`) and keep them where they were put (`place`). */
export function drawCall<S extends ComponentState>(props: DraggableProps<S>, def: AnyDef, at: string, opts: CallOpts = {}): Svgx {
  const embed = props.embed as unknown as (d: Draggable<ComponentState>, path: readonly string[]) => Svgx;
  const pre = `${at}.`;
  const inner: Draggable<ComponentState> = (p) => {
    const id = p.draggedId as string | null | undefined;
    const own = typeof id === "string" && id.startsWith(pre) ? id.slice(pre.length) : null;
    const drawn = (def.draggable as Draggable<ComponentState>)({ ...p, draggedId: own } as typeof p);
    return namespaceIds(drawn, pre) as Svgx;
  };
  const f = opts.frame ?? { x: 0, y: 0, k: 1 };
  const placed: ReactNode[] = [];
  // A placed piece keeps the shape of the transform chain it had inside the frame (the same kinds, in the same
  // order, with the ones inside the frame made identities), so dragology can animate it between the two.
  const IDENT: Record<string, string> = { translate: "translate(0 0)", scale: "scale(1)", rotate: "rotate(0)" };
  const kinds = (t: unknown) => (typeof t === "string" ? [...t.matchAll(/(translate|scale|rotate)\s*\(/g)].map((m) => m[1]) : []);
  const lift = (node: ReactNode, chain: string[] = []): ReactNode => {
    if (Array.isArray(node)) return node.map((n) => lift(n, chain));
    if (!isValidElement(node)) return node;
    const props = node.props as Record<string, unknown>;
    const id = typeof props.id === "string" && props.id.startsWith(pre) ? props.id.slice(pre.length) : undefined;
    const next: Record<string, unknown> = {};
    const drag = id !== undefined ? opts.carry?.(id) : undefined;
    if (drag) next.dragologyOnDrag = drag;
    const here = [...chain, ...kinds(props.transform)];
    const kids = props.children;
    const children = kids === undefined ? undefined
      : Children.count(kids) === 1 && !Array.isArray(kids) ? lift(kids as ReactNode, here)
      : Children.map(kids as ReactNode, (c) => lift(c, here));
    const el = children === undefined ? cloneElement(node, next) : cloneElement(node, next, children);
    const at2 = id !== undefined ? opts.place?.(id) : undefined;
    if (at2) {
      const t = [`translate(${at2.x} ${at2.y})`, `scale(${at2.k ?? f.k})`, ...here.map((k) => IDENT[k])].join(" ");
      placed.push(cloneElement(el, (at2.z !== undefined ? { transform: t, dragologyZIndex: at2.z } : { transform: t }) as Record<string, unknown>));
      return null;
    }
    return el;
  };
  const body = opts.carry || opts.place ? lift(embed(inner, ["calls", at])) : embed(inner, ["calls", at]);
  return createElement("g", null, createElement("g", { transform: `translate(${f.x} ${f.y}) scale(${f.k})` }, body), ...placed) as Svgx;
}

const REF = /url\(#([^)]+)\)/g;
function namespaceIds(node: ReactNode, pre: string): ReactNode {
  if (Array.isArray(node)) return node.map((n) => namespaceIds(n, pre));
  if (!isValidElement(node)) return node;
  const props = node.props as Record<string, unknown>;
  const next: Record<string, unknown> = {};
  for (const [k, v] of Object.entries(props)) {
    if (k === "children") continue;
    if (k === "id" && typeof v === "string" && typeof node.type === "string") next.id = pre + v;
    else if ((k === "href" || k === "xlinkHref") && typeof v === "string" && v.startsWith("#")) next[k] = "#" + pre + v.slice(1);
    else if (typeof v === "string" && v.includes("url(#")) next[k] = v.replace(REF, (_m, r) => `url(#${pre}${r})`);
  }
  const kids = props.children;
  const children = kids === undefined ? undefined
    : Children.count(kids) === 1 && !Array.isArray(kids) ? namespaceIds(kids as ReactNode, pre)
    : Children.map(kids as ReactNode, (c) => namespaceIds(c, pre));
  return children === undefined ? cloneElement(node, next) : cloneElement(node, next, children);
}

/** The result of the contained component held at `at`, once it has one. */
export function callResult(state: ComponentState, def: AnyDef, at: string): Value | undefined {
  const s = state.calls[at];
  return s ? def.result(s) : undefined;
}

/** Every record of an attempt, each with the chain of skills it was made in (outermost first): the record
 *  C3 of note 169 asks for. Records of a contained component follow the call that started it. */
export type Placed = { chain: string[]; record: StepRecord };

export function records(state: ComponentState, chain: string[] = []): Placed[] {
  const here = [...chain, state.skill];
  const out: Placed[] = [];
  for (const r of state.steps) {
    out.push({ chain: here, record: r });
    if (r.kind === "call" && state.calls[r.at]) out.push(...records(state.calls[r.at], here));
  }
  return out;
}

/** Every state one drop can lead to: the component's own moves, and each held call's moves lifted into the
 *  caller's state. `lib` finds a contained component by its skill id. */
export function allMoves(def: AnyDef, state: ComponentState, lib: (skill: string) => AnyDef | undefined): ComponentState[] {
  const out: ComponentState[] = [...def.moves(state)];
  for (const [at, child] of Object.entries(state.calls)) {
    const cdef = lib(child.skill);
    if (!cdef) continue;
    for (const c of allMoves(cdef, child, lib)) out.push({ ...state, calls: { ...state.calls, [at]: c } });
  }
  return out;
}

/** The piece a drop drags: the id `dragged` names in the component the drop is made in, and the chain of call
 *  places (`at`) from `def` down to that component. `to` is one of `allMoves(def, from, lib)`. */
export function draggedPiece(def: AnyDef, from: ComponentState, to: ComponentState, lib: (skill: string) => AnyDef | undefined): { at: string[]; id: string } | undefined {
  for (const [at, child] of Object.entries(to.calls)) {
    const before = from.calls[at];
    if (before && before !== child) {
      const cdef = lib(child.skill);
      const inner = cdef && draggedPiece(cdef, before, child, lib);
      return inner && { at: [at, ...inner.at], id: inner.id };
    }
  }
  return { at: [], id: def.dragged(to) };
}

/** A drag modifier for the drop that finishes a step the learner must work out: while the piece is held, the
 *  rest of the screen keeps showing the state before the drag, so where the drop would leave things, and
 *  so whether it would be right, shows only once the piece is let go (interfaces/README.md, "The
 *  interfaces": a result reached just by moving pieces to where the screen already shows they belong has
 *  been performed by the interface). Put it inside `withFloating`, so the held piece still follows the hand:
 *  `d.closest(drops).with(blind(state)).withFloating()`, with the component's own state. */
class Blind<T extends object> extends Modifier<T> {
  readonly name = "blind";
  /** `start` is the component's own state when the drag began: inside a caller, the drag context's start state
   *  is the caller's, which this component's drawing can't draw. Leave it out only in a component drawn alone. */
  constructor(ctx: DragInitContext<T>, inner: DragSpecData<T>, private readonly start?: T) {
    super(ctx, inner);
  }
  frame(frame: DragFrame) {
    const r = this.inner.run(frame);
    const before = renderStateReadOnly(this.ctx, this.start ?? this.ctx.startState);
    return { ...r, preview: () => before };
  }
}
export const blind = modifier(Blind);
