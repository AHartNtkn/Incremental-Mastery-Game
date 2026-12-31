// Day-moon gazing on the roof of lowest.2, the pencil tower. One takes hold of the Peekaway Spyglass, swings it up at the
// sky and down again to their own eye, while a friend leans on the Lookout Rail right in front of the glass. A round
// picture pops up: a big pale hairy moon. The moon opens an eye and blinks. Down comes the glass, the two look at each
// other, change places, and now the picture is the first one's nose, very big.
//
// The spyglass moves, so it is covered with the roof behind it (ROOF) and drawn again: at rest as it was (GLASS), in use
// by whoever stands at the eyepiece (`glass`). Both are pixels copied exactly from lowest.2's building.png with
// roof-rail.png, and spyglass.png: columns 118..128, rows 37..48 of the building's canvas.
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { C45, line, px, round, stamp, type Spot } from "../../../../../src/life/pixels";

const LOOP = 432;
/** building.json's place for seat 0, the rail; seat 1 is at the eyepiece. */
const AT = [-1.9, 2.4, 6.84];
const SEATS: { x: number; y: number; face: Face }[] = [{ x: 0, y: 0, face: 0 }, { x: 1.6, y: -.8, face: 3 }];
const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const within = (k: number, list: [number, number][]) => list.some(([a, b]) => a <= k && k < b);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

// The story is told twice, the second time with places changed: [the glass is taken, put down] each time.
const TURNS: [number, number][] = [[16, 176], [236, 372]];
const held = (k: number) => TURNS.findIndex(([a, b]) => k >= a && k < b);
/** The first swaps them over, the second swaps them back. */
const SWAPS: [number, number][] = [[196, 232], [388, 424]];

// ---- where pieces stand: each draws in the building's own pixels (column from its middle, row up from its ground)
const piece = (x: number, y: number, dots: (k: number) => Dot[]) => {
  const c0 = round(x * 10), r0 = Math.round((y + AT[2]) / .1 * C45);
  return {
    x: x - AT[0], y: y - AT[1],
    draw: (_s: Solids, k: number) => dots(mod(k, LOOP)).map(([a, b, c, colour]): Dot => px(Math.floor(a * 10) - c0, Math.floor((b + c) * C45 * 10) - r0, colour)),
  };
};

// ---- the roof behind the spyglass, and the spyglass as it was
const COL = -22, ROW = 70;
const ROOF = ["..aa.......", "aaaaa......", "aaaaa......", "aaaaaa.....", "aaaaaaa....", "...aaaaaab.", "...aaaaabb.", "..aaaaaaabc", ".aadaaaaabc", ".aaaaaaaaab", "..aaa.aaaa.", "...aa.a...."];
const ROOFS = { a: "#5b86c2", b: "#3d6db5", c: "#d7ae76", d: "#2f4f98" };
const GLASS = ["..ab.......", "aacdb......", "acddb......", "eddddb.....", "bbbdddb....", "...bdddbff.", "...ggdddhf.", "..ggggbghij", ".kglggighij", ".ggfggfggii", "..lll.llll.", "...ll.l...."];
const GLASSES = { a: "#a57c5f", b: "#724f40", c: "#ffeea2", d: "#e4bd83", e: "#a48976", f: "#2f4f98", g: "#10142b", h: "#0d021e", i: "#1e3986", j: "#8d7165", k: "#4c3d48", l: "#3d6db5" };

// ---- the spyglass in use
/** How far it points up from level toward the left, in degrees, from when it is taken (t frames ago, `left` to go). */
function aim(t: number, left: number) {
  if (left < 16) return mix(45, 20, ease(left, 6, 16));
  if (t < 22) return mix(45, 68, ease(t, 4, 22));
  if (t < 34) return mix(68, 22, ease(t, 22, 34));
  if (t < 44) return mix(22, 40, ease(t, 34, 44));
  return mix(40, 20, ease(t, 44, 54));
}
/** Its eyepiece, in the building's pixels, when it is down at someone's eye. */
const EYE_COL = -6;
const glass = (k: number): Hold => (_s, p) => {
  const i = held(k), [from, to] = TURNS[i], t = k - from, left = to - k;
  // From how it stood (by the pivot) to the height of this one's eye, and back before letting go.
  const up = Math.min(ease(t, 4, 24), ease(left, 2, 18)), a = aim(t, left) * Math.PI / 180, cos = Math.cos(a), sin = Math.sin(a);
  const eye = Math.max(63, 60 + Math.floor(((p.eyeline ?? 1.3) + p.up) * C45 * 10));
  const pc = round(mix(-17, EYE_COL - 4, up)), pr = round(mix(65, eye, up));
  // The building's own (c, r) as dots of this one's picture, whose foot is at column -3, row 60.
  const m: Dot[] = [], put = (c: number, r: number, colour: string) => m.push(px(c + 3, r - 60, colour));
  const leg = (c: number, colour: string) => {
    for (const [x, y] of line([pc, pr - 1], [c, 59])) put(x, y, colour);
  };
  leg(-19, "#10142b"); leg(-12, "#10142b"); leg(-15, "#1e3986");
  // The tube, by how far along it (toward the wide end) and across it each pixel is.
  const cells = new Map<string, [number, number, string]>();
  for (let c = pc - 10; c <= pc + 9; c++) for (let r = pr - 9; r <= pr + 10; r++) {
    const x = c - pc, y = r - pr, s = -x * cos + y * sin, n = y * cos + x * sin;
    const half = s < -2 ? 1.1 : s < 3 ? 1.7 : 2.6;
    if (s < -4.4 || s > 6.5 || Math.abs(n) > half) continue;
    const colour = s < -2 ? "#10142b" : s > 5.4 ? (n > 0 ? "#faf3e0" : "#b0d3db") : n > half * .35 ? "#ffeea2" : n > -half * .4 ? "#e4bd83" : "#a57c5f";
    cells.set(`${c},${r}`, [c, r, colour]);
  }
  for (const [c, r] of [...cells.values()]) for (const [x, y] of [[c - 1, r], [c + 1, r], [c, r - 1], [c, r + 1]]) if (!cells.has(`${x},${y}`)) put(x, y, "#724f40");
  for (const [c, r, colour] of cells.values()) put(c, r, colour);
  return m;
};

// ---- the round picture of what they see
const MID: Spot = [8, 92], RADIUS = 13;
/** [when it opens, when it has closed] */
const SHOWN: [number, number][] = [[72, 160], [296, 358]];
function view(k: number): Dot[] {
  const i = SHOWN.findIndex(([a, b]) => k >= a && k < b);
  if (i < 0) return [];
  const [a, b] = SHOWN[i], grown = Math.min(ease(k, a, a + 12), 1 - ease(k, b - 8, b));
  const m: Dot[] = [], R = RADIUS * grown, [mc, mr] = MID;
  const disc = (c0: number, r0: number, rx: number, ry: number, colour: string, clip = R - .6) => {
    for (let c = Math.floor(c0 - rx); c <= c0 + rx; c++) for (let r = Math.floor(r0 - ry); r <= r0 + ry; r++)
      if (((c - c0) / rx) ** 2 + ((r - r0) / ry) ** 2 <= 1 && Math.hypot(c - mc, r - mr) <= clip) m.push(px(c, r, colour));
  };
  const ball = (c: number, r: number, rad: number) => { disc(c, r, rad + 1, rad + 1, "#233461", 99); disc(c, r, rad, rad, "#faf3e0", 99); };
  // Two puffs from the spyglass to the picture.
  if (k >= a + 2) ball(-3, 74, 1.4);
  if (k >= a + 5) ball(1, 78, 2.2);
  if (R < 2) return m;
  disc(mc, mr, R + 1.3, R + 1.3, "#233461", 99);
  disc(mc, mr, R + .3, R + .3, "#faf3e0", 99);
  if (i === 0) {
    disc(mc, mr, R - .6, R - .6, "#5b86c2");
    if (grown < .95) return m;
    // Hairs, stirring, then the moon over their roots.
    const stir = round(Math.sin(2 * Math.PI * k / 36));
    for (let h = 0; h < 12; h++) {
      const g = 2 * Math.PI * (h + .25) / 12, at = (d: number, bend: number): Spot => [mc + round(Math.cos(g + bend) * d), mr + round(Math.sin(g + bend) * d)];
      const bend = (h % 2 ? .3 : -.3) + stir * .08, long = h % 3 ? 11.8 : 10.6;
      for (const [c, r] of [...line(at(6, 0), at(9.5, 0)), ...line(at(9.5, 0), at(long, bend))]) m.push(px(c, r, "#4e2c2f"));
    }
    disc(mc, mr, 7.8, 7.8, "#c8c1c8");
    disc(mc - .6, mr + .6, 7.1, 7.1, "#faf3e0");
    // Three stiff ones on its very face.
    for (const [c, r, x] of [[-3, 1, -1], [2, 3, 1], [1, -4, -1]]) for (const [i, j] of [[0, 0], [0, 1], [x, 2], [x, 3]]) if (k < 114) m.push(px(mc + c + i, mr + r + j, "#8d7165"));
    const open = bump(k, 114, 122, 200, 201), shut = within(k, [[130, 134], [141, 144]]);
    for (const [c, r, x, y] of [[-4, -2, 1.8, 1.4], [3, -2, 2, 1.6], [4, 3, 1.1, 1]]) if (!open) disc(mc + c, mr + r, x, y, "#c8c1c8");
    if (open > 0) {
      const h = shut ? 0 : 4.3 * open;
      if (h < 1) {
        // Shut: a lid's curve with lashes.
        for (let x = -6; x <= 6; x++) m.push(px(mc + x, mr - (Math.abs(x) < 4 ? 1 : 0), "#4e2c2f"));
        for (const x of [-4, 0, 4]) m.push(px(mc + x, mr - 2, "#4e2c2f"), px(mc + x, mr - 3, "#4e2c2f"));
      } else {
        disc(mc, mr, 7, h + 1, "#4e2c2f");
        disc(mc, mr, 5.8, h, "#ffffff");
        const look = k < 126 ? 0 : -1;
        disc(mc + look, mr, 3.2, Math.min(3.2, h), "#3d6db5");
        disc(mc + look, mr, 1.7, Math.min(1.7, h), "#10142b");
        if (h > 2) m.push(px(mc + look - 1, mr + 1, "#ffffff"), px(mc + look - 2, mr + 1, "#ffffff"));
      }
    }
    return m;
  }
  // The first one's nose: a face far too close, two little eyes at the very top.
  disc(mc, mr, R - .6, R - .6, "#e4bd83");
  if (grown < .95) return m;
  const flare = within(k, [[322, 329], [336, 343]]) ? 1 : 0;
  const nose = (grow: number, colour: string) => {
    for (let r = -2; r <= 11; r++) disc(mc, mr + r, mix(3.6, 2, span(r, -2, 11)) + grow, .6, colour);
    disc(mc, mr - 3, 6 + grow, 5.6 + grow, colour);
    for (const side of [-1, 1]) disc(mc + side * (6 + flare), mr - 4, 3.6 + grow, 3.8 + grow, colour);
  };
  nose(1, "#9e3443");
  nose(0, "#d89898");
  disc(mc - 1.5, mr - 1, 3, 2.6, "#eeada4");
  disc(mc - 1.5, mr + 6, .8, 3, "#eeada4");
  for (const side of [-1, 1]) {
    disc(mc + side * (3.6 + flare * .6), mr - 6, 2 + flare * .6, 1.4 + flare * .7, "#4e2c2f");
    const blink = within(k, [[318, 321], [346, 349]]);
    for (const [c, r] of blink ? [[0, 0], [1, 0], [2, 0]] : [[0, 0], [1, 0], [0, 1], [1, 1]]) m.push(px(mc + side * 6 - (side > 0 ? 1 : 0) + c, mr + 6 + r, "#230820"));
  }
  return m;
}

// ---- the two of them
/** Changing places: from one spot to the other, the one going left behind the glass, the other before it. */
function walk(seat: number, k: number): { dx: number; dy: number; going?: Face } {
  // How far from the rail's spot toward the eyepiece's: 0 or 1.
  const n = SWAPS.filter(([, b]) => k >= b).length, s = SWAPS.find(([a, b]) => k >= a && k < b);
  let where = (seat + n) % 2, lane = 0, going: Face | undefined;
  if (s) {
    const t = span(k, s[0], s[1]), to = 1 - where;
    going = to ? 1 : 3;
    lane = Math.sin(Math.PI * t) * (to ? -.35 : .5);
    where = mix(where, to, smooth(t));
  }
  return { dx: (where - seat) * 1.6, dy: (where - seat) * -.8 + lane, going };
}

function pose(seat: number, k: number): Pose {
  k = mod(k, LOOP);
  const { dx, dy, going } = walk(seat, k);
  const q: Pose = { dx, dy, blink: within(k, seat ? [[8, 10], [182, 184], [260, 262], [380, 382]] : [[30, 32], [96, 98], [186, 188], [314, 316]]) };
  if (going !== undefined) return { ...q, face: going, step: Math.floor(k / 3) % 4 };
  // Which turn it is, and whether this one is the gazer: seat 1 first.
  const second = k >= SWAPS[0][1] && k < SWAPS[1][1], gazer = second ? seat === 0 : seat === 1;
  const [from, to] = TURNS[second ? 1 : 0], shows = SHOWN[second ? 1 : 0];
  // Looking at each other once the glass is down.
  const facing = k >= to - 4 && k < to + 20;
  if (gazer) {
    q.face = 3;
    if (held(k) >= 0) {
      q.hold = glass(k);
      const at = ease(k - from, 40, 56) - ease(k, to - 18, to - 4);
      q.lean = 0;
      q.arms = [[1, .02, .18, mix(-.2, -.12, at)], [-1, .08, .1, -.28]];
      // Shut tight to squint.
      if (at > .9) q.blink = true;
      // The free hand flaps: oh, you should see this!
      const wow = second ? 0 : bump(k, 82, 88, 106, 112);
      if (wow) q.arms[1] = [-1, mix(.08, .3, wow), .1, mix(-.22, .2 + .1 * Math.sin(2 * Math.PI * k / 10), wow)];
      // The second look is a giggle.
      if (second && k > shows[0] + 22 && k < shows[1] - 4) q.hop = .07 * Math.abs(Math.sin(Math.PI * k / 8));
    }
    if (facing && held(k) < 0) q.face = seat ? 3 : 1;
    return q;
  }
  // The friend, elbow along the rail, chin in front of the glass.
  const leaning = bump(k, from + 8, from + 24, to - 14, to - 4);
  q.face = 0;
  q.lean = -.1 * leaning;
  q.arms = [[-1, mix(.05, .42, leaning), .05, mix(-.3, .02, leaning)], [1, .08, .1, -.28]];
  if (facing) {
    q.face = 1;
    q.arms = undefined;
    q.lean = 0;
    // First: "that's my ear!" Then, the second: a hand to their own nose.
    if (!second) q.hop = .14 * Math.sin(Math.PI * Math.max(0, Math.min(1, span(k, to - 2, to + 6))));
    else q.arms = [[-1, -.12, .25, .2], [1, -.12, .25, .2]];
  }
  return q;
}

export default {
  loop: LOOP,
  when: ["clubs", "evening"],
  seats: SEATS,
  least: 2,
  pose,
  stand: [
    // The roof over the spyglass, behind everyone; then the spyglass at rest, where it stands among them.
    piece(0, 4, () => stamp(ROOF, ROOFS, COL, ROW)),
    piece(-1.7, 1.8, (k) => (held(k) < 0 ? stamp(GLASS, GLASSES, COL, ROW) : [])),
    piece(0, 1.2, (k) => view(k)),
  ],
} satisfies Act;
