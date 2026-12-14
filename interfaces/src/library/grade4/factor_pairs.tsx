// The component of `factor_pairs` (grade 4): all pairs of whole numbers whose product is a given whole number.
// Notes 163 (the tests) and 169 (the framework).
//
// The number is a heap of loose unit squares (a tray, scattered so that its look says nothing about its
// factors). On the bench beside it the player builds rectangles out of the heap and shelves the ones that use
// the whole heap. The result is the shelf: the pairs [width, rows] the player has filed.
//
// The skill's definition lists no own steps, so these are decided here from the method the skill is taught by
// (try 1, 2, 3 ...; each number that goes in evenly gives a pair with its partner; stop once the next number to
// try has passed the last partner found) and from what a learner of it can get wrong:
//   fp.try   pull the right edge of the frame out: the width, the number tried. The player supplies the width.
//            Inputs: the number last tried (0 at the start) and the last partner found (the number itself at the
//            start). Never base: which number to try next, and when to stop trying, is the method's, not an
//            arithmetic fact.
//   fp.rows  pull the bottom edge of the frame down: rows are dealt from the heap, `width` squares to a row. The
//            player supplies the number of rows. Inputs: the number and the width. This is the quotient (and,
//            with the heap left over or short, whether the width goes in evenly). Base, as `fact_quotient`, while
//            the width is 1 to 9 and the number is the width times a quotient 0 to 9: then wherever the pull ends
//            the component deals the rows the quotient gives. Otherwise the rows are the player's, and the
//            component deals exactly what was pulled (short of squares, the missing places stay empty).
//   fp.file  drag the block onto the shelf: the pair [width, rows] of the block as it stands is filed, whether or
//            not the block uses the heap exactly. The player supplies which block to file, and when.
// Nothing is judged here: a block that falls short or runs over is simply that block.
import type { ReactElement } from "react";
import type { Draggable } from "dragology";
import { translate } from "dragology";
import { begin, own, type ComponentDef, type ComponentState, type Value } from "../framework";

export type Pair = [number, number];
/** Where a dragged piece sits in a preview of a drop (cleared when the drop lands). `K`, `h`: the frame as the
 *  hand has pulled it, which on a base step is not where the drop lands. */
type Ghost = { id: string; x: number; y: number; K?: number; h?: number };
export type PairsState = ComponentState & {
  n: number;
  K: number; // width of the frame on the bench (0: none yet)
  h: number; // rows dealt into it
  tried: number; // the number last tried
  mate: number; // the last partner found: the rows of the latest block that used the heap exactly
  pairs: Pair[]; // the shelf
  g?: Ghost;
};

// ---- layout ---------------------------------------------------------------------------------------------
const TRAY = { x: 20, y: 80, w: 230, h: 490 };
const BX = 300, BY = 90, BW = 570, BH = 330; // the bench: the frame's corner and room
const SHELF = { x: 300, y: 450, w: 570, h: 135 };
const CARD = { w: 108, h: 40 };
const GRIP = 14;

/** Size of one unit square on the bench: from the number alone, so every width and row count up to the room can be pulled. */
const cell = (n: number) => Math.min(30, Math.max(3, BH / n));
const maxK = (n: number) => Math.min(n, Math.floor(BW / cell(n)));
const maxH = (n: number) => Math.min(n, Math.floor(BH / cell(n)));

/** Whether a step on these values is the base's: `fp.rows` is `fact_quotient` while the number is the width (1 to
 *  9) times a quotient 0 to 9. The other two are never base. */
export function isBase(rule: string, inputs: number[], result: number): boolean {
  if (rule !== "fp.rows") return false;
  const [n, K] = inputs;
  return K >= 1 && K <= 9 && result >= 0 && result <= 9 && n === K * result;
}

const shelfPos = (i: number) => ({ x: SHELF.x + 10 + (i % 5) * (CARD.w + 6), y: SHELF.y + 34 + Math.floor(i / 5) * (CARD.h + 6) });

// ---- the start ------------------------------------------------------------------------------------------
function start(g: Record<string, Value>): PairsState {
  const n = g.n as number;
  return begin("factor_pairs", { n, K: 0, h: 0, tried: 0, mate: n, pairs: [] as Pair[] });
}

const frame = (s: PairsState) => ({ K: s.g?.K ?? s.K, h: s.g?.h ?? s.h });
const used = (s: PairsState) => { const f = frame(s); return Math.min(s.n, f.K * f.h); };
const handleW = (s: PairsState, K: number, h: number) => ({ x: BX + K * cell(s.n) + 4, y: BY, h: Math.max(36, h * cell(s.n)) });
const handleH = (s: PairsState, K: number, h: number) => ({ x: BX, y: BY + h * cell(s.n) + 4, w: Math.max(36, K * cell(s.n)) });

// ---- what each drop leads to (every target state is built with `own`, so every drop is recorded) --------
/** The drops of the width handle: the frame pulled out to each width 1 .. maxK, its rows cleared. */
export function widthDrops(s: PairsState): PairsState[] {
  const out: PairsState[] = [];
  for (let K = 1; K <= maxK(s.n); K++) {
    const p = handleW(s, K, 0);
    out.push({ ...own(s, "fp.try", [s.tried, s.mate], K, { K, h: 0, tried: K }), g: { id: "hw", x: p.x, y: p.y, K, h: 0 } });
  }
  return out;
}

/** The drops of the row handle: 1 .. maxH rows dealt; where the step is base, the rows the quotient gives. */
export function rowDrops(s: PairsState): PairsState[] {
  const out: PairsState[] = [];
  if (s.K < 1) return out;
  const q = Math.floor(s.n / s.K);
  for (let h = 1; h <= maxH(s.n); h++) {
    const dealt = isBase("fp.rows", [s.n, s.K], q) ? q : h;
    const p = handleH(s, s.K, h);
    out.push({
      ...own(s, "fp.rows", [s.n, s.K], dealt, { h: dealt, mate: s.K * dealt === s.n ? dealt : s.mate }),
      g: { id: "hr", x: p.x, y: p.y, K: s.K, h },
    });
  }
  return out;
}

/** The drop of the block: the pair it is, filed; the frame is cleared. */
export function fileDrops(s: PairsState): PairsState[] {
  if (s.K < 1 || s.h < 1) return [];
  const at = shelfPos(s.pairs.length);
  return [{ ...own(s, "fp.file", [s.n, s.K, s.h], [s.K, s.h], { pairs: [...s.pairs, [s.K, s.h] as Pair], K: 0, h: 0 }), g: { id: "blk", x: at.x, y: at.y, K: s.K, h: s.h } }];
}

function moves(s: PairsState): PairsState[] {
  return [...widthDrops(s), ...rowDrops(s), ...fileDrops(s)];
}

// ---- drawing --------------------------------------------------------------------------------------------
const COL = { ink: "#0f172a", muted: "#64748b", line: "#94a3b8", faint: "#e2e8f0", tile: "#bfdbfe", tileLine: "#2563eb", grip: "#e2e8f0", shelf: "#f8fafc" };

/** A small pseudo-random generator, so that the heap is scattered the same way every time. */
function rng(seed: number) { let x = seed >>> 0 || 1; return () => { x = (Math.imul(x, 1664525) + 1013904223) >>> 0; return x / 4294967296; }; }

/** Where the heap's squares lie: slots of a loose grid, taken in a shuffled order, each nudged and turned a little. */
function heap(n: number): { x: number; y: number; r: number; s: number }[] {
  const sp = Math.min(40, Math.sqrt((TRAY.w * TRAY.h) / (1.5 * n)));
  const cols = Math.max(1, Math.floor(TRAY.w / sp)), rows = Math.max(1, Math.floor(TRAY.h / sp));
  const rand = rng(n * 7919 + 13);
  const slots = Array.from({ length: cols * rows }, (_, i) => i);
  for (let i = slots.length - 1; i > 0; i--) { const j = Math.floor(rand() * (i + 1)); [slots[i], slots[j]] = [slots[j], slots[i]]; }
  return slots.slice(0, n).map((k) => ({
    x: TRAY.x + (k % cols) * sp + sp / 2 + (rand() - 0.5) * sp * 0.25,
    y: TRAY.y + Math.floor(k / cols) * sp + sp / 2 + (rand() - 0.5) * sp * 0.25,
    r: (rand() - 0.5) * 40,
    s: sp * 0.72,
  }));
}

const draggable: Draggable<PairsState> = ({ state: s, d, draggedId }) => {
  const z = (id: string) => (draggedId === id ? "/1" : false);
  const spec = (cands: PairsState[]) => () => d.closest(cands).withFloating().whenFar(s, { gap: 80 }).onDrop((p: PairsState) => ({ ...p, g: undefined }));
  const els: ReactElement[] = [];
  const c = cell(s.n);
  const { K, h } = frame(s);
  const taken = used(s);

  // the heap: what is left of it
  els.push(<rect id="tray" transform={translate(TRAY.x - 8, TRAY.y - 8)} width={TRAY.w + 16} height={TRAY.h + 16} rx={10} fill={COL.shelf} stroke={COL.faint} strokeWidth={2} dragologyZIndex={-2} />);
  els.push(<text id="n" transform={translate(TRAY.x, 56)} fontSize={34} fontFamily="monospace" fill={COL.ink}>{s.n.toLocaleString("en-US")}</text>);
  heap(s.n).slice(0, s.n - taken).forEach((t, i) =>
    els.push(<rect id={`t-${i}`} transform={`${translate(t.x, t.y)} rotate(${t.r})`} x={-t.s / 2} y={-t.s / 2} width={t.s} height={t.s} rx={1.5} fill={COL.tile} stroke={COL.tileLine} strokeWidth={1} />),
  );

  // the bench
  els.push(<rect id="bench" transform={translate(BX - 10, BY - 10)} width={BW + 20} height={BH + 20} rx={10} fill="#ffffff" stroke={COL.faint} strokeWidth={2} dragologyZIndex={-2} />);

  // the block: the squares dealt into the frame, row by row; places the heap could not fill stay empty
  if (K >= 1) {
    const full = Math.floor(taken / K), rest = taken - full * K;
    const blockEls: ReactElement[] = [
      <rect width={K * c} height={Math.max(h, 1) * c} fill="transparent" stroke={COL.line} strokeWidth={1.5} strokeDasharray={h === 0 ? "5 4" : "3 3"} />,
    ];
    if (full > 0) blockEls.push(<rect id="full" pointerEvents="none" width={K * c} height={full * c} fill={COL.tile} stroke={COL.tileLine} strokeWidth={1.5} />);
    if (rest > 0) blockEls.push(<rect id="part" pointerEvents="none" y={full * c} width={rest * c} height={c} fill={COL.tile} stroke={COL.tileLine} strokeWidth={1.5} />);
    if (h > 0) {
      for (let i = 1; i < K; i++) blockEls.push(<line id={`gv-${i}`} pointerEvents="none" x1={i * c} x2={i * c} y1={0} y2={h * c} stroke={COL.tileLine} strokeWidth={0.6} strokeOpacity={0.7} />);
      for (let j = 1; j < h; j++) blockEls.push(<line id={`gh-${j}`} pointerEvents="none" x1={0} x2={K * c} y1={j * c} y2={j * c} stroke={COL.tileLine} strokeWidth={0.6} strokeOpacity={0.7} />);
    }
    const at = s.g?.id === "blk" ? { x: s.g.x, y: s.g.y } : { x: BX, y: BY };
    const spec2 = fileDrops(s).length ? spec(fileDrops(s)) : undefined;
    els.push(
      <g id="blk" transform={translate(at.x, at.y)} dragologyZIndex={z("blk")} {...(spec2 ? { dragologyOnDrag: spec2 as never } : {})} style={{ cursor: spec2 ? "grab" : "default" }}>
        {blockEls}
      </g>,
    );
  }

  // the two handles: the right edge (width) and, once there is a width, the bottom edge (rows)
  const hw = handleW(s, K, h);
  const wAt = s.g?.id === "hw" ? { x: s.g.x, y: s.g.y } : { x: hw.x, y: hw.y };
  els.push(
    <g id="hw" transform={translate(wAt.x, wAt.y)} dragologyZIndex={z("hw")} dragologyOnDrag={spec(widthDrops(s)) as never} style={{ cursor: "ew-resize" }}>
      <rect width={GRIP} height={hw.h} rx={5} fill={COL.grip} stroke={COL.line} strokeWidth={1.5} />
      <text transform={translate(GRIP / 2, hw.h / 2 + 5)} textAnchor="middle" fontSize={15} fill={COL.ink}>›</text>
    </g>,
  );
  if (K >= 1) {
    const hh = handleH(s, K, h);
    const hAt = s.g?.id === "hr" ? { x: s.g.x, y: s.g.y } : { x: hh.x, y: hh.y };
    els.push(
      <g id="hr" transform={translate(hAt.x, hAt.y)} dragologyZIndex={z("hr")} dragologyOnDrag={spec(rowDrops(s)) as never} style={{ cursor: "ns-resize" }}>
        <rect width={hh.w} height={GRIP} rx={5} fill={COL.grip} stroke={COL.line} strokeWidth={1.5} />
        <text transform={translate(hh.w / 2, GRIP / 2 + 5)} textAnchor="middle" fontSize={15} fill={COL.ink}>⌄</text>
      </g>,
    );
  }

  // the shelf: the pairs filed
  els.push(<rect id="shelf" transform={translate(SHELF.x - 10, SHELF.y - 10)} width={SHELF.w + 20} height={SHELF.h + 20} rx={10} fill={COL.shelf} stroke={COL.line} strokeWidth={2} strokeDasharray="6 4" dragologyZIndex={-2} />);
  s.pairs.forEach(([a, b], i) => {
    const p = shelfPos(i), box = 30, sc = Math.min(box / Math.max(a, 1), box / Math.max(b, 1));
    els.push(
      <g id={`pair-${i}`} transform={translate(p.x, p.y)}>
        <rect width={CARD.w} height={CARD.h} rx={6} fill="#ffffff" stroke={COL.line} />
        <rect transform={translate(5, 5)} width={a * sc} height={b * sc} fill={COL.tile} stroke={COL.tileLine} strokeWidth={1} />
        <text transform={translate(46, CARD.h / 2 + 6)} fontSize={17} fontFamily="monospace" fill={COL.ink}>{a} × {b}</text>
      </g>,
    );
  });

  return <g>{els}</g>;
};

export const factorPairs: ComponentDef<PairsState> = {
  skill: "factor_pairs",
  start,
  draggable,
  moves,
  dragged: (to: PairsState) => to.g!.id,
  result: (s) => (s.pairs.length ? s.pairs : undefined),
  size: { w: 900, h: 600 },
};
