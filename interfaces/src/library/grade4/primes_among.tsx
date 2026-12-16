// The component of `primes_among` (grade 4): which of several whole numbers are prime. Notes 163 and 169.
//
// The method: test each number (the contained skill `prime_test_by_factor_pairs`, called once per number, never
// copied: its component is drawn here whole, and inside it `factor_pairs`), then gather the numbers its tests
// said were prime. The skill has no own step: the gathering only reads the contained results, so it has no drag,
// and the result is read from them (note 169 §2).
//
// The picture: the numbers wait as cards in a row along the bottom. The bench, on the left, is where one number is
// tested: the player carries a card up to the bench slot, which calls the prime test on it (a drop that belongs
// to no skill), and the test's own component takes the card over, under the same id, and is drawn there whole.
// Every test's two bins are put in one place on the right, so they are the same two bins for every number, and a
// card stays in the bin it was given. A test's first verdict, or carrying the next card to the bench, puts the bench's test away, shrunk and marked as one to drag back: beside
// its card in the bin once it has a verdict, else in its number's place in the row under its card; carrying that shrunk test back
// to the bench brings it back whole, as it was left (a drop that belongs to no skill). The skill's result is the
// numbers whose cards stand in the prime bin. While a test with a verdict is on the bench, its card is there too, and a dashed ring keeps its place in its bin.
//
// No own step, so nothing to judge here: the drops are the calls and reopenings (`call` and `move` records, which
// count for nothing) and the contained components' own. A given that is also a piece this component moves (each number's card) is left out of `shown`.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, call, callResult, drawCall, move, type CallOpts, type ComponentDef, type ComponentState, type Value } from "../framework";
import { primeTestByFactorPairs, type Verdict } from "./prime_test_by_factor_pairs";

export type PrimesAmongState = ComponentState & {
  ns: number[];
  /** The index of the number on the bench: the last one called. */
  open?: number;
  /** How many verdicts the open test had been given when it was brought back: another puts it away again. */
  seen?: number;
};

const at = (i: number) => `t${i}`;
const called = (s: PrimesAmongState, i: number) => s.calls[at(i)] !== undefined;
const verdicts = (s: PrimesAmongState, i: number): number => s.calls[at(i)]?.steps.length ?? 0;
const verdictOf = (s: PrimesAmongState, i: number): Verdict | undefined => callResult(s, primeTestByFactorPairs, at(i)) as Verdict | undefined;
/** The test on the bench: the open one, until a verdict puts it away; one brought back stays until it is given a verdict again (the same or another) or the next is brought. */
const onBench = (s: PrimesAmongState): number | undefined => {
  if (s.open === undefined) return undefined;
  const last = s.steps[s.steps.length - 1];
  return verdictOf(s, s.open) === undefined || (last?.kind === "move" && verdicts(s, s.open) === s.seen) ? s.open : undefined;
};

// ---- layout ---------------------------------------------------------------------------------------------
const KB = 0.9; // the bench: the contained component's scale
const BENCH = { x: 0, y: 0, k: KB };
const KM = 0.11; // a put-away test with no verdict, shrunk in its place in the row
const KMB = 0.001; // a put-away test with a verdict, shrunk to nothing under its grip in the bin
const KC = 0.78 * KB; // a card, as the contained component draws it on the bench
const CARD = { w: 130, h: 44 };
const SLOT = { x: 20 * 0.78 * KB, y: 4 * 0.78 * KB }; // where the test shows its number
const DX = 140;
const LINE = { x: 24, y: 530 };
const lineAt = (i: number) => ({ x: LINE.x + i * DX, y: LINE.y });
/** The two bins, shared by every test: each test's own bins are put here, so a verdict stays where it was given. */
const KBIN = 1.6;
const BINS: Record<Verdict, { x: number; y: number }> = { prime: { x: 745, y: 24 }, composite: { x: 745, y: 268 } };
const KIN = 0.55; // a card in a bin
/** Entry j of a bin, in two columns: a card, and beside it its test, shrunk under a grip that brings it back. */
const ENTRY = { w: 166, h: 46 };
const inBin = (v: Verdict, j: number) => ({ x: BINS[v].x + 12 + (j % 2) * ENTRY.w, y: BINS[v].y + 72 + Math.floor(j / 2) * ENTRY.h });
const GRIP_BIN = { w: 76, h: 38 };
const miniInBin = (v: Verdict, j: number) => { const c = inBin(v, j); return { x: c.x + CARD.w * KIN + 6, y: c.y - 2 }; };

/** The numbers, given as `xs` (skills.json). */
const listOf = (g: Record<string, Value>): number[] => (g.xs as number[]).map(Number);

function start(g: Record<string, Value>): PrimesAmongState {
  return begin("primes_among", { ns: listOf(g) });
}

/** The drop of number i's card on the bench: the call of the prime test on it (a drop that belongs to no skill). */
const callDrop = (s: PrimesAmongState, i: number): PrimesAmongState => call(s, primeTestByFactorPairs, at(i), { n: s.ns[i] }, { open: i });
/** The drop of a put-away test, shrunk in the row, on the bench: it comes back whole, as it was left. A drop that
 *  belongs to no skill (interfaces/README.md, "The interfaces"), so it is a `move`. */
export const reopenDrop = (s: PrimesAmongState, i: number): PrimesAmongState => move(s, { open: i, seen: verdicts(s, i) });
function moves(s: PrimesAmongState): PrimesAmongState[] {
  return s.ns.flatMap((_, i) => (!called(s, i) ? [callDrop(s, i)] : onBench(s) === i ? [] : [reopenDrop(s, i)]));
}
function dragged(to: PrimesAmongState): string {
  const r = to.steps[to.steps.length - 1];
  return r.kind === "move" ? `grip-${to.open}` : `${at(to.open as number)}.card`;
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", faint: "#cbd5e1" };

const draggable: Draggable<PrimesAmongState> = (props) => {
  const { state: s, d, draggedId } = props;
  const els: ReactElement[] = [];
  // the bench slot, where a number is carried to be tested
  els.push(
    <g id="slot" transform={translate(SLOT.x, SLOT.y)}>
      <rect width={CARD.w * KC} height={CARD.h * KC} rx={8} fill="none" stroke={COL.faint} strokeWidth={2} strokeDasharray="6 5" />
      {onBench(s) === undefined && s.ns.some((_, i) => !called(s, i)) ? <text transform={translate(CARD.w * KC + 14, CARD.h * KC / 2 + 6)} fontSize={17} fill={COL.muted}>bring a number here to test it</text> : null}
    </g>,
  );
  // each called test: whole on the bench if it is the open one, else shrunk in its place in the row; either way
  // its two bins are the shared ones, and a card with a verdict sits in the bin it was given
  const order = (v: Verdict, i: number) => s.ns.filter((_, j) => j < i && verdictOf(s, j) === v).length;
  s.ns.forEach((_, i) => {
    if (!called(s, i)) return;
    const l = lineAt(i);
    const v0 = verdictOf(s, i);
    const opts: CallOpts = {
      frame: onBench(s) === i ? BENCH : v0 ? { ...miniInBin(v0, order(v0, i)), k: KMB } : { x: l.x, y: l.y - 20, k: KM },
      place: (id) => {
        if (id === "bin-prime" || id === "bin-composite") { const v = id.slice(4) as Verdict; return { ...BINS[v], k: KBIN, z: -1 }; } // under every other piece
        const v = verdictOf(s, i);
        if (id === "card" && v && onBench(s) !== i) return { ...inBin(v, order(v, i)), k: KIN, z: 1 }; // above every test's bins
        if (id === "card" && v) return { ...SLOT, k: KC, z: 1 }; // brought back to the bench: in its slot
        if (id === "card" && onBench(s) !== i) return { x: l.x + 18, y: l.y + 30, k: 0.7 }; // a put-away test's number, readable
        return undefined;
      },
    };
    // a grip under a put-away test (its card, above it, keeps its own drags): carried to the bench, it brings that test back
    const open = onBench(s) === i;
    const g = open ? { x: SLOT.x, y: SLOT.y, w: 1, h: 1 } : v0 ? { ...miniInBin(v0, order(v0, i)), ...GRIP_BIN } : { x: l.x - 6, y: l.y - 26, w: 128, h: 96 };
    if (open && v0) {
      // the open test's card is on the bench: a dashed ring keeps its place in its bin
      const c = inBin(v0, order(v0, i));
      els.push(<g id="open-ring" transform={translate(c.x - 5, c.y - 5)}><rect width={CARD.w * KIN + 10} height={CARD.h * KIN + 10} rx={8} fill="none" stroke="#2563eb" strokeWidth={2} strokeDasharray="5 4" /></g>);
    }
    // in a bin the grip covers the shrunk test (too small to read) and says what it does; in the row it lies
    // under the test, whose card keeps its own drags
    const inABin = !open && !!v0;
    const grip = (
      <g id={`grip-${i}`} transform={translate(g.x, g.y)} dragologyZIndex={draggedId === `grip-${i}` ? "/1" : false}
        {...(open ? { style: { pointerEvents: "none" } } : { dragologyOnDrag: (() => d.closest([reopenDrop(s, i)]).withFloating().whenFar(s, { gap: 420 })) as never, style: { cursor: "grab" } })}>
        <rect width={g.w} height={g.h} rx={8} fill="#ffffff" fillOpacity={open ? 0 : inABin ? 1 : 0.01} stroke={open ? "none" : COL.muted} strokeWidth={1.2} />
        {inABin ? <text transform={translate(g.w / 2, g.h / 2 + 5)} textAnchor="middle" fontSize={13} fill={COL.muted}>↩ drag back</text> : null}
      </g>
    );
    if (!inABin) els.push(grip);
    els.push(<g id={`test-${i}`}>{drawCall(props, primeTestByFactorPairs, at(i), opts)}</g>);
    if (inABin) els.push(grip);
    else if (!open && draggedId !== `grip-${i}`)
      els.push(<g id={`open-${i}`} transform={translate(g.x + g.w / 2, g.y - 6)} style={{ pointerEvents: "none" }}><text textAnchor="middle" fontSize={15} fill={COL.muted} stroke="#ffffff" strokeWidth={4} paintOrder="stroke">↩ drag up to look again</text></g>);
  });
  s.ns.forEach((n, i) => {
    if (called(s, i)) return;
    const p = lineAt(i);
    const drag = () => d.closest([callDrop(s, i)]).withFloating().whenFar(s, { gap: 220 });
    // the same chain of transforms as the test's own card has (the frame's, then its own), so it moves across
    els.push(
      <g id={`line-${i}`} transform={`translate(${p.x} ${p.y}) scale(${KB})`}>
        <g id={`${at(i)}.card`} transform="translate(0 0) scale(0.78)" dragologyZIndex={draggedId === `${at(i)}.card` ? "/1" : false} dragologyOnDrag={drag as never} style={{ cursor: "grab" }}>
          <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
          <text transform={translate(CARD.w / 2, 33)} textAnchor="middle" fontSize={30} fontFamily="monospace" fill={COL.ink}>{n}</text>
        </g>
      </g>,
    );
  });
  return <g>{els}</g>;
};

/** The numbers whose tests said prime, once every number has a verdict. */
function result(s: PrimesAmongState): number[] | undefined {
  if (s.ns.length === 0 || s.ns.some((_, i) => verdictOf(s, i) === undefined)) return undefined;
  return [...new Set(s.ns.filter((_, i) => verdictOf(s, i) === "prime"))];
}

export const primesAmong: ComponentDef<PrimesAmongState> = {
  skill: "primes_among",
  start,
  draggable,
  moves,
  dragged,
  result,
  resultPieces: (s) => s.ns.flatMap((n, i) => (verdictOf(s, i) === "prime" ? [{ id: `${at(i)}.card`, value: n }] : [])),
  size: { w: 1095, h: 640 },
};
