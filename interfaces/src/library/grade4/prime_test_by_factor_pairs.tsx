// The component of `prime_test_by_factor_pairs` (grade 4): whether a whole number greater than 1 is prime or
// composite, by a method that also finds every factor pair of it, each listed once. Notes 163 and 169.
//
// The method: find the number's factor pairs (the contained skill `factor_pairs`, called, never copied: its
// component is drawn here whole), then look at the list: only 1 x n, prime; any other pair too, composite. The
// picture: `factor_pairs`' component, started on the number from the outset, and the number as a card where it
// would show it, the only place it shows (interfaces/README.md, "Built to be contained"). On the right two bins,
// "prime" and "composite"; the player carries the card to the bin they say it belongs in. The bin the card sits
// in is the result, and the card is the result piece a caller acts on.
//
// The skill's definition lists no own-step rules, so the step is decided here:
//   ptfp.verdict  carry the number card to one of the two bins. inputs [n, listed] (listed: the pairs on
//                 `factor_pairs`' shelf when the card is carried), result "prime" or "composite". Never base: it is
//                 the method's decision, reading the list for any pair besides 1 x n, and the screen shows neither
//                 the count of pairs nor which bin is right. Right when listed is every factor pair of n once and
//                 the result is "prime" exactly when the only pair is 1 x n. The card may be carried at any time:
//                 the verdict is carried out as given, wherever the list stands.
// The number is a piece this component moves (the card), so it is drawn here even when a caller's state lists "n"
// in `shown`: the caller draws its own copy only before calling. The contained `factor_pairs` only displays it, so
// it is called with it shown and doesn't draw it.
// Not a step with a drag: finding the pairs (the contained component's, drawn and dragged inside it), calling it
// (at the start), and stopping.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, call, callResult, drawCall, own, type ComponentDef, type ComponentState, type Value } from "../framework";
import { factorPairs, type Pair } from "./factor_pairs";

export type Verdict = "prime" | "composite";
export type PrimeTestPairsState = ComponentState & {
  n: number;
  verdict?: Verdict; // the bin the card sits in
};

export const VERDICT = "ptfp.verdict";
const FP = "fp";

// ---- layout ---------------------------------------------------------------------------------------------
const K = 0.9; // the contained component's scale
const EMBED = { x: 0, y: 0, k: K };
const PX = 830;
const CARD = { w: 130, h: 62 };
const HOME = { x: 90 * K, y: 36 * K, k: K }; // where `factor_pairs` would show its number
const BINS: Record<Verdict, { x: number; y: number; w: number; h: number }> = {
  prime: { x: PX, y: 110, w: 190, h: 130 },
  composite: { x: PX, y: 270, w: 190, h: 130 },
};
const cardAt = (v: Verdict | undefined) => (v ? { x: BINS[v].x + (BINS[v].w - CARD.w) / 2, y: BINS[v].y + 46, k: 1 } : HOME);

/** The pairs on the contained component's shelf. */
const listedOf = (s: PrimeTestPairsState): Pair[] => (callResult(s, factorPairs, FP) as Pair[] | undefined) ?? [];

function start(g: Record<string, Value>): PrimeTestPairsState {
  const s = begin("prime_test_by_factor_pairs", { n: g.n as number });
  return call(s, factorPairs, FP, { n: s.n }, {}, ["n"]);
}

/** The drops of the card into a bin: each bin it is not in. */
export function verdictDrops(s: PrimeTestPairsState): PrimeTestPairsState[] {
  return (["prime", "composite"] as Verdict[]).filter((v) => v !== s.verdict).map((v) => own(s, VERDICT, [s.n, listedOf(s)], v, { verdict: v }));
}
const moves = verdictDrops;
const dragged = (_to: PrimeTestPairsState): string => "card";

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", bin: "#f8fafc" };

const draggable: Draggable<PrimeTestPairsState> = (props) => {
  const { state: s, d, draggedId } = props;
  const els: ReactElement[] = [<g id="pairs-work">{drawCall(props, factorPairs, FP, { frame: EMBED })}</g>];
  for (const v of ["prime", "composite"] as Verdict[]) {
    const b = BINS[v];
    els.push(
      <g id={`bin-${v}`} transform={translate(b.x, b.y)}>
        <rect width={b.w} height={b.h} rx={10} fill={COL.bin} stroke={COL.muted} strokeWidth={1.5} />
        <text transform={translate(12, 24)} fontSize={16} fill={COL.muted}>{v}</text>
      </g>,
    );
  }
  // the card goes to the bin it is nearest when let go, or back where it was
  const at = cardAt(s.verdict);
  const drag = () => d.closest(verdictDrops(s)).withFloating().whenFar(s, { gap: 120 });
  els.push(
    <g id="card" transform={`translate(${at.x} ${at.y}) scale(${at.k})`} dragologyZIndex={draggedId === "card" ? "/1" : false} dragologyOnDrag={drag as never} style={{ cursor: "grab" }}>
      <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(CARD.w / 2, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
    </g>,
  );
  return <g>{els}</g>;
};

export const primeTestByFactorPairs: ComponentDef<PrimeTestPairsState> = {
  skill: "prime_test_by_factor_pairs",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => s.verdict,
  resultPieces: (s) => (s.verdict ? [{ id: "card", value: s.n }] : []),
  size: { w: 1040, h: 570 },
};
