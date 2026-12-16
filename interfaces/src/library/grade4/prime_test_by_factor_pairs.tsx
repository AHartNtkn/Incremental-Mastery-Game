// The component of `prime_test_by_factor_pairs` (grade 4): whether a whole number greater than 1 is prime or
// composite, by finding every factor pair of it and reading the list. Notes 163 (the tests) and 169 (the
// framework).
//
// The method has two parts. First its contained skill `factor_pairs` lists the pairs of the number: that
// skill's component is called once, at once (the number is the only thing there is to work on, so the call has
// no choice in it and no drag), and drawn whole, never copied; nothing of its work is done here. Then the
// player reads the list it left and says what the number is: prime when the only pair is 1 x the number,
// composite when there is another. That is the one own step of this skill.
//
// The picture: the number is a card that stands where the contained component would have shown it. The
// contained component's board and list of pairs fill the left; two bins, "prime" and "composite", stand on the right.
// The player carries the card to a bin; the card stays where it is let go and can be carried again. While it is
// held the rest of the screen keeps showing what it was, so nothing says what the drop leaves. Nothing is blocked
// (the card can go to a bin before the list is made, or on a list that is short) and nothing is coloured: the
// bins look the same whatever the list holds.
//
// Own step (the judge has no rule for this skill, so the rule is decided here, from the definition):
//   ptfp.verdict   carry the card to a bin. inputs [n, the pairs in the contained list, as they are], result
//                  "prime" or "composite" by the bin. Never base: it is read off the list by the player, with
//                  nothing on the screen telling which bin the list says. Right when the list holds every
//                  pair and the bin is "prime" exactly when that is the one pair 1 x n.
// The result is the verdict; the pieces that make it up are the card (`card`, which sits in the bin it was
// carried to) and the two bins (`bin-prime`, `bin-composite`), each drawn as a piece with an id, so a caller can
// place them.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, call, callResult, drawCall, own, type ComponentDef, type ComponentState, type Value } from "../framework";
import { factorPairs, type Pair } from "./factor_pairs";

export type Verdict = "prime" | "composite";
export type PrimeTestPairsState = ComponentState & {
  n: number;
  /** Where the card was last carried; none until it is. */
  verdict?: Verdict;
};

export const VERDICT = "ptfp.verdict";
const FP = "fp";

// ---- layout ---------------------------------------------------------------------------------------------
const K_FP = 0.78; // the contained component's scale
const CARD = { w: 130, h: 44 };
const K_CARD = K_FP;
/** Where the number's card waits: where the contained component would have drawn the number. */
const HOME = { x: 20 * K_FP, y: 4 * K_FP };
const BIN = { x: 780, w: 210, h: 140, y: { prime: 110, composite: 290 } as Record<Verdict, number> };
const cardAt = (v: Verdict | undefined) =>
  v ? { x: BIN.x + (BIN.w - CARD.w * K_CARD) / 2, y: BIN.y[v] + 56 } : HOME;

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PrimeTestPairsState {
  const n = g.n as number;
  // the number is drawn by the card here, so the contained component is told it is already shown
  return call(begin("prime_test_by_factor_pairs", { n }) as PrimeTestPairsState, factorPairs, FP, { n }, {}, ["n"]);
}

// ---- what each drop leads to (every target state is built with `own`) ------------------------------------
const pairsOf = (s: PrimeTestPairsState): Pair[] => (callResult(s, factorPairs, FP) as Pair[] | undefined) ?? [];

/** The drops of the card: to the "prime" bin, to the "composite" bin. Both are always there. */
export function verdictDrops(s: PrimeTestPairsState): PrimeTestPairsState[] {
  return (["prime", "composite"] as Verdict[]).map((v) => own(s, VERDICT, [s.n, pairsOf(s)], v, { verdict: v }));
}
const moves = verdictDrops;
const dragged = (): string => "card";

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#cbd5e1", bin: "#f1f5f9" };

const draggable: Draggable<PrimeTestPairsState> = (props) => {
  const { state: s, d, draggedId } = props;
  const els: ReactElement[] = [];

  // the contained skill's component, whole, where the number's card has been put in its place
  els.push(<g id="pairs">{drawCall(props, factorPairs, FP, { frame: { x: 0, y: 0, k: K_FP } })}</g>);

  // the two bins: the same, whatever the list holds
  (["prime", "composite"] as Verdict[]).forEach((v) => {
    els.push(
      <g id={`bin-${v}`} transform={translate(BIN.x, BIN.y[v])}>
        <rect width={BIN.w} height={BIN.h} rx={12} fill={COL.bin} stroke={COL.line} strokeWidth={1.5} />
        <text transform={translate(BIN.w / 2, 30)} textAnchor="middle" fontSize={20} fill={COL.muted}>{v}</text>
      </g>,
    );
  });

  // where the card waits, and the card itself: the number, carried to a bin
  els.push(
    <g id="home" transform={translate(HOME.x, HOME.y)}>
      <rect width={CARD.w * K_CARD} height={CARD.h * K_CARD} rx={9} fill="none" stroke={COL.faint} strokeWidth={2} strokeDasharray="6 5" />
    </g>,
  );
  const at = cardAt(s.verdict);
  const drag = () => d.closest(verdictDrops(s)).whenFar(s, { gap: 220 }).withFloating();
  els.push(
    <g id="card" transform={`translate(${at.x} ${at.y}) scale(${K_CARD})`} dragologyZIndex={draggedId === "card" ? "/1" : false} dragologyOnDrag={drag as never} style={{ cursor: "grab" }}>
      <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
      <text transform={translate(CARD.w / 2, 33)} textAnchor="middle" fontSize={30} fontFamily="monospace" fill={COL.ink}>{s.n}</text>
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
  resultPieces: (s) => (s.verdict ? [{ id: "card", value: s.verdict }, { id: `bin-${s.verdict}`, value: s.verdict }] : []),
  size: { w: 1000, h: 550 },
};
