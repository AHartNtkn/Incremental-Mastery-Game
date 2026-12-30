// Fold: a tray of wells on each side of a fold line, one marble for each filled square. The player folds by hand,
// carrying a marble over the line into the well it lands on, and then says yes or no. Nothing compares the sides:
// the wells only show where the marbles were put.
import { translate, type Svgx } from "dragology";
import { C, slot } from "../look";
import type { Drop, Givens, Kind, Rect, Ui } from "../table";

type Said = "yes" | "no";
export type Fold = {
  /** The picture, a string per row, as "110|010": left of the fold, then right; 1 is a filled square. */
  rows?: string[];
  /** Where each marble is now, by the well it started in (wells count along the rows). */
  at: Record<number, number>;
  said?: Said;
};

const WELL = 76, ACROSS = 80, DOWN = 84, GUTTER = 12, EDGE = 10, OVER = 8;
const PANEL = { gap: 20, w: 124, h: 176 }, SLOT = 80, TOKEN = 56;
const SAID: Said[] = ["yes", "no"];

/** A picture from a given or a carried value: rows with as many squares on one side of the fold as on the other. */
function picture(v: unknown): string[] | undefined {
  if (!Array.isArray(v) || !v.length || !v.every((r) => typeof r === "string" && /^[01]+\|[01]+$/.test(r))) return;
  const k = (v[0] as string).indexOf("|");
  return (v as string[]).every((r) => r.length === 2 * k + 1 && r.indexOf("|") === k) ? [...(v as string[])] : undefined;
}
const fresh = (rows: string[]): Record<number, number> =>
  Object.fromEntries([...rows.map((r) => r.replace("|", "")).join("")].flatMap((c, i) => (c === "1" ? [[i, i]] : [])));

/** Rows, and squares to each side. */
const shape = (s: Fold) => ({ n: s.rows?.length ?? 4, k: s.rows ? s.rows[0].indexOf("|") : 3 });

function frame(s: Fold) {
  const { n, k } = shape(s);
  const bw = 2 * EDGE + 2 * k * ACROSS - (ACROSS - WELL) + GUTTER, bh = 2 * EDGE + n * DOWN - (DOWN - WELL);
  const h = Math.max(bh + 2 * OVER, PANEL.h);
  const by = (h - bh) / 2, px = bw + PANEL.gap, py = (h - PANEL.h) / 2;
  const well = (i: number): Rect => {
    const r = Math.floor(i / (2 * k)), c = i % (2 * k);
    return { x: EDGE + c * ACROSS + (c >= k ? GUTTER : 0), y: by + EDGE + r * DOWN, w: WELL, h: WELL };
  };
  const slotAt: Rect = { x: px + (PANEL.w - SLOT) / 2, y: py + 24, w: SLOT, h: SLOT };
  const tray = (w: Said): Rect => ({ x: px + (w === "yes" ? 3 : PANEL.w - TOKEN - 3), y: py + 116, w: TOKEN, h: TOKEN });
  return { n, k, bw, bh, by, px, py, w: px + PANEL.w, h, well, slotAt, tray };
}

/** The marbles of one well sit side by side or in a square pile, small enough that each can be counted. */
function places(count: number): { x: number; y: number; r: number }[] {
  if (count === 1) return [{ x: 38, y: 44, r: 18 }];
  if (count === 2) return [{ x: 20, y: 44, r: 17 }, { x: 56, y: 44, r: 17 }];
  // three stand in a triangle, so that they are seen as three at a glance
  if (count === 3) return [{ x: 38, y: 27, r: 15 }, { x: 21, y: 57, r: 15 }, { x: 55, y: 57, r: 15 }];
  const side = Math.ceil(Math.sqrt(count)), step = side === 2 ? 32 : side === 3 ? 22 : side === 4 ? 17 : 14;
  const r = step / 2 - (side === 2 ? 1.5 : 0.5), rows = Math.ceil(count / side), mid = side === 2 ? 43 : 40;
  return Array.from({ length: count }, (_, i) => ({
    x: 38 + ((i % side) - (side - 1) / 2) * step, y: mid + (Math.floor(i / side) - (rows - 1) / 2) * step, r,
  }));
}

const marble = (r: number): Svgx => (
  <g>
    <circle transform={translate(r * 0.1, r * 0.18)} r={r} fill="#3f2a10" fillOpacity={0.25} />
    <circle r={r} fill="#134e4a" />
    <circle transform={translate(-r * 0.08, -r * 0.1)} r={r * 0.84} fill="#0f766e" />
    <circle transform={translate(-r * 0.18, -r * 0.22)} r={r * 0.56} fill="#14b8a6" />
    <circle transform={translate(-r * 0.36, -r * 0.4)} r={r * 0.2} fill="#f0fdfa" />
  </g>);

const token = (w: Said): Svgx => (
  <g>
    <circle r={TOKEN / 2} fill={C.warmFill} stroke={C.warm} strokeWidth={2.5} />
    <circle r={TOKEN / 2 - 6} fill="none" stroke={C.warm} strokeOpacity={0.35} strokeWidth={1.5} />
    <text transform={translate(0, 7)} textAnchor="middle" fontSize={21} fontWeight={800} fill={C.ink}>{w}</text>
  </g>);

const WOOD = { board: "#e9cc9b", rim: "#a97c45", well: "#d4ae74", shade: "#b98f55", mark: "#6b4a22", fold: "#4a2f14" };

/** Where a marble was before it was carried off: a mark of its place, plainly not a marble to be counted. */
const ghost: Svgx = <circle r={17} fill="#0f766e" fillOpacity={0.16} stroke="#0f766e" strokeOpacity={0.55} strokeWidth={2} strokeDasharray="5 4" />;

/** The path a moved marble took, from its home well: up, along a lane of its own, and into the well it is in. The
 *  lane goes by how far from the fold the marble started (`far`, 0 the nearest), so that moves mirroring each other
 *  nest and any others cross where they can be followed. It says where the marble came from and nothing else. */
function trail(from: Rect, to: Rect, far: number, leftward: boolean, out: number): Svgx {
  // marbles that came from the right run between the lanes of those from the left, so two never lie on each other
  const lane = from.y + 20 - 8 * far + (leftward ? 4 : 0);
  const x1 = from.x + WELL / 2, x2 = to.x + WELL / 2 + out, y1 = from.y + 27, y2 = to.y + (to.y < from.y ? 44 : 27);
  const dx = Math.sign(x2 - x1), dy = Math.sign(y2 - lane) || 1, r = Math.min(7, y1 - lane, Math.abs(y2 - lane));
  return (
    <path d={`M ${x1} ${y1} L ${x1} ${lane + r} Q ${x1} ${lane} ${x1 + dx * r} ${lane} L ${x2 - dx * r} ${lane} Q ${x2} ${lane} ${x2} ${lane + dy * r} L ${x2} ${y2}`}
      fill="none" stroke={WOOD.mark} strokeWidth={2} strokeLinecap="round" />);
}

function draw(s: Fold, ui: Ui): Svgx {
  const f = frame(s);
  const cells = Array.from({ length: f.n * 2 * f.k }, (_, i) => i);
  const inWell = new Map<number, number[]>();
  for (const [home, i] of Object.entries(s.at)) inWell.set(i, [...(inWell.get(i) ?? []), Number(home)]);
  const marbles = [...inWell].flatMap(([i, homes]) => {
    const w = f.well(i), p = places(homes.length);
    return homes.sort((a, b) => a - b).map((home, j) => ({ home, x: w.x + p[j].x, y: w.y + p[j].y, r: p[j].r }));
  }).sort((a, b) => a.home - b.home);
  const fold = EDGE + f.k * ACROSS + (GUTTER - (ACROSS - WELL)) / 2;
  return (
    <g>
      <rect id="board" transform={translate(1, f.by)} width={f.bw - 2} height={f.bh} rx={16} fill={WOOD.board} stroke={WOOD.rim} strokeWidth={2} />
      {s.rows ? cells.map((i) => {
        const w = f.well(i);
        return (
          <g id={`well-${i}`} transform={translate(w.x, w.y)}>
            <rect width={WELL} height={WELL} rx={18} fill={WOOD.shade} />
            <rect transform={translate(1.5, 4)} width={WELL - 3} height={WELL - 5.5} rx={16} fill={WOOD.well} />
          </g>);
      }) : (
        // no picture yet: the whole tray is one empty place that takes it
        <g id="missing" transform={translate(0, f.by)}>
          {slot({ x: EDGE, y: EDGE, w: f.bw - 2 * EDGE, h: f.bh - 2 * EDGE })}
          <text transform={translate(f.bw / 2, f.bh / 2 + 7)} textAnchor="middle" fontSize={20} fill={C.muted}>picture</text>
        </g>)}
      {s.rows ? <line id="fold" x1={fold} x2={fold} y1={f.by - OVER + 3} y2={f.by + f.bh + OVER - 3} stroke={WOOD.fold} strokeWidth={7} strokeLinecap="round" /> : null}
      {marbles.filter((m) => s.at[m.home] !== m.home).map((m) => {
        const from = f.well(m.home), to = f.well(s.at[m.home]), col = m.home % (2 * f.k), leftward = col >= f.k;
        const far = leftward ? col - f.k : f.k - 1 - col;
        // the ends fan outwards, so that marbles gathered in one well are still reached by separate lines
        const out = (s.at[m.home] % (2 * f.k) < f.k ? -1 : 1) * (far - (f.k - 1) / 2) * 8;
        return (
          <g id={`trail-${m.home}`} pointerEvents="none">
            <g transform={translate(from.x + WELL / 2, from.y + 44)}>{ghost}</g>
            {trail(from, to, far, leftward, out)}
          </g>);
      })}
      {marbles.map((m) => <g {...ui.piece(`m${m.home}`)} transform={translate(m.x, m.y)}>{marble(m.r)}</g>)}
      <text id="ask" transform={translate(f.px + PANEL.w / 2, f.py + 15)} textAnchor="middle" fontSize={17} fontWeight={700} fill={C.ink}>{f.n > 1 ? "Symmetric?" : "Match?"}</text>
      <g id="slot">{slot(f.slotAt)}</g>
      {SAID.map((w) => {
        const t = f.tray(w);
        return <circle id={`tray-${w}`} transform={translate(t.x + TOKEN / 2, t.y + TOKEN / 2)} r={TOKEN / 2} fill={C.slot} stroke={C.line} strokeWidth={1.5} />;
      })}
      {SAID.map((w) => {
        const z = s.said === w ? f.slotAt : f.tray(w);
        return <g {...ui.piece(w)} transform={translate(z.x + z.w / 2, z.y + z.h / 2)}>{token(w)}</g>;
      })}
    </g>);
}

function drops(s: Fold): Drop<Fold>[] {
  const f = frame(s), out: Drop<Fold>[] = [];
  const side = (i: number) => i % (2 * f.k) < f.k;
  for (const [key, now] of Object.entries(s.at)) {
    const home = Number(key), piece = `m${home}`;
    for (let i = 0; i < f.n * 2 * f.k; i++) {
      if (i !== now && side(i) !== side(home)) out.push({ piece, to: { ...s, at: { ...s.at, [home]: i } }, step: { skill: "fold.1", part: true }, zone: f.well(i) });
    }
    if (now !== home) out.push({ piece, to: { ...s, at: { ...s.at, [home]: home } }, step: "move", zone: f.well(home) });
  }
  for (const w of SAID) {
    if (s.said === w) out.push({ piece: w, to: { ...s, said: undefined }, step: "move", zone: f.tray(w) });
    // one row asks whether it matches; several ask whether every row does
    else out.push({ piece: w, to: { ...s, said: w }, step: { skill: f.n > 1 ? "symmetric.1" : "fold.1" }, zone: f.slotAt });
  }
  return out;
}

const PICTURES: Givens[] = [
  { rows: ["10|01", "01|10", "11|11", "00|00"] },
  { rows: ["111|111", "101|101", "010|010", "110|110"] },
  { rows: ["111|111", "111|111", "111|111", "111|111"] },
  { rows: ["100|001", "010|010", "001|100", "000|001"] },
  { rows: ["00|00", "00|00", "00|00", "00|00"] },
  { rows: ["110|110"] },
  { rows: ["10|01"] },
];

export const foldCheck: Kind<Fold> = {
  kind: "fold-check",
  name: "Fold",
  skills: {
    "fold.1": "carry a marble over the fold line into the well it lands on; on one row, then put yes or no in the slot",
    "symmetric.1": "on a picture of several rows, put yes or no in the slot",
  },
  start(givens) {
    const rows = picture(givens.rows);
    return rows ? { rows, at: fresh(rows) } : { at: {} };
  },
  size: (s) => { const f = frame(s); return { w: f.w, h: f.h }; },
  draw,
  drops,
  outlets: (s) => (s.said ? [{ piece: s.said, type: "yesno", value: s.said }] : []),
  inlets: (s) => {
    const f = frame(s);
    return [
      { type: "yesno", zone: f.slotAt, put: (v) => (v === "yes" || v === "no" ? { ...s, said: v } : s) },
      ...(s.rows ? [] : [{ type: "picture", zone: { x: 0, y: f.by, w: f.bw, h: f.bh }, put: (v: unknown) => { const rows = picture(v); return rows ? { ...s, rows, at: fresh(rows) } : s; } }]),
    ];
  },
  card: (s) => (s.rows ? `picture ${shape(s).n} × ${2 * shape(s).k}` : "no picture"),
  samples: PICTURES,
};
