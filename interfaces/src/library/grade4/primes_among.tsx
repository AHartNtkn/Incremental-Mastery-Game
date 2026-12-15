// The component of `primes_among` (grade 4): which of several whole numbers are prime, each prime listed once, or
// that none is. Notes 163 (the tests) and 169 (the framework).
//
// The method: take the numbers one at a time; for each, test it (the contained skill `prime_test_by_factor_pairs`,
// called, never copied: its component is drawn here whole); then keep the number if its test says prime. The
// picture: the given numbers as cards in a row along the top; a workbench in the middle, where the contained
// component is drawn; on the right two trays, "primes" and "not primes". A card is carried from the row to the
// workbench: that starts a test of that number, and the card is then the contained component's own number card
// (the number is shown once, as that card). The test is worked there, the card carried to its verdict bin. Then
// the card is carried on to a tray: the numbers in the "primes" tray are the result. A test left unfinished
// when the next is begun leaves its card in the row, still carriable to a tray.
//
// The skill's definition lists no own-step rules, so the step is decided here:
//   pa.collect   carry a tested number's card (the contained component's result piece, acted on directly) to the
//                "primes" tray or the "not primes" tray. inputs [n, verdict], verdict being the contained
//                component's result for that number when the card is carried ("prime", "composite", or none yet),
//                result "primes" or "not primes". Never base: it is the method's decision, reading the test's
//                outcome for each number, and the screen shows no tray as the right one. Right when the result is
//                "primes" exactly when n is prime. A card may be carried at any time, to either tray, again to the
//                other: the move is carried out as given.
// Not steps with a drag of their own: the tests (the contained component's), and stopping. Starting a test is the
// call: the card carried to the workbench.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, call, callResult, drawCall, own, type ComponentDef, type ComponentState, type Value } from "../framework";
import { primeTestByFactorPairs, verdictDrops, type PrimeTestPairsState } from "./prime_test_by_factor_pairs";

export type Tray = "primes" | "not primes";
export type PrimesAmongState = ComponentState & {
  ns: number[];
  called: number[]; // the indices of the numbers whose test was begun, in order
  trays: Record<Tray, number[]>; // the indices of the cards in each tray, in the order carried
  moved?: number; // the index of the card the last drop carried
};

export const COLLECT = "pa.collect";
const at = (i: number) => `t${i}`;
const cardId = (i: number) => `t${i}.card`;
const TRAYS: Tray[] = ["primes", "not primes"];

// ---- layout ---------------------------------------------------------------------------------------------
export const W = 1180, H = 660;
const BENCH = { x: 20, y: 78, k: 0.85 }; // the contained component's frame
const CARD = { w: 130, h: 62 }; // the contained component's number card
const ROW = { y: 12, x: 20, w: 1140 };
const TRAY_BOX: Record<Tray, { x: number; y: number; w: number; h: number }> = {
  primes: { x: 930, y: 78, w: 236, h: 270 },
  "not primes": { x: 930, y: 366, w: 236, h: 270 },
};
const many = (s: PrimesAmongState) => s.ns.length > 8;
const kCard = (s: PrimesAmongState) => (many(s) ? 0.55 : 0.72);

/** Where the card of number i waits in the row. */
const rowSlot = (s: PrimesAmongState, i: number) => {
  const pitch = Math.min(CARD.w * 0.72 + 12, ROW.w / s.ns.length);
  return { x: ROW.x + i * pitch, y: ROW.y, k: Math.min(kCard(s), (pitch - 8) / CARD.w) };
};
/** Where the j-th card of a tray sits. */
const traySlot = (s: PrimesAmongState, t: Tray, j: number) => {
  const k = kCard(s), cols = many(s) ? 3 : 2, b = TRAY_BOX[t];
  const pw = CARD.w * k + 6, ph = CARD.h * k + 6;
  return { x: b.x + 10 + (j % cols) * pw, y: b.y + 38 + Math.floor(j / cols) * ph, k };
};
const trayOf = (s: PrimesAmongState, i: number): Tray | undefined => TRAYS.find((t) => s.trays[t].includes(i));
const latest = (s: PrimesAmongState): number | undefined => s.called[s.called.length - 1];
/** Where card i is drawn when it is not in the workbench: its tray slot, or its row slot once a later test began. */
const placeOf = (s: PrimesAmongState, i: number) => {
  const t = trayOf(s, i);
  if (t) return traySlot(s, t, s.trays[t].indexOf(i));
  return latest(s) === i ? undefined : rowSlot(s, i);
};

const verdictOf = (s: PrimesAmongState, i: number): string | undefined =>
  s.calls[at(i)] ? (callResult(s, primeTestByFactorPairs, at(i)) as string | undefined) : undefined;

function start(g: Record<string, Value>): PrimesAmongState {
  return begin("primes_among", { ns: [...(g.ns as number[])], called: [] as number[], trays: { primes: [], "not primes": [] } as Record<Tray, number[]> });
}

// ---- what each drop leads to (every target state is built with `own` or `call`) ---------------------------
/** The drop of a number's card on the workbench: its test begun. */
export function callDrop(s: PrimesAmongState, i: number): PrimesAmongState {
  return call(s, primeTestByFactorPairs, at(i), { n: s.ns[i] }, { called: [...s.called, i], moved: i }, ["n"]);
}
/** The drops of a begun test's card to each tray it is not in. */
export function collectDrops(s: PrimesAmongState, i: number): PrimesAmongState[] {
  const here = trayOf(s, i);
  return TRAYS.filter((t) => t !== here).map((t) => {
    const trays = { primes: s.trays.primes.filter((x) => x !== i), "not primes": s.trays["not primes"].filter((x) => x !== i) };
    trays[t] = [...trays[t], i];
    return own(s, COLLECT, [s.ns[i], verdictOf(s, i) ?? null], t, { trays, moved: i });
  });
}
const uncalled = (s: PrimesAmongState) => s.ns.map((_, i) => i).filter((i) => !s.called.includes(i));

function moves(s: PrimesAmongState): PrimesAmongState[] {
  return [...uncalled(s).map((i) => callDrop(s, i)), ...s.called.flatMap((i) => collectDrops(s, i))];
}
function dragged(to: PrimesAmongState): string {
  const r = to.steps[to.steps.length - 1];
  return cardId(r.kind === "call" ? Number(r.at.slice(1)) : (to.moved as number));
}

const result = (s: PrimesAmongState): Value | undefined => {
  if (!s.trays.primes.length && !s.trays["not primes"].length) return undefined;
  return [...new Set(s.trays.primes.map((i) => s.ns[i]))];
};

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", faint: "#cbd5e1", tray: "#f8fafc" };

const draggable: Draggable<PrimesAmongState> = (props) => {
  const { state: s, d, draggedId } = props;
  const els: ReactElement[] = [];
  const z = (id: string) => (draggedId === id ? "/1" : false);

  // the row: an outline where each card waits, and the cards not yet tested
  s.ns.forEach((_, i) => {
    const p = rowSlot(s, i);
    els.push(<rect id={`slot-${i}`} transform={translate(p.x, p.y)} width={CARD.w * p.k} height={CARD.h * p.k} rx={8} fill="none" stroke={COL.faint} strokeDasharray="4 4" />);
  });
  // the workbench
  els.push(
    <g id="bench">
      <rect transform={translate(BENCH.x - 8, BENCH.y - 6)} width={896} height={512} rx={10} fill="none" stroke={COL.faint} strokeDasharray="6 5" />
    </g>,
  );
  for (const t of TRAYS) {
    const b = TRAY_BOX[t];
    els.push(
      <g id={`tray-${t}`} transform={translate(b.x, b.y)}>
        <rect width={b.w} height={b.h} rx={10} fill={COL.tray} stroke={COL.muted} strokeWidth={1.5} />
        <text transform={translate(12, 24)} fontSize={16} fill={COL.muted}>{t}</text>
      </g>,
    );
  }
  // each begun test: the latest at full size on the bench, earlier ones with only their cards showing
  s.called.forEach((i) => {
    const isLatest = latest(s) === i;
    const cardDrag = () => {
      const lifted = isLatest && !trayOf(s, i) ? verdictDrops(s.calls[at(i)] as PrimeTestPairsState).map((c) => ({ ...s, calls: { ...s.calls, [at(i)]: c } })) : [];
      return d.closest([...lifted, ...collectDrops(s, i)] as PrimesAmongState[]).withFloating().whenFar(s, { gap: 170 });
    };
    els.push(
      <g id={`work-${i}`}>
        {drawCall(props, primeTestByFactorPairs, at(i), {
          frame: isLatest ? BENCH : { x: BENCH.x, y: BENCH.y, k: 0.001 },
          carry: (id) => (id === "card" ? cardDrag : undefined),
          place: (id) => (id === "card" ? placeOf(s, i) : undefined),
        })}
      </g>,
    );
  });
  // a card not yet carried to the bench: carried there, its test begins
  for (const i of uncalled(s)) {
    const p = rowSlot(s, i);
    const drag = () => d.closest([callDrop(s, i)]).withFloating().whenFar(s, { gap: 420 });
    els.push(
      <g id={cardId(i)} transform={`translate(${p.x} ${p.y}) scale(${p.k})`} dragologyZIndex={z(cardId(i))} dragologyOnDrag={drag as never} style={{ cursor: "grab" }}>
        <rect width={CARD.w} height={CARD.h} rx={10} fill="#ffffff" stroke={COL.ink} strokeWidth={2} />
        <text transform={translate(CARD.w / 2, 44)} textAnchor="middle" fontSize={36} fontFamily="monospace" fill={COL.ink}>{s.ns[i]}</text>
      </g>,
    );
  }
  return <g>{els}</g>;
};

export const primesAmong: ComponentDef<PrimesAmongState> = {
  skill: "primes_among",
  start,
  draggable,
  moves,
  dragged,
  result,
  resultPieces: (s) => s.trays.primes.map((i) => ({ id: cardId(i), value: s.ns[i] })),
  size: { w: W, h: H },
};
