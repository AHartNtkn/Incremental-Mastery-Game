// The component of `factor_pairs` (grade 4): all the pairs of whole numbers whose product is a given number n.
// Notes 163 (the tests) and 169 (the framework).
//
// The picture: a number line from 0, with n flagged on it, and under it a ladder with one row for each number
// K that could be tried (1 up to 30, or up to n where n is smaller). Row K holds a K-rod. Rods laid end to end
// along the line make a train, and where the train ends against the flag n is what it is: short of it, on it,
// or past it. Nothing marks a row as one that fits; the flag and the line are the same for every row.
// Both factors of a pair are in the picture: K is the rod, the number of rods in the train is the other.
//
// The skill's own steps, each one drag (the skill's definition lists none; they are taken from the method: try
// a number K, and put down the pair it gives):
//   fp.rows  [n, K] -> m   "lay K-rods end to end along the line": pull the tab of row K to the right. The
//                          train gets m rods. Where n is small (n at most 81 and K at most 9) the step is the
//                          base's (division within the multiplication facts: the most rods of K that fit
//                          within n): the player chooses the row, the component lays the train, and every pull
//                          of that row leads to that one train. Otherwise the player supplies m by how far
//                          the tab is pulled (m = 1, 2, ... rods, one more than the line has room for at
//                          most), and the train is laid as given, short, exact or past the flag.
//   fp.keep  [n, K, m] -> [K, m]  "put the pair down": drag a train onto the shelf. The shelf then holds
//                          that pair. Never base: which trains to put down is the player's (every train can
//                          be dropped, whether or not it ends on the flag), and a pair is in the result only if
//                          it was put down.
// The result is the list of pairs on the shelf, as they were put down.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, type ComponentDef, type ComponentState, type Value } from "../framework";

type Ghost = { id: string; x: number; y: number };
export type FactorPairsState = ComponentState & {
  n: number;
  kmax: number; // rows: K = 1 .. kmax
  rods: number[]; // rods[K - 1]: the rods in row K's train, 0 before it is pulled
  shelf: [number, number][]; // the pairs put down, in order
  g?: Ghost;
};

// ---- layout ---------------------------------------------------------------------------------------------
const X0 = 90, LINE_W = 560, LINE_Y = 58;
const ROW_Y0 = 92;
const SHELF = { x: 700, y: 70, w: 180, h: 480 };
const KCAP = 30;

/** The most rods one pull can give in row K: one more than the line has room for. */
export const maxRods = (n: number, K: number) => Math.ceil(n / K) + 1;
const span = (s: FactorPairsState) => s.n + s.kmax; // units the line covers: room for a train to go past the flag
const unit = (s: FactorPairsState) => LINE_W / span(s);
const pitch = (s: FactorPairsState) => Math.min(17, 460 / s.kmax);
const rowY = (s: FactorPairsState, K: number) => ROW_Y0 + (K - 1) * pitch(s);

/** Whether a step on these values is the base's: division within the facts, for n at most 81 and K at most 9. */
export function isBase(rule: string, inputs: number[]): boolean {
  if (rule === "fp.rows") return inputs[0] <= 81 && inputs[1] <= 9;
  return false;
}

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): FactorPairsState {
  const n = g.n as number;
  const kmax = Math.min(n, KCAP);
  return begin("factor_pairs", { n, kmax, rods: new Array(kmax).fill(0) as number[], shelf: [] as [number, number][] });
}

// Where the step is base, every pull of the tab leads to the one train, and the tab is shown at the middle of the
// line, so that where it is drawn does not say where the train ends.
// ---- what each drop leads to (every target state is built with `own`) -----------------------------------
const tabX = (s: FactorPairsState, K: number, m: number) => X0 + m * K * unit(s) + 6;
const withGhost = (s: FactorPairsState, g: Ghost): FactorPairsState => ({ ...s, g });
const shelfPos = (s: FactorPairsState, i: number) => ({ x: SHELF.x + 14, y: SHELF.y + 38 + i * 30 });

/** The drops of row K's tab: where the step is base, the one train the rule gives; else m = 1 .. maxRods. */
export function pullDrops(s: FactorPairsState, K: number): FactorPairsState[] {
  const base = isBase("fp.rows", [s.n, K]);
  const [from, to] = base ? [Math.floor(s.n / K), Math.floor(s.n / K)] : [1, maxRods(s.n, K)];
  const out: FactorPairsState[] = [];
  for (let m = from; m <= to; m++) {
    const rods = s.rods.map((r, i) => (i === K - 1 ? m : r));
    out.push(withGhost(own(s, "fp.rows", [s.n, K], m, { rods }), { id: `tab-${K}`, x: base ? X0 + LINE_W / 2 : tabX(s, K, m), y: rowY(s, K) }));
  }
  return out;
}

/** The drop of row K's train onto the shelf (only where there is a train). */
export function keepDrops(s: FactorPairsState, K: number): FactorPairsState[] {
  const m = s.rods[K - 1];
  if (!m) return [];
  const p = shelfPos(s, s.shelf.length);
  return [withGhost(own(s, "fp.keep", [s.n, K, m], [K, m], { shelf: [...s.shelf, [K, m] as [number, number]] }), { id: `train-${K}`, x: p.x, y: p.y })];
}

function moves(s: FactorPairsState): FactorPairsState[] {
  const ks = Array.from({ length: s.kmax }, (_, i) => i + 1);
  return [...ks.flatMap((K) => pullDrops(s, K)), ...ks.flatMap((K) => keepDrops(s, K))];
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#e2e8f0", rodA: "#bfdbfe", rodB: "#93c5fd", rodLine: "#2563eb", flag: "#b45309" };

const draggable: Draggable<FactorPairsState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: FactorPairsState[]) => () => d.closest(cands).withFloating().whenFar(s, { gap: 70 }).onDrop((p: FactorPairsState) => ({ ...p, g: undefined }));
  const u = unit(s), ph = pitch(s), rh = Math.max(ph - 3, 6);
  const els: ReactElement[] = [];

  // the number line with n flagged
  els.push(<line id="line" x1={X0} x2={X0 + LINE_W} y1={LINE_Y} y2={LINE_Y} stroke={COL.line} strokeWidth={1.5} />);
  for (let v = 0; v <= span(s); v += span(s) > 120 ? 20 : 10)
    els.push(<line id={`tick-${v}`} x1={X0 + v * u} x2={X0 + v * u} y1={LINE_Y - 4} y2={LINE_Y + 4} stroke={COL.line} />);
  els.push(<text id="zero" transform={translate(X0, LINE_Y - 12)} textAnchor="middle" fontSize={13} fontFamily="monospace" fill={COL.muted}>0</text>);
  const fx = X0 + s.n * u;
  els.push(
    <g id="flag">
      <line x1={fx} x2={fx} y1={LINE_Y - 22} y2={ROW_Y0 + (s.kmax - 1) * ph + rh + 4} stroke={COL.flag} strokeWidth={1.5} strokeDasharray="5 4" />
      <text transform={translate(fx, LINE_Y - 28)} textAnchor="middle" fontSize={18} fontFamily="monospace" fill={COL.flag}>{s.n}</text>
    </g>,
  );

  // the shelf
  els.push(
    <g id="shelf">
      <rect transform={translate(SHELF.x, SHELF.y)} width={SHELF.w} height={SHELF.h} rx={8} fill="#f8fafc" stroke={COL.line} strokeDasharray="6 4" />
      <text transform={translate(SHELF.x + SHELF.w / 2, SHELF.y + 22)} textAnchor="middle" fontSize={14} fill={COL.muted}>pairs</text>
    </g>,
  );
  s.shelf.forEach(([K, m], i) => {
    const p = shelfPos(s, i);
    els.push(
      <text id={`kept-${i}`} transform={translate(p.x, p.y + 6)} fontSize={18} fontFamily="monospace" fill={COL.ink}>{K} × {m}</text>,
    );
  });

  // the ladder: a row for each K
  for (let K = 1; K <= s.kmax; K++) {
    const y = rowY(s, K), m = s.rods[K - 1];
    els.push(<line id={`row-${K}`} x1={X0} x2={X0 + LINE_W} y1={y + rh + 1.5} y2={y + rh + 1.5} stroke={COL.faint} />);
    els.push(<text id={`k-${K}`} transform={translate(X0 - 10, y + rh - 1)} textAnchor="end" fontSize={Math.min(13, rh + 1)} fontFamily="monospace" fill={COL.muted}>{K}</text>);
    // the train
    const ghost = s.g && s.g.id === `train-${K}` ? s.g : undefined;
    if (m > 0) {
      const rects: ReactElement[] = [];
      for (let i = 0; i < m; i++)
        rects.push(<rect transform={translate(i * K * u, 0)} width={K * u} height={rh} fill={i % 2 ? COL.rodB : COL.rodA} stroke={COL.rodLine} strokeWidth={ghost ? 0.5 : 1} />);
      const at = ghost ? { x: ghost.x, y: ghost.y - rh / 2 } : { x: X0, y };
      els.push(
        <g id={`train-${K}`} transform={translate(at.x, at.y)} dragologyZIndex={z(`train-${K}`)} dragologyOnDrag={spec(keepDrops(s, K)) as never} style={{ cursor: "grab" }}>
          <g transform={`scale(${ghost ? Math.min(1, 150 / (m * K * u)) : 1} 1)`}>{rects}</g>
        </g>,
      );
      if (!ghost) els.push(<text id={`m-${K}`} transform={translate(tabX(s, K, m) + 20, y + rh - 1)} fontSize={Math.min(13, rh + 1)} fontFamily="monospace" fill={COL.muted}>×{m}</text>);
    }
    // the tab at the end of the train
    const tid = `tab-${K}`;
    const pulled = s.g && s.g.id === tid ? s.g : undefined;
    const tp = pulled ?? { x: tabX(s, K, m), y };
    els.push(
      <g id={tid} transform={translate(tp.x, tp.y)} dragologyZIndex={z(tid)} {...(pulled ? {} : { dragologyOnDrag: spec(pullDrops(s, K)) as never })} style={{ cursor: "ew-resize" }}>
        <rect x={-6} width={14} height={rh} rx={3} fill="#e2e8f0" stroke={COL.line} />
        <text transform={translate(1, rh - 2)} textAnchor="middle" fontSize={Math.min(12, rh)} fill={COL.ink}>›</text>
      </g>,
    );
  }
  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<FactorPairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged: (to: FactorPairsState) => to.g!.id,
  result: (s) => (s.shelf.length ? s.shelf : undefined),
};
