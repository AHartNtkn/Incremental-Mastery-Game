// "Divide by one digit": a blind under every digit of the number. Each row of a blind is as many beads as the divisor,
// and pulling its bar down unrolls them. While the bar is held there are only the rows to count; once it is let go, the
// roller says how many there are and the bar how many beads are out. What is left is a tile set under the blind, then
// taken up in front of the next digit, where the two read as one number.
import { translate, type Svgx } from "dragology";
import { C, slot } from "../look";
import type { Drop, Inlet, Kind, Outlet, Rect, Ui } from "../table";

/** A tile: its digit, and which one of that digit's tiles it is. */
type Tile = { d: number; k: number };
type S = {
  /** The number divided, and the divisor. */
  n?: string;
  d?: string;
  /** The number was carried in, not given: until work starts, another may be carried in its stead. */
  carriedN?: boolean;
  carriedD?: boolean;
  /** How many rows each blind is pulled, one blind to a digit; null while its bar has not been pulled at all. */
  rows: (number | null)[];
  /** The tiles set down: "p2" is in front of the third digit, "l2" under its blind. */
  tiles: Record<string, Tile>;
  /** How many tiles of each digit have left the tray. */
  made: number[];
};

const asNumber = (v: unknown) => (v !== undefined && /^\d+$/.test(String(v)) ? String(v) : undefined);
const asDivisor = (v: unknown) => (v !== undefined && /^[1-9]$/.test(String(v)) ? String(v) : undefined);

// ---- where things are ----------------------------------------------------------------------------------------------
// The rack of digits stands at the side, so that the blinds have the height: a notch is 16, a finger's worth.
const TILE = { w: 32, h: 38 }, RACK = { x: 0, y: 52, w: 70, h: 200 }, RACK_PITCH = { x: 34, y: 39 };
const LEAD = 72, PITCH = 86, WIDEST = 500;
const NUM_Y = 2, ROLL_Y = 41, ROLL_H = 26, CLOTH_Y = 68, ROW = 16, BAR_H = 30, LEFT_Y = 261, H = 300;
/** The lowest notch: notch 0 is no rows, notch 9 nine of them. Above notch 0 is where the bar rests untouched. */
const TRAVEL = 10 * ROW;
const BEAD = 8;

function layout(s: S) {
  const count = s.n?.length ?? 0;
  const pitch = Math.min(PITCH, Math.floor((WIDEST - LEAD) / Math.max(1, count)));
  const w = LEAD + (count ? count * pitch : 190);
  const mid = (k: number) => LEAD + k * pitch + pitch / 2;
  return {
    w, pitch, mid,
    /** The place in front of digit k, and the digit itself. */
    pocket: (k: number): Rect => ({ x: mid(k) - TILE.w - 0.5, y: NUM_Y, ...TILE }),
    digitX: (k: number) => mid(k) + 0.5,
    left: (k: number): Rect => ({ x: mid(k) - TILE.w / 2, y: LEFT_Y, ...TILE }),
    supply: (d: number) => ({ x: RACK.x + 2 + (d % 2) * RACK_PITCH.x, y: RACK.y + 3 + Math.floor(d / 2) * RACK_PITCH.y }),
    divisor: { x: 19, y: NUM_Y, ...TILE },
    number: { x: LEAD, y: NUM_Y, w: w - LEAD, h: TILE.h },
  };
}
type Layout = ReturnType<typeof layout>;
/** Where a place is, "p2" or "l2". */
const placeRect = (l: Layout, at: string) => (at[0] === "p" ? l.pocket : l.left)(Number(at.slice(1)));
/** A box holds one digit, and is outlined as that: no wider than the tile. */
const zoneOf = (l: Layout, at: string): Rect => {
  const r = placeRect(l, at);
  return { x: r.x - 3, y: r.y - 1, w: r.w + 5, h: r.h + 2 };
};

// ---- the values ----------------------------------------------------------------------------------------------------
const columns = (s: S) => [...(s.n ?? "")].map((_, k) => k);
const places = (s: S) => columns(s).flatMap((k) => [`p${k}`, `l${k}`]);
const untouched = (s: S) => !Object.keys(s.tiles).length && s.rows.every((r) => r === null);
/** The rollers read off in a row: a blank one is nothing, so the figures either side of it close up. */
const quotient = (s: S) => s.rows.filter((r) => r !== null).join("").replace(/^0+(?=\d)/, "");
const tileId = (t: Tile) => `n${t.d}.${t.k}`;
const ready = (s: S) => s.n !== undefined && s.d !== undefined;

// ---- drops ---------------------------------------------------------------------------------------------------------
function drops(s: S): Drop<S>[] {
  const l = layout(s), out: Drop<S>[] = [];
  if (s.d !== undefined) {
    for (const k of columns(s)) {
      for (const r of [null, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) {
        if (r !== s.rows[k]) out.push({ piece: `bar${k}`, step: r === null ? "move" : { skill: "fits:abc" }, to: { ...s, rows: s.rows.map((x, i) => (i === k ? r : x)) } });
      }
    }
  }
  // a tile from the rack is set under a blind, as what is left there, or straight in front of the digit it goes on to
  for (let d = 0; d <= 9; d++) {
    const t = { d, k: s.made[d] };
    for (const at of places(s)) {
      out.push({
        piece: tileId(t), step: { skill: at[0] === "p" ? "bring.2" : "bring.1" }, zone: zoneOf(l, at),
        to: { ...s, tiles: { ...s.tiles, [at]: t }, made: s.made.map((m, i) => (i === d ? m + 1 : m)) },
      });
    }
  }
  // a tile set down goes on in front of a digit, under another blind, or back to the rack
  for (const [from, t] of Object.entries(s.tiles)) {
    const { [from]: _, ...rest } = s.tiles;
    for (const at of places(s)) {
      if (at === from) continue;
      // back under the blind it was taken up from, or from one blind to another, is putting it right
      const back = from[0] === "p" && at === `l${Number(from.slice(1)) - 1}`;
      out.push({
        piece: tileId(t), step: at[0] === "p" ? { skill: "bring.2" } : back ? "move" : { skill: "bring.1" },
        zone: zoneOf(l, at), to: { ...s, tiles: { ...rest, [at]: t } },
      });
    }
    out.push({ piece: tileId(t), step: "move", zone: RACK, to: { ...s, tiles: rest } });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const WOOD = { face: "#e8c48a", edge: "#8a5a24", deep: "#c99a5b", floor: "#f8ead0" };
const CLOTH = { face: "#e0f2fe", edge: "#38a3d1" };
const BEADS = "#0e6e8c";

/** A square with a figure in it: a digit of the number as it was given, or a tile the player has set down. */
function square(d: string | number, tile: boolean): Svgx {
  return (
    <g>
      <rect transform={translate(1, 2.5)} width={TILE.w} height={TILE.h} rx={7} fill={C.ink} fillOpacity={tile ? 0.2 : 0} />
      <rect width={TILE.w} height={TILE.h} rx={7} fill={tile ? "#dbeafe" : "#fffbeb"} stroke={tile ? C.accent : "#8f877f"} strokeWidth={1.6} />
      <text transform={translate(TILE.w / 2, TILE.h / 2 + 8.5)} textAnchor="middle" fontSize={24} fontWeight={700} fill={C.ink}>{String(d)}</text>
    </g>);
}

const figure = (text: string, x: number, y: number, size: number): Svgx =>
  <text transform={translate(x, y + size * 0.36)} textAnchor="middle" fontSize={size} fontWeight={700} fill={C.ink}>{text}</text>;

const rowsOfCloth = (cloth: number, y: number) => (
  <g transform={translate(0, y)}>
    <rect width={cloth} height={ROW} fill={CLOTH.face} />
    <path d={`M0.5 0V${ROW}M${cloth - 0.5} 0V${ROW}`} stroke={CLOTH.edge} strokeWidth={1.2} />
    <path d={`M2 ${ROW - 0.5}H${cloth - 2}`} stroke={CLOTH.edge} strokeWidth={0.8} strokeOpacity={0.55} />
  </g>);

/** The blind of column k: the cords it hangs on, the cloth unrolled so far, and the roller above. The first notch of
 *  cloth is its plain hem: no rows. */
function blind(s: S, l: Layout, k: number): Svgx {
  const d = Number(s.d ?? 0), rows = s.rows[k], wide = Math.min(9 * BEAD + 6, l.pitch - 7), x = l.mid(k) - wide / 2;
  const cloth = d * BEAD + 8;
  return (
    <g id={`blind${k}`}>
      <path transform={translate(l.mid(k), CLOTH_Y)} d={`M-28 0V${TRAVEL + BAR_H - 4}M28 0V${TRAVEL + BAR_H - 4}`} stroke="#d6c4a3" strokeWidth={1.5} strokeLinecap="round" />
      <g transform={translate(l.mid(k) - cloth / 2, CLOTH_Y)}>
        {rows === null ? null : <g id={`hem${k}`}>{rowsOfCloth(cloth, 0)}</g>}
        {Array.from({ length: rows ?? 0 }, (_, j) => (
          <g id={`row${k}.${j}`} transform={translate(0, (j + 1) * ROW)}>
            {rowsOfCloth(cloth, 0)}
            {Array.from({ length: d }, (_, i) => <circle transform={translate(4 + i * BEAD + BEAD / 2, ROW / 2)} r={3.6} fill={BEADS} />)}
          </g>))}
      </g>
      <g transform={translate(x, ROLL_Y)}>
        <rect width={wide} height={ROLL_H} rx={9} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        <path d={`M9 3V${ROLL_H - 3}M${wide - 9} 3V${ROLL_H - 3}`} stroke={WOOD.deep} strokeWidth={3} />
      </g>
    </g>);
}

/** Whether the piece is in the hand: the table lifts the one that is, and says so in its props. */
const inHand = (ui: Ui, id: string) => Boolean(ui.piece(id).dragologyZIndex);

/** The pull bar, with how many beads are out once it is let go. */
function bar(s: S, l: Layout, k: number, ui: Ui): Svgx {
  const rows = s.rows[k], w = 68, held = inHand(ui, `bar${k}`);
  const grip = (x: number) => <path d={`M${x} 10V20M${x + 4} 10V20`} stroke={WOOD.edge} strokeWidth={1.6} strokeLinecap="round" />;
  return (
    <g {...ui.piece(`bar${k}`)} transform={translate(l.mid(k) - w / 2, CLOTH_Y + (rows === null ? 0 : rows + 1) * ROW)}>
      <rect transform={translate(1, 2)} width={w} height={BAR_H} rx={10} fill={C.ink} fillOpacity={0.2} />
      <rect width={w} height={BAR_H} rx={10} fill={WOOD.deep} stroke={WOOD.edge} strokeWidth={1.6} />
      <rect transform={translate(16, 3)} width={w - 32} height={BAR_H - 6} rx={6} fill="#fffaf0" />
      {grip(6)}
      {grip(w - 10)}
      <g opacity={rows !== null && !held ? 1 : 0}>{figure(String((rows ?? 0) * Number(s.d)), w / 2, BAR_H / 2, 20)}</g>
      <path d={`M${w / 2 - 6} 12L${w / 2} 19L${w / 2 + 6} 12`} fill="none" stroke={WOOD.edge} strokeWidth={2.5} strokeLinecap="round" strokeLinejoin="round" opacity={rows === null && !held ? 1 : 0} />
    </g>);
}

/** An empty box: exactly a tile's size, for one digit. In gold where what it says can be carried off. */
const box = (gold: boolean): Svgx => (
  <rect transform={translate(1, 1)} width={TILE.w - 2} height={TILE.h - 2} rx={7} fill={gold ? C.warmFill : C.slot} stroke={gold ? C.warm : "#94a3b8"} strokeWidth={1.4} strokeDasharray="4 4" />);

function draw(s: S, ui: Ui): Svgx {
  const l = layout(s), cols = columns(s), last = cols.length - 1;
  const takeQuot = ui.can("quot");
  return (
    <g>
      <g id="rack">
        <rect transform={translate(RACK.x, RACK.y)} width={RACK.w} height={RACK.h} rx={10} fill={WOOD.face} stroke={WOOD.edge} strokeWidth={1.5} />
        {Array.from({ length: 10 }, (_, d) => <rect transform={translate(l.supply(d).x, l.supply(d).y)} width={TILE.w} height={TILE.h} rx={7} fill={WOOD.deep} />)}
      </g>
      {Array.from({ length: 10 }, (_, d) => {
        const id = tileId({ d, k: s.made[d] });
        return <g {...ui.piece(id)} transform={translate(l.supply(d).x, l.supply(d).y)}>{square(d, true)}</g>;
      })}
      {s.d === undefined
        ? <g id="slotD">{slot(l.divisor)}{figure("?", l.divisor.x + TILE.w / 2, NUM_Y + TILE.h / 2, 20)}</g>
        : <g id="divisor" transform={translate(l.divisor.x, NUM_Y)}>{square(s.d, false)}</g>}
      <path id="bracket" transform={translate(62, NUM_Y)} d={`M0 0Q13 ${TILE.h / 2} 0 ${TILE.h}`} fill="none" stroke={C.ink} strokeWidth={2.5} strokeLinecap="round" />
      {s.n === undefined
        ? <g id="slotN">{slot(l.number)}{figure("?", l.number.x + l.number.w / 2, NUM_Y + TILE.h / 2, 20)}</g>
        : null}
      {cols.map((k) => {
        const p = l.pocket(k), u = l.left(k);
        return (
          <g id={`col${k}`}>
            <g transform={translate(p.x, p.y)}>{box(false)}</g>
            <g transform={translate(l.digitX(k), NUM_Y)}>{square(s.n![k], false)}</g>
            {k === last ? null : <g transform={translate(u.x, u.y)}>{box(false)}</g>}
          </g>);
      })}
      {cols.length ? <g {...ui.piece("rem")} transform={translate(l.left(last).x, LEFT_Y)}>{box(ui.can("rem"))}</g> : null}
      {cols.length ? <rect id="beam" transform={translate(l.mid(0) - 42, ROLL_Y + ROLL_H / 2 - 3)} width={l.mid(last) - l.mid(0) + 84} height={6} rx={3} fill={WOOD.edge} /> : null}
      {cols.map((k) => blind(s, l, k))}
      <g {...ui.piece("quot")}>
        {cols.map((k) => (
          <g id={`q${k}`} transform={translate(l.mid(k) - 17, ROLL_Y + 2)}>
            <rect width={34} height={ROLL_H - 4} rx={6} fill={takeQuot ? C.warmFill : "#fffaf0"} stroke={takeQuot ? C.warm : WOOD.edge} strokeWidth={1.6} />
            <g opacity={s.rows[k] !== null && !inHand(ui, `bar${k}`) ? 1 : 0}>{figure(String(s.rows[k] ?? 0), 17, (ROLL_H - 4) / 2, 21)}</g>
          </g>))}
      </g>
      {s.d === undefined ? null : cols.map((k) => bar(s, l, k, ui))}
      {Object.entries(s.tiles).map(([at, t]) => {
        const r = placeRect(l, at);
        return <g {...ui.piece(tileId(t))} transform={translate(r.x, r.y)}>{square(t.d, true)}</g>;
      })}
    </g>);
}

function inlets(s: S): Inlet<S>[] {
  const l = layout(s), out: Inlet<S>[] = [];
  if (s.n === undefined || (s.carriedN && untouched(s))) {
    out.push({
      type: "number", zone: l.number,
      put: (v) => { const n = asNumber(v); return n === undefined ? s : { ...s, n, carriedN: true, rows: [...n].map(() => null) }; },
    });
  }
  if (s.d === undefined || (s.carriedD && untouched(s))) {
    out.push({
      type: "number", zone: l.divisor,
      put: (v) => { const d = asDivisor(v); return d === undefined ? s : { ...s, d, carriedD: true }; },
    });
  }
  return out;
}

export const shortDivision: Kind<S> = {
  kind: "short-division",
  name: "Divide by one digit",
  skills: {
    "fits:abc": "Pull a blind's bar down to the number of rows of the divisor that go into the number above it.",
    "bring.1": "Set a tile under a blind: what is left there.",
    "bring.2": "Take what is left up in front of a digit, so that the two read as the next number.",
  },
  start(g) {
    const n = asNumber(g.n), d = asDivisor(g.d);
    return { n, d, rows: [...(n ?? "")].map(() => null), tiles: {}, made: Array<number>(10).fill(0) };
  },
  size: (s) => ({ w: layout(s).w, h: H }),
  draw,
  drops,
  outlets: (s): Outlet[] => {
    if (!ready(s)) return [];
    const rem = s.tiles[`l${s.n!.length - 1}`];
    return [
      // while every roller is blank there is no quotient to take
      ...(quotient(s) ? [{ piece: "quot", type: "number", value: quotient(s) }] : []),
      { piece: rem ? tileId(rem) : "rem", type: "number", value: String(rem?.d ?? 0) },
    ];
  },
  inlets,
  card: (s) => `${s.n ?? "?"} ÷ ${s.d ?? "?"}`.slice(0, 22),
  samples: [
    { n: "52", d: "4" }, { n: "99999", d: "7" }, { n: "8", d: "9" }, { n: "1", d: "1" }, { n: "08", d: "3" },
    { n: "100", d: "9" }, { n: "90009", d: "9" }, { d: "3" }, { n: "63" },
  ],
};
