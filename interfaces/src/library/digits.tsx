// Choosing a digit: the one way it is done on every component. Subject-free.
//
// A rack holds a tile of every digit, 0 to 9, and never runs out. A tile is carried from the rack to a place that takes
// a digit. There it can be taken up again: to another place, or back to the rack. A tile let go on a full place takes
// it, and the one that lay there goes back to the rack. What a digit does in its place is the component's own affair.
//
// Use it only where the digit is a move: something the player tries, which the pieces then act on. Never use it to have
// a worked-out answer put into a blank: that is typing by drag ("No textbook questions", interfaces/README.md). If a
// digit laid here changes nothing but the place it lies in, the component needs another idea, one where the pieces
// themselves are brought to show the result.
//
// Tiles, not a dial: the digit is settled before it is put down, so nothing can be turned until it happens to fit, and
// the same move says which digit and where. A number of several digits is several places.
//
// A component keeps a `Digits` in its state, draws the rack with `rack` and each laid tile with `laidTile`, and gets
// every drop from `digitDrops`.
import { translate, type Svgx } from "dragology";
import { TILE, WOOD, tile } from "./look";
import type { Drop, Rect, Step, Ui } from "./table";

/** A tile: its digit, and its id as a piece. */
export type Tile = { d: number; id: string };
export type Digits = {
  /** The id of the tile of each digit now in the rack. */
  ids: string[];
  next: number;
  /** The tiles laid down, each by the name of its place. */
  laid: Record<string, Tile>;
};
/** A place that takes a digit. `step` says whose step it is to put digit `d` there, from the place `from` or from the
 *  rack; a tile from a place it can't come from gives none. */
export type DigitPlace = { name: string; zone: Rect; step(d: number, from?: string): Step | undefined };
/** What a drop did: the digit, where it came from and went to; the rack is no place. */
export type Moved = { d: number; from?: string; to?: string };

export const freshDigits = (): Digits => ({ ids: Array.from({ length: 10 }, (_, d) => `n${d}.0`), next: 1, laid: {} });

/** These tiles taken off their places, back to the rack. */
export function clearDigits(t: Digits, names: string[]): Digits {
  const ids = [...t.ids], laid = { ...t.laid };
  for (const n of names) if (laid[n]) { ids[laid[n].d] = laid[n].id; delete laid[n]; }
  return { ...t, ids, laid };
}
const lay = (t: Digits, name: string, x: Tile): Digits => {
  const free = clearDigits(t, [name]);
  return { ...free, laid: { ...free.laid, [name]: x } };
};

/** Every drop of every tile. `to` makes the component's state from the tiles as the drop leaves them.
 *  Tiles on the `settled` places stay where they are. */
export function digitDrops<S>(t: Digits, places: DigitPlace[], rackAt: Rect, to: (t: Digits, m: Moved) => S, settled: string[] = []): Drop<S>[] {
  const out: Drop<S>[] = [];
  t.ids.forEach((id, d) => {
    const left = { ...t, ids: t.ids.map((r, k) => (k === d ? `n${d}.${t.next}` : r)), next: t.next + 1 };
    for (const p of places) {
      const step = p.step(d);
      if (step) out.push({ piece: id, step, zone: p.zone, to: to(lay(left, p.name, { d, id }), { d, to: p.name }) });
    }
  });
  for (const [from, x] of Object.entries(t.laid)) {
    if (settled.includes(from)) continue;
    const { [from]: _, ...rest } = t.laid;
    for (const p of places) {
      const step = p.name === from ? undefined : p.step(x.d, from);
      if (step) out.push({ piece: x.id, step, zone: p.zone, to: to(lay({ ...t, laid: rest }, p.name, x), { d: x.d, from, to: p.name }) });
    }
    out.push({ piece: x.id, step: "move", zone: rackAt, to: to(clearDigits(t, [from]), { d: x.d, from }) });
  }
  return out;
}

// ---- the drawing ---------------------------------------------------------------------------------------------------
const PAD = 4, GAP = 3;
/** The rack's room: two tiles across and five down, or one row of ten. */
export type Across = 2 | 10;
export const rackSize = (across: Across) => ({ w: across * (TILE.w + GAP) - GAP + 2 * PAD, h: (10 / across) * (TILE.h + GAP) - GAP + 2 * PAD });
export const rackRect = (x: number, y: number, across: Across): Rect => ({ x, y, ...rackSize(across) });

/** The rack in its place, with its ten tiles in order. */
export function rack(t: Digits, ui: Ui, at: Rect, across: Across): Svgx {
  return (
    <g>
      <g id="digit-rack" transform={translate(at.x, at.y)}>
        <rect width={at.w} height={at.h} rx={10} fill="#d9b77f" stroke={WOOD.edge} strokeWidth={1.5} />
      </g>
      {t.ids.map((id, d) => (
        <g {...ui.piece(id)} transform={translate(at.x + PAD + (d % across) * (TILE.w + GAP), at.y + PAD + Math.floor(d / across) * (TILE.h + GAP))}>
          {tile(d)}
        </g>))}
    </g>);
}
/** A tile where it was laid, its top-left corner at (x, y); one that is settled lies flat. */
export const laidTile = (x: Tile, ui: Ui, at: { x: number; y: number }): Svgx => <g {...ui.piece(x.id)} transform={translate(at.x, at.y)}>{tile(x.d, TILE, ui.can(x.id))}</g>;
