// The component of `prime_test_by_factors` (grade 4): whether a whole number greater than 1 is prime or composite,
// by a method that also finds every number that divides it with no remainder. Notes 163 (the tests) and 169.
//
// The method: find all the factors of the number (the contained skill `factors`, called, never copied: its
// component is drawn here whole, and inside it `factor_pairs`), then look at what is in the list: only 1 and the
// number itself, prime; anything else too, composite. The picture: the number as a card. The player's first drop
// of it starts `factors`' own component in the frame on the left. Beside the frame two bins, "prime" and
// "composite", and the card; when the player has the list they carry the card to the bin they say it belongs
// in. The bin the card sits in is the result.
//
// The skill's definition lists no own-step rules (its method has `factors`, then one own step), so the step is
// decided here:
//   ptf.verdict   carry the number card to one of the two bins. inputs [n, listed] (listed: what `factors` has
//                 in its tray when the card is carried, in its order, [] if it was never called), result
//                 "prime" or "composite". Never base: it is the method's decision, reading the list for
//                 anything besides 1 and the number, and the screen shows neither the count of the list nor
//                 which bin is right. Right when listed is every factor of n once and the result is "prime"
//                 exactly when n has no factor besides 1 and itself. The card may be carried at any time (before
//                 the list is made, from a short list, again to the other bin): the verdict is carried out as
//                 it is given.
// Not a step with a drag: finding the factors (the contained component's, drawn and dragged inside it), and
// stopping.
// The caller's step is the one drop of the number card that starts `factors` on {n}.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, call, callResult, drawCall, own, type ComponentDef, type ComponentState, type Value } from "../framework";
import { factors } from "./factors";

export type Verdict = "prime" | "composite";
export type PrimeTestState = ComponentState & {
  n: number;
  verdict?: Verdict; // the bin the card sits in
};

export const VERDICT = "ptf.verdict";
const FAC = "fac";

// ---- layout ---------------------------------------------------------------------------------------------
const K = 0.85; // the contained component's scale
const EMBED = { x: 8, y: 20 };
const FRAME = { x: 8, y: 20, w: 900 * K, h: 500 * K };
const PX = 790;
const CARD = { w: 130, h: 62 };
const HOME = { x: PX + 40, y: 56 };
const BINS: Record<Verdict, { x: number; y: number; w: number; h: number }> = {
  prime: { x: PX, y: 170, w: 210, h: 120 },
  composite: { x: PX, y: 310, w: 210, h: 120 },
};
const cardAt = (v: Verdict | undefined) => (v ? { x: BINS[v].x + (BINS[v].w - CARD.w) / 2, y: BINS[v].y + 42 } : HOME);

/** The factors the contained component has in its tray, in its order ([] before it is called). */
const listedOf = (s: PrimeTestState): number[] => (callResult(s, factors, FAC) as number[] | undefined) ?? [];

function start(g: Record<string, Value>): PrimeTestState {
  return begin("prime_test_by_factors", { n: g.n as number });
}

/** The drop of the number card that starts the contained component. */
export function callDrop(s: PrimeTestState): PrimeTestState[] {
  return s.calls[FAC] ? [] : [call(s, factors, FAC, { n: s.n })];
}
/** The drops of the card into a bin: each bin it is not in. */
export function verdictDrops(s: PrimeTestState): PrimeTestState[] {
  if (!s.calls[FAC]) return [];
  return (["prime", "composite"] as Verdict[]).filter((v) => v !== s.verdict).map((v) => own(s, VERDICT, [s.n, listedOf(s)], v, { verdict: v }));
}
function moves(s: PrimeTestState): PrimeTestState[] {
  return [...callDrop(s), ...verdictDrops(s)];
}
function dragged(_to: PrimeTestState): string {
  return "ptf-card";
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", faint: "#cbd5e1", bin: "#f8fafc" };

const draggable: Draggable<PrimeTestState> = (props) => {
  const { state: s, d, draggedId } = props;
  const called = !!s.calls[FAC];
  const els: ReactElement[] = [];

  if (called) els.push(<g id="factors-work" transform={`translate(${EMBED.x} ${EMBED.y}) scale(${K})`}>{drawCall(props, factors, FAC)}</g>);
  else els.push(<rect id="ptf-frame" transform={translate(FRAME.x, FRAME.y)} width={FRAME.w} height={FRAME.h} rx={8} fill="none" stroke={COL.faint} strokeDasharray="6 5" />);

  for (const v of ["prime", "composite"] as Verdict[]) {
    const b = BINS[v];
    els.push(
      <g id={`ptf-bin-${v}`} transform={translate(b.x, b.y)}>
        <rect width={b.w} height={b.h} rx={10} fill={COL.bin} stroke={COL.muted} strokeWidth={1.5} />
        <text transform={translate(12, 24)} fontSize={16} fill={COL.muted}>{v}</text>
      </g>,
    );
  }

  const at = cardAt(s.verdict);
  const cands = called ? verdictDrops(s) : callDrop(s);
  // before the list is called for, any drop of the card starts it; after, the card goes to the bin it is nearest
  const drag = called ? () => d.closest(cands).withFloating().whenFar(s, { gap: 90 }) : () => d.closest(cands).withFloating().whenFar(s, { gap: 900 });
  els.push(
    <g id="ptf-card" transform={translate(at.x, at.y)} dragologyZIndex={draggedId === "ptf-card" ? "/1" : false} dragologyOnDrag={drag as never} style={{ cursor: "grab" }}>
      <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(CARD.w / 2, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
    </g>,
  );
  return <g>{els}</g>;
};

export const primeTestByFactors: ComponentDef<PrimeTestState> = {
  skill: "prime_test_by_factors",
  start,
  draggable,
  moves,
  dragged,
  result: (s) => s.verdict,
  size: { w: 1020, h: 470 },
};
