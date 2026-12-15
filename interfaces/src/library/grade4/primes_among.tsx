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
// Carrying the next card to the bench puts the bench's number away: its card, still the test's own card and
// still carried by the test's own drag, goes to the tally on the right (a row for "prime" lined up with the
// test's own prime bin, a row for "composite" lined up with its own composite bin, one column per number), or, if
// no verdict was given, back to its place in the row. The test's other pieces are put away with it (drawn at no
// size); carrying its card back to the bench slot brings the whole test back as it was left (a drop that belongs
// to no skill), and carrying it to the other row gives the other verdict as the test's own step records it. The skill's result is the numbers whose cards stand in the prime row.
//
// No own step, so nothing to judge here: the drops are the calls and reopenings (`call` and `move` records, which
// count for nothing) and the contained components' own. A given that is also a piece this component moves (each number's card) is left out of `shown`.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, call, callResult, drawCall, move, type CallOpts, type ComponentDef, type ComponentState, type Value } from "../framework";
import { primeTestByFactorPairs, verdictDrops, type PrimeTestPairsState, type Verdict } from "./prime_test_by_factor_pairs";

export type PrimesAmongState = ComponentState & {
  ns: number[];
  /** The index of the number on the bench: the last one called. */
  open?: number;
};

const at = (i: number) => `t${i}`;
const called = (s: PrimesAmongState, i: number) => s.calls[at(i)] !== undefined;
const verdictOf = (s: PrimesAmongState, i: number): Verdict | undefined => callResult(s, primeTestByFactorPairs, at(i)) as Verdict | undefined;

// ---- layout ---------------------------------------------------------------------------------------------
const KB = 0.8; // the bench: the contained component's scale
const BENCH = { x: 0, y: 0, k: KB };
const GONE = { x: 0, y: 0, k: 0.001 }; // a put-away bench
const KC = 0.9 * KB; // a card, as the contained component draws it at its slot
const CARD = { w: 130, h: 62 };
const SLOT = { x: 90 * 0.9 * KB, y: 36 * 0.9 * KB }; // where the test shows its number
const DX = 104;
const SHELF_X = 850;
const ROW: Record<Verdict, number> = { prime: 110 * KB + 46 * KB, composite: 270 * KB + 46 * KB }; // lined up with the test's bins
const LINE = { x: 24, y: 500 };
const lineAt = (i: number) => ({ x: LINE.x + i * DX, y: LINE.y });
const shelfAt = (v: Verdict, i: number) => ({ x: SHELF_X + 4 + i * DX, y: ROW[v] });

/** The number given as a list, under whatever name the problem gives it. */
function listOf(g: Record<string, Value>): number[] {
  const named = g.ns ?? g.numbers ?? g.xs ?? Object.values(g).find(Array.isArray);
  return (Array.isArray(named) ? named : Object.values(g)).map(Number);
}

function start(g: Record<string, Value>): PrimesAmongState {
  return begin("primes_among", { ns: listOf(g) });
}

/** The drop of number i's card on the bench: the call of the prime test on it. */
const callDrop = (s: PrimesAmongState, i: number): PrimesAmongState => call(s, primeTestByFactorPairs, at(i), { n: s.ns[i] }, { open: i });
/** The drop of a put-away number's card back on the bench: its test comes back into view, whole and as it was
 *  left. A drop that belongs to no skill (interfaces/README.md, "The interfaces"), so it is a `move`. */
export const reopenDrop = (s: PrimesAmongState, i: number): PrimesAmongState => move(s, { open: i });
function moves(s: PrimesAmongState): PrimesAmongState[] {
  return s.ns.flatMap((_, i) => (!called(s, i) ? [callDrop(s, i)] : s.open === i ? [] : [reopenDrop(s, i)]));
}
function dragged(to: PrimesAmongState): string {
  return `${at(to.open as number)}.card`;
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", faint: "#cbd5e1" };

const draggable: Draggable<PrimesAmongState> = (props) => {
  const { state: s, d, draggedId } = props;
  const els: ReactElement[] = [];
  // the bench slot, where a card is carried to be tested
  els.push(
    <g id="slot" transform={translate(SLOT.x, SLOT.y)}>
      <rect width={CARD.w * KC} height={CARD.h * KC} rx={8} fill="none" stroke={COL.faint} strokeWidth={2} strokeDasharray="6 5" />
    </g>,
  );
  s.ns.forEach((n, i) => {
    if (!called(s, i)) return;
    const opts: CallOpts = {
      frame: s.open === i ? BENCH : GONE,
      place: (id) => {
        if (id !== "card" || s.open === i) return undefined;
        const v = verdictOf(s, i);
        const p = v ? shelfAt(v, i) : lineAt(i);
        return { ...p, k: KC };
      },
      // a put-away card: back on the bench to reopen its test, or to either verdict row as the test's own step
      carry: (id) => {
        if (id !== "card" || s.open === i) return undefined;
        const lifted = verdictDrops(s.calls[at(i)] as PrimeTestPairsState).map((c) => ({ ...s, calls: { ...s.calls, [at(i)]: c } }));
        return () => d.closest([reopenDrop(s, i), ...lifted]).withFloating().whenFar(s, { gap: 120 });
      },
    };
    els.push(<g id={`test-${i}`}>{drawCall(props, primeTestByFactorPairs, at(i), opts)}</g>);
  });
  s.ns.forEach((n, i) => {
    if (called(s, i)) return;
    const p = lineAt(i);
    const drag = () => d.closest([callDrop(s, i)]).withFloating().whenFar(s, { gap: 220 });
    // the same chain of transforms as the test's own card has (the frame's, then its own), so it moves across
    els.push(
      <g id={`line-${i}`} transform={`translate(${p.x} ${p.y}) scale(${KB})`}>
        <g id={`${at(i)}.card`} transform="translate(0 0) scale(0.9)" dragologyZIndex={draggedId === `${at(i)}.card` ? "/1" : false} dragologyOnDrag={drag as never} style={{ cursor: "grab" }}>
          <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
          <text transform={translate(CARD.w / 2, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{n}</text>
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
  size: { w: 1560, h: 590 },
};
