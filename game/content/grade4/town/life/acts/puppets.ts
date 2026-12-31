/** A puppet show from a cardboard box. A paper-crowned king trots on and bows; a green dragon rises behind them. They peer
 *  the wrong way, the dragon ducks, they see nothing, it pops up again... then they meet, both bow, and the curtains draw
 *  to. The puppeteer is only a tuft behind the box until the applause, when they bob up for their share of it. The
 *  audience sit with their backs to us, point when the dragon is behind the king, and clap at the end. */
import { draw, type Dot, type Solids } from "../../../../../src/life/draw";
import { THING, type Act, type Arm, type Face, type Hold, type Pose, type Thing } from "../../../../../src/life/figure";
import { mod, smooth, span } from "../../../../../src/life/motion";
import { px, round } from "../../../../../src/life/pixels";

const LOOP = 96;
const TY = 1.1;   // the front of the theatre
const SEATS: { x: number; y: number; face: Face }[] = [{ x: 0, y: 2.3, face: 0 },
  { x: -.9, y: -1.75, face: 2 }, { x: 1.0, y: -2.0, face: 2 }, { x: -2.5, y: -.8, face: 2 }, { x: 2.55, y: -.95, face: 2 }];

const ease = (k: number, a: number, b: number) => smooth(span(k, a, b));
/** 0, eased up from a to b, held, and back down from c to d. */
const bump = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);

// ---- the stage, in whole pixels of the theatre's picture: columns from its middle, rows up from its foot
const L = -13, R = 12, FLOOR = 4, HEAD = 16;   // the opening
const BACK = "#3a2a5c";

// Both puppets are drawn facing right.
const KING = [".y.y.y.",
              ".yyyyy.",
              ".ssksk.",
              ".sssssp",
              ".wwwww.",
              "bbwwwbb",
              "sbbybbs",
              ".bbybb."];
const DRAGON = ["..o.o...",
                ".ggggg..",
                "ogggwkg.",
                ".ggggggg",
                "oggggrrr",
                ".ggggg..",
                "oggyylg.",
                ".ggyyg.."];
const PAINT: Record<string, string> = {
  y: "#ffd34a", s: "#f6c3a0", k: "#2b2140", p: "#e07a68", w: "#fff6e4", b: "#5596e0",
  o: "#f4964c", g: "#86cc58", l: "#4f9a48", r: "#e8584e",
};
type Sprite = [column: number, row: number, colour: string][];   // about its middle and its foot
const sprite = (rows: string[]): Sprite => rows.flatMap((row, j) => [...row].flatMap((q, i): Sprite =>
  (q in PAINT ? [[i - Math.floor(row.length / 2), rows.length - 1 - j, PAINT[q]]] : [])));
const king = sprite(KING), dragon = sprite(DRAGON);

/** An upgrade's own thing as a puppet: its picture, made smaller if it won't fit the stage. */
function theirs(thing: Thing, k: number): Sprite {
  const p = draw((s) => thing(s, 0, 0, 0, k), THING.w, THING.h, THING.foot);
  let a = p.w, b = 0, c = p.h, d = 0;
  for (let j = 0; j < p.h; j++) for (let i = 0; i < p.w; i++) if (p.data[(j * p.w + i) * 4 + 3] === 255) {
    a = Math.min(a, i); b = Math.max(b, i + 1); c = Math.min(c, j); d = Math.max(d, j + 1);
  }
  if (b <= a) return [];
  const by = Math.max(1, (b - a) / 9, (d - c) / 9), w = Math.round((b - a) / by), h = Math.round((d - c) / by), m: Sprite = [];
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const at = (Math.floor(c + (j + .5) * by) * p.w + Math.floor(a + (i + .5) * by)) * 4;
    if (p.data[at + 3] === 255) m.push([i - Math.floor(w / 2), h - 1 - j, "#" + [0, 1, 2].map((n) => p.data[at + n].toString(16).padStart(2, "0")).join("")]);
  }
  return m;
}

/** A puppet on its stick at (c, r), facing `way`, its upper half bowed so far (0 to 1); only what the opening shows. */
function puppet(art: Sprite, c: number, r: number, way: 1 | -1, bow = 0, peer = 0): Dot[] {
  const m: Dot[] = [], top = Math.max(0, ...art.map((q) => q[1])) + 1;
  const put = (x: number, y: number, colour: string) => { if (x >= L && x <= R && y >= FLOOR && y < HEAD) m.push(px(x, y, colour)); };
  for (let y = FLOOR; y < r + 1; y++) put(c, y, "#e4bd83");
  // The lower half first, so that the bowed head comes over it.
  for (const upper of [false, true]) for (const [x, y, colour] of art) {
    if (y >= top / 2 !== upper) continue;
    put(c + way * x + (upper ? way * round(bow) + peer : 0), r + y - (upper ? round(2 * bow) : 0), colour);
  }
  return m;
}

const HOME = 4, LAIR = -5;   // where the king stands, and where the dragon comes up
/** How far the dragon is up, 0 to 1. */
const risen = (k: number) => bump(k, 30, 38, 46, 50) + bump(k, 54, 60, 86, 87);
const bowing = (k: number) => bump(k, 72, 75, 77, 80);

function show(k: number, thing?: Thing): Dot[] {
  const m: Dot[] = [];
  // The king trots on from the left.
  if (k < 88) {
    const come = ease(k, 1, 18), c = round(L - 4 + (HOME - L + 4) * come);
    const trot = come > 0 && come < 1 ? Math.floor(k / 3) % 2 : 0;
    const startle = k >= 63 && k < 68 ? round(2 * Math.sin(Math.PI * (k - 62) / 7)) : 0;
    // They look to their right; turn to where the dragon was; look right again; and at last turn round to it.
    const way = (k >= 47 && k < 54) || k >= 63 ? -1 : 1;
    const peer = (k >= 39 && k < 46) || (k >= 57 && k < 63) ? 1 : 0;
    m.push(...puppet(king, c + peer, FLOOR + 2 + trot + startle, way, bump(k, 20, 23, 26, 29) + bowing(k), peer));
  }
  const up = risen(k);
  if (up > 0) {
    const art = thing ? theirs(thing, k) : dragon;
    const startle = k >= 63 && k < 68 ? round(Math.sin(Math.PI * (k - 62) / 7)) : 0;
    m.push(...puppet(art, LAIR, round(FLOOR - 9 + 11 * up) + startle, 1, bowing(k)));
  }
  // Friends after all.
  if (k >= 66 && k < 73) {
    const r = 9 + Math.floor((k - 66) / 3);
    for (const [x, y] of [[-1, 2], [1, 2], [-1, 1], [0, 1], [1, 1], [0, 0]]) m.push(px(x, r + y, "#ff8a9a"));
  }
  return m;
}

/** 0 open, 1 drawn to. */
const shut = (k: number) => bump(k, 79, 86, 89, 96);

function curtains(k: number): Dot[] {
  const m: Dot[] = [], c = shut(k), wide = round(3 + 10 * c);
  for (let r = FLOOR; r < HEAD; r++) {
    // Tied back while open: pinched at the tie.
    const n = wide - (c < .1 && (r === FLOOR + 3 || r === FLOOR + 4) ? 1 : 0);
    for (let i = 0; i < n; i++) {
      const fold = ["#c33a3c", "#e16052", "#c33a3c", "#8e2c3c"][(i + 4 - (wide % 4)) % 4];
      m.push(px(L + i, r, fold), px(R - i, r, fold));
    }
  }
  if (c < .1) for (const x of [L, L + 1, R - 1, R]) m.push(px(x, FLOOR + 3, "#ffd34a"));
  // The scalloped valance.
  for (let x = L; x <= R; x++) {
    const q = mod(x - L, 5), dip = q === 0 || q === 4 ? 0 : 1;
    m.push(px(x, HEAD, "#e16052"));
    if (dip) m.push(px(x, HEAD - 1, "#c33a3c"));
  }
  return m;
}

function theatre(s: Solids, k: number, thing?: Thing): Dot[] {
  s.box("card", 0, 0, 0, 3.4, .5, 2.6);
  // The box's own flaps, folded out at the top.
  for (const q of [-1, 1]) s.box("#d8ab6e", q * 1.84, .04, 2.34, .34, .42, .12);
  const m: Dot[] = [];
  for (let c = L; c <= R; c++) for (let r = FLOOR; r <= HEAD; r++) m.push(px(c, r, BACK));
  // A frame cut a little roughly, a ledge to play on, tape, and two painted stars.
  for (let r = FLOOR; r <= HEAD; r++) m.push(px(L - 1, r, "#8b5846"), px(R + 1, r, "#8b5846"));
  for (let c = L - 1; c <= R + 1; c++) m.push(px(c, HEAD + 1, "#8b5846"), px(c, FLOOR - 1, "#f4dcae"), px(c, FLOOR - 2, "#8b5846"));
  for (const c of [-9, 8]) for (const [x, y] of [[0, 1], [-1, 0], [0, 0], [1, 0], [0, -1]]) m.push(px(c + x, 1 + y, "#ffd34a"));
  for (let c = -3; c <= 2; c++) m.push(px(c, 18, "#ecd9ab"), px(c, 19, "#ecd9ab"));
  for (const [c, r] of [[-8, 13], [0, 12], [8, 13]]) m.push(px(c, r, "#ffeea2"));
  return [...m, ...show(k, thing), ...curtains(k)];
}

const mitts: Hold = (s, _p, hands) => { for (const h of hands) s.ball("black", ...h, .13); };
/** Two hands out to one side, patting together, from each seat's own start. (Both on one side, so that they can meet
 *  in sight of us, who see them from behind.) */
function clap(k: number, from: number, side: -1 | 1): Arm[] | undefined {
  const t = mod(k - from, LOOP);
  if (t >= 20) return;
  const lift = bump(t, 0, 4, 16, 20), gap = .5 - .5 * Math.cos(2 * Math.PI * t / 6);
  return ([-1, 1] as const).map((q): Arm => [side, .1 + .22 * lift, .05, -.25 + .4 * lift + q * (.04 + .14 * gap) * lift]);
}

function pose(i: number, k: number): Pose {
  if (i === 0) {
    // Leans with whoever is playing; up for the applause.
    const lean = -.07 * bump(k, 4, 16, 28, 34) + .09 * bump(k, 30, 38, 62, 70);
    return { lean, hop: .55 * bump(k, 82, 88, 92, 96), blink: [24, 25, 68, 69].includes(k) };
  }
  const q: Pose = { lean: .08 * Math.sin(2 * Math.PI * (k / LOOP * (i % 2 ? 2 : 3) + i * .29)), blink: mod(k - 23 * i, 48) < 2 };
  // Pointing, each a little after the other, at the dragon on the left of the stage.
  const late = [0, 0, 3, 2, 5][i];
  const point = bump(k - late, 33, 38, 44, 48) + bump(k - late, 56, 60, 63, 67);
  if (point > 0) {
    // Seen from behind, side 1 is the hand on our left: those left of the stage reach up and right, the others left.
    const side = i % 2 ? -1 : 1;
    q.arms = [[side, .1 + .24 * point, .05, -.3 + .72 * point]];
    q.hold = mitts;
    q.lean = .04 * side * point;
  }
  // The meeting makes one or two jump.
  if (i < 3 && k >= 64 && k < 70) q.hop = .12 * Math.sin(Math.PI * (k - 64) / 6);
  const c = clap(k, [0, 78, 81, 76, 84][i], i % 2 ? 1 : -1);
  if (c) Object.assign(q, { arms: c, hold: mitts });
  return q;
}

export default {
  loop: LOOP,
  when: ["clubs", "evening"],
  seats: SEATS,
  least: 2,
  pose,
  stand: [{ x: 0, y: TY, draw: theatre }],
} satisfies Act;
