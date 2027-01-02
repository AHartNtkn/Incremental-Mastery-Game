// Two probes that show amounts: paper strips, as long as a number says, and glasses, filled as far as a fraction says. They
// stand on a bench at the foot of the board (board.ts). The player drags the bench's clip onto a number, and what it says
// is laid there. It stays tied to that number, and changes when the number is written over.
//
// - Strips lie in lanes, all starting at the left and all to one scale. Clipping the same number again lays another behind
//   the first. A strip is dragged behind others to lay them end to end, or onto one that is longer to cut that much off it.
// - Glasses stand in a row. One is dragged onto another to pour them together.
//
// Neither ever writes a number that isn't on the board: what is left after a cut, and what is poured together, has no label,
// and poured glasses lose the marks of their parts. So they show how much there is, and what to call it is the player's.

/** An amount that stands on the board. `bottom` is how many parts a whole has, where it says so. */
export type Amount = { v: number; s: string; bottom?: number; mine?: boolean; /** Only amounts of one kind have one scale. */ kind?: number };
/** The k-th number of a line of the board; line 0 is the figure. */
export type Ref = { l: number; k: number };
/** One strip or glass: the number it is tied to, or in a walk, what it shows. */
export type Item = { at?: Ref; lay?: Amount; /** The unit the player chose for it. */ unit?: number; /** How much was cut off. */ less?: number; /** In a walk, which lane or set it came into. */ in?: number };
/** Strips that lie end to end, or glasses that were poured together. */
export type Groups = Item[][];
export type Kind = "strips" | "glasses";
export type Find = (i: Item) => Amount | undefined;
export type Rect = { x: number; y: number; w: number; h: number };
/** One strip or set of glasses, and where it is. */
export type Shown = Rect & { g: number; i: number; a: Amount; label: string; /** How long what was cut off it was. */ off?: number };

/** The bench's head, with its clip and what to do; the room a lane may take; and a glass with its label. */
export const HEAD = 40, LANE = 26, GLASS = 62;
const RIM = 8;
const UNDER = 20, WIDE = 42, THIN = 9, GAP = 16, EDGE = 8, END = 54, TINY = 1e-9;
/** A whole with more parts than this has no marks: they would be too close to see. */
const MARKS = 24;

export const HOW: Record<Kind, [string, string]> = {
  strips: ["Strips: drag the clip to a number", "Lay strips end to end, or cut one with another"],
  glasses: ["Glasses: drag the clip to a fraction", "Drag a glass onto another to pour them together"],
};

/** What is left of an item, once what was cut off is gone. */
export const left = (i: Item, find: Find) => { const a = find(i); return a && Math.max(0, a.v - (i.less ?? 0)); };
const sum = (g: Item[], find: Find) => g.reduce((t, i) => t + (left(i, find) ?? 0), 0);

/** How high what lies on the bench is, without its head. */
export function high(kind: Kind, groups: number, most: number) {
  return groups ? (kind === "glasses" ? RIM + GLASS + UNDER + 4 : Math.min(LANE, most / groups) * groups + EDGE) : 0;
}

/** Where everything lies in this room. */
export function places(kind: Kind, groups: Groups, find: Find, room: Rect): Shown[] {
  return kind === "strips" ? strips(groups, find, room) : glasses(groups, find, room).sets;
}

function strips(groups: Groups, find: Find, room: Rect): Shown[] {
  const lane = (room.h - EDGE) / Math.max(1, groups.length), long = new Map<number, number>();
  const kindOf = (g: Item[]) => (g[0] && find(g[0])?.kind) ?? 0;
  // what is cut off still counts, so that a cut shows as a shorter strip
  for (const g of groups) long.set(kindOf(g), Math.max(long.get(kindOf(g)) ?? TINY, g.reduce((t, i) => t + (find(i)?.v ?? 0), 0)));
  return groups.flatMap((items, g) => {
    const k = (room.w - 2 * EDGE - END) / long.get(kindOf(items))!;
    let x = room.x + EDGE;
    return items.flatMap((item, i) => {
      const a = find(item);
      if (!a) return [];
      const w = Math.max(3, left(item, find)! * k), s = { x, y: room.y + g * lane, w, h: lane - 3, g, i, a, label: item.less ? "" : a.s, off: (item.less ?? 0) * k };
      x += w;
      return [s];
    });
  });
}

/** How many glasses a set takes. More than four are drawn thin, but for the last one if it isn't full. */
const count = (v: number) => { const full = Math.floor(v + 1e-6), part = v - full > 1e-6 ? v - full : 0, thin = full > 4 ? full : 0; return { full, part, thin, wide: full + (part || !full ? 1 : 0) - thin }; };
function glasses(groups: Groups, find: Find, room: Rect) {
  const all = groups.map((g) => count(sum(g, find))), thins = all.reduce((t, c) => t + c.thin, 0), wides = all.reduce((t, c) => t + c.wide, 0);
  const free = room.w - 2 * EDGE - GAP * Math.max(0, groups.length - 1), wide = Math.min(WIDE, (free * (thins ? 0.6 : 1)) / Math.max(1, wides)), thin = thins ? Math.min(THIN, (free - wides * wide) / thins) : 0;
  let x = room.x + EDGE;
  const sets = groups.flatMap((items, g): Shown[] => {
    const a = items[0] && find(items[0]), w = all[g].thin * thin + all[g].wide * wide;
    if (!a) return [];
    const s = { x, y: room.y + RIM, w, h: GLASS, g, i: 0, a, label: items.length > 1 ? "" : a.s };
    x += w + GAP;
    return [s];
  });
  return { sets, all, wide, thin };
}

/** What a finger that has hold of this does when it lets go: `by` is how far it went, and `to` where it is. Strips that
 *  are taken bring those behind them along. `keep`: nothing can be put away. */
export function dropped(kind: Kind, groups: Groups, find: Find, room: Rect, held: Shown, by: [number, number], to: [number, number], keep = false): Groups {
  const all = groups.map((g) => g.map((i) => ({ ...i }))), { g, i } = held, done = (gs: Groups) => gs.filter((x) => x.length);
  const [x, y] = to, out = y < room.y - HEAD - 12 || y > room.y + room.h + LANE + 12 || x < room.x - 12 || x > room.x + room.w + 12;
  const shown = places(kind, groups, find, room);
  if (kind === "glasses") {
    if (out) return keep ? groups : done(all.map((o, k) => (k === g ? [] : o)));
    const on = shown.find((s) => s.g !== g && x > s.x - GAP / 2 && x < s.x + s.w + GAP / 2);
    if (!on || find(groups[on.g][0])?.kind !== held.a.kind) return groups;
    return done(all.map((o, k) => (k === on.g ? [...o, ...all[g]] : k === g ? [] : o)));
  }
  const moving = all[g].slice(i), stay = all.map((o, k) => (k === g ? o.slice(0, i) : o));
  if (out) return keep ? groups : done(stay);
  const lane = (room.h - EDGE) / groups.length, k = Math.floor((y - room.y) / lane);
  if (k >= groups.length) return done([...stay, moving]);
  if (k === g || k < 0) return groups;
  const there = shown.filter((s) => s.g === k), end = Math.max(...there.map((s) => s.x + s.w));
  if (!there.length || (there[0].a.kind ?? 0) !== (held.a.kind ?? 0)) return groups;
  if (x > end || held.x + by[0] > end - 24) return done(stay.map((o, n) => (n === k ? [...o, ...moving] : o)));
  const cut = there.find((s) => x <= s.x + s.w)!, take = sum(moving, find), item = all[k][cut.i], has = left(item, find)!;
  if (take > has + TINY) return groups;
  if (has - take < 1e-6) all[k].splice(cut.i, 1);
  else item.less = (item.less ?? 0) + take;
  return done(all);
}

/** A new one for the number clipped: strips of one number lie end to end, and amounts of one kind near each other. */
export function laid(kind: Kind, groups: Groups, find: Find, at: Ref): Groups {
  const same = (i: Item) => i.at?.l === at.l && i.at.k === at.k && !i.less, g = kind === "strips" ? groups.findIndex((o) => o.every(same)) : -1;
  const kin = groups.map((o) => find(o[0])?.kind === find({ at })?.kind), after = kin.lastIndexOf(true) + 1 || groups.length;
  return g < 0 ? [...groups.slice(0, after), [{ at }], ...groups.slice(after)] : groups.map((o, k) => (k === g ? [...o, { at, unit: o[0].unit }] : o));
}

const BLUE = "#8ecbff", GOLD = "#ffd166", INK = "#1c2b26", PALE = "#f4f1e6";
const rect = (x: number, y: number, w: number, h: number, fill: string, more = "") => `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${Math.max(0, w).toFixed(1)}" height="${Math.max(0, h).toFixed(1)}" fill="${fill}" ${more}/>`;
const words = (x: number, y: number, s: string, size: number, fill: string, anchor = "middle") => `<text class="board-label" x="${x.toFixed(1)}" y="${y.toFixed(1)}" font-size="${size}" fill="${fill}" text-anchor="${anchor}">${s}</text>`;

/** Everything on the bench. What is held is drawn where the finger has it. */
export function drawn(kind: Kind, groups: Groups, find: Find, room: Rect, held?: { s: Shown; by: [number, number] }): string {
  const shown = places(kind, groups, find, room), moves = (s: Shown) => !!held && s.g === held.s.g && s.i >= held.s.i;
  const glass = kind === "glasses" ? glasses(groups, find, room) : undefined;
  const one = (s: Shown) => {
    const hue = s.a.mine ? GOLD : BLUE, [dx, dy] = moves(s) ? held!.by : [0, 0], last = !shown.some((o) => o.g === s.g && o.i > s.i);
    let o: string;
    if (!glass) {
      const size = Math.min(15, s.h * 0.66), fits = s.label.length * size * 0.6 + 6 < s.w, y = s.y + s.h / 2 + size * 0.35;
      o = rect(s.x, s.y, s.w, s.h, hue, `stroke="${INK}" stroke-width="1.5"`) + (s.off && last ? rect(s.x + s.w, s.y + 1, s.off, s.h - 2, "none", `stroke="${hue}" stroke-width="1.2" stroke-dasharray="4 4" opacity=".7"`) : "") + (fits ? words(s.x + s.w / 2, y, s.label, size, INK) : last ? words(s.x + s.w + 4, y, s.label, size, PALE, "start") : "");
    } else {
      const c = glass.all[s.g], poured = groups[s.g].length > 1, bottom = s.a.bottom;
      o = rect(s.x, s.y - 4, s.w, s.h + UNDER, "transparent");
      let x = s.x;
      for (let n = 0; n < c.thin; n++, x += glass.thin) o += rect(x, s.y, glass.thin - (glass.thin > 4 ? 1.5 : 0.4), s.h, hue);
      for (let n = 0; n < c.wide; n++, x += glass.wide) {
        const fill = n + c.thin < c.full ? 1 : c.part, w = glass.wide - 5;
        const high = fill ? Math.max(2, s.h * fill) : 0;
        o += rect(x + 1.5, s.y + s.h - high, w - 3, high, hue);
        if (!poured && bottom && bottom > 1 && bottom <= MARKS) for (let m = 1; m < bottom; m++) o += `<path d="M${x.toFixed(1)} ${(s.y + (s.h * m) / bottom).toFixed(1)}h${(w * 0.36).toFixed(1)}" stroke="${m / bottom > 1 - fill + 1e-6 ? INK : PALE}" stroke-width="1.3"/>`;
        o += `<path d="M${x.toFixed(1)} ${s.y - 4}v${s.h + 4}h${w.toFixed(1)}v${-s.h - 4}" fill="none" stroke="${PALE}" stroke-width="2.2"/>`;
      }
      o += words(s.x + Math.max(0, s.w - 5) / 2, s.y + s.h + 16, s.label, Math.min(14, (s.w + GAP) / Math.max(1, s.label.length * 0.56)), PALE);
    }
    return `<g data-k="bit:${s.g}:${s.i}" transform="translate(${dx.toFixed(1)} ${dy.toFixed(1)})"${moves(s) ? ' opacity=".8"' : ""}>${o}</g>`;
  };
  return [...shown.filter((s) => !moves(s)), ...shown.filter(moves)].map(one).join("");
}
