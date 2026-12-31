/** Big chomp, a small moment at the crocodile house climb.2: someone is the crocodile themselves, in side view, a green
 *  mitten jaw with little white teeth pulled on over each arm. Wide open at the 52, snap, snap, a contented munch; then
 *  round to the 39, a long think, and one tiny polite wave of the top jaw; and back to the 52 for one more. */
import { MATERIALS, type Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Face, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, round } from "../../../../../src/life/pixels";

const LOOP = 228;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const between = (k: number, a: number, b: number) => k >= a && k < b;
/** A value that rests between moves: each [from, to, value] is eased to from the one before. */
const track = (k: number, start: number, moves: [from: number, to: number, value: number][]) => {
  let v = start;
  for (const [a, b, to] of moves) if (k > a) v = mix(v, to, swing(span(k, a, b)));
  return v;
};

// The frames at which things happen.
const TURN = 8, GLOVES = [16, 25], SNAPS = [60, 79], MUNCH = 86, ROUND = 116, THINK = 126, WAVE = 154, BACK = 176, LAST = 201, OFF = [213, 218];

/** How wide the jaws are, 0 shut to 1 as wide as they go. */
const gape = (k: number) => track(k, 0, [
  [32, 48, 1], [SNAPS[0] - 3, SNAPS[0], 0], [65, 73, .9], [SNAPS[1] - 3, SNAPS[1], 0],
  [184, 195, 1], [LAST - 3, LAST, 0],
]);
/** Chewing: a little open, four times. */
const chew = (k: number) => (between(k, MUNCH, MUNCH + 24) ? .22 * Math.abs(Math.sin((k - MUNCH) * Math.PI / 6)) : 0);
/** The polite wave: the top jaw alone lifts a little, twice. */
const wave = (k: number) => (between(k, WAVE, WAVE + 16) ? .42 * Math.abs(Math.sin((k - WAVE) * Math.PI / 8)) : 0);

// ---- the jaws ----

const GREEN = { edge: "#1e3841", dark: "#437454", mid: "#54924f", light: "#88ba5d" };
const TOOTH = "#faf3e0", INK = "#2b2140", CUFF = "#f9cc69", CUFF_DARK = "#d57c47";

/** One mitten jaw from its hinge (column, row), pointing to side d, `angle` radians up. `inner` is +1 for the lower jaw,
 *  whose teeth are on top, and -1 for the upper one, which also has the eye and the nostril. */
function jaw(c0: number, r0: number, d: 1 | -1, angle: number, inner: 1 | -1, y: number): Dot[] {
  const LONG = 12, cos = Math.cos(angle), sin = Math.sin(angle), cells = new Map<string, [number, number, string]>();
  const put = (c: number, r: number, colour: string) => cells.set(`${c},${r}`, [c, r, colour]);
  // u runs along the jaw, v from its middle toward the other jaw.
  const at = (u: number, v: number): [number, number] => [c0 + d * round(u * cos - v * inner * sin), r0 + round(u * sin + v * inner * cos)];
  for (let c = -5; c <= 17; c++) for (let r = -14; r <= 14; r++) {
    const u = c * cos + r * sin, v = (-c * sin + r * cos) * inner;
    const thick = u < 7 ? 2.6 : 2;
    if (u < -.6 || u > LONG || v > .7 || v < -thick || (u > LONG - 1 && v < -thick + .9)) continue;
    const colour = u < 1.2 ? (v > -.6 ? CUFF_DARK : CUFF) : v > -.25 ? GREEN.dark : v < -1.4 ? GREEN.light : GREEN.mid;
    put(c0 + d * c, r0 + r, colour);
  }
  // Rimmed, so that it stands off the grass, the blocks and the resident alike.
  for (const [c, r] of [...cells.values()]) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) if (!cells.has(`${c + a},${r + b}`)) put(c + a, r + b, GREEN.edge);
  // Little white teeth along the inner edge; the two rows fit between one another.
  for (const u of inner > 0 ? [3.5, 6.5, 9.5, 11.6] : [2.2, 5, 8, 11]) { put(...at(u, 1.6), TOOTH); put(...at(u + .9, 1.2), TOOTH); }
  if (inner < 0) {
    const [ec, er] = at(2.8, -3.7);
    for (const [a, b] of [[-1, 0], [-1, 1], [2, 0], [2, 1], [0, 2], [1, 2], [0, -1], [1, -1]]) put(ec + a, er + b, GREEN.edge);
    for (const [a, b] of [[0, 0], [0, 1], [1, 0], [1, 1]]) put(ec + a, er + b, TOOTH);
    put(ec + (d > 0 ? 1 : 0), er, INK);
    const [nc, nr] = at(10.4, -2.7);
    put(nc, nr, GREEN.light); put(nc, nr + 1, GREEN.edge);
  }
  return [...cells.values()].map(([c, r, colour]) => px(c, r, colour, y));
}

/** Both arms from the shoulders to the two hinges, the mittens on them, and what goes on about them. */
const jaws = (k: number, d: 1 | -1): Hold => (s, p, hands) => {
  const body = s.list.filter((q) => q.colour !== MATERIALS.black);
  const top = Math.max(...body.map((q) => q.hi[2]));
  // The shoulders' height: the mouth is just under it, never so low that the lower jaw is in the ground.
  const mouth = Math.max(7, round((hands[0][2] - .02) * C45 * 10));
  const level = body.filter((q) => q.lo[2] * C45 * 10 < mouth + 3 && q.hi[2] * C45 * 10 > mouth - 3);
  const front = Math.max(...(level.length ? level : body).map((q) => (d > 0 ? q.hi[0] : -q.lo[0])));
  const near = -Math.min(...body.map((q) => q.lo[1])) + .05;
  // The last snap and the first throw the whole head of it forward a pixel.
  const lunge = [...SNAPS, LAST].some((t) => between(k, t - 1, t + 3)) ? 1 : 0;
  const hinge = d * (round(front * 10) + 1 + lunge) - (d < 0 ? 1 : 0);
  const open = gape(k), rows = [mouth + 2, mouth - 2];
  const up = mix(.04, .76, open) + chew(k) + wave(k), low = mix(-.02, -.44, open) - .4 * chew(k);
  // hands[0] is at the left shoulder of the one holding: the far one facing left, the near one facing right.
  const far = d < 0 ? 0 : 1;
  [hands[far], hands[1 - far]].forEach(([x, y, z], i) => {
    const hx = (hinge + .5) / 10, hz = (rows[i] + .5) / (10 * C45) - y;
    for (let j = 0; j <= 8; j++) s.ball("black", mix(x, hx, j / 8), y, mix(z, hz, j / 8), .075);
  });
  const dots: Dot[] = [];
  // Pulled on one after the other, top first, and off the same way at the end.
  if (k >= GLOVES[1] && k < OFF[1]) dots.push(...jaw(hinge, rows[1], d, low, 1, -near));
  if (k >= GLOVES[0] && k < OFF[0]) dots.push(...jaw(hinge, rows[0], d, up, -1, -near - .01));
  const mark = (c: number, r: number, colour: string) => dots.push(px(c, r, colour, -near - .02));
  // A tug: a twinkle where each mitten goes on.
  GLOVES.forEach((t, i) => {
    if (!between(k, t, t + 5)) return;
    const c = hinge + d * 12, r = rows[i] + (i ? -1 : 2);
    for (const [a, b] of [[0, 0], [1, 0], [2, 0], [-1, 0], [-2, 0], [0, 1], [0, 2], [0, -1], [0, -2]]) mark(c + a, r + b, a || b ? "#f9cc69" : TOOTH);
  });
  // Snap! Short strokes off the tips.
  for (const t of [...SNAPS, LAST]) {
    if (!between(k, t, t + 7)) continue;
    const out = k < t + 3 ? 0 : 1, c = hinge + d * (15 + out);
    for (let i = 0; i < 3; i++) {
      mark(c + d * i, mouth, TOOTH);
      mark(c + d * (i - 1), mouth + 4 + i + out, TOOTH);
      mark(c + d * (i - 1), mouth - 4 - i - out, TOOTH);
    }
  }
  // Yum: a little heart drifting up while they chew.
  if (between(k, MUNCH + 4, MUNCH + 28)) {
    const r = round(top * C45 * 10) + 2 + round(5 * span(k, MUNCH + 4, MUNCH + 28)), c = -2 - 2 * d;
    [".oo.oo.", "oeeoeeo", "oeweeeo", "oeeeeeo", ".oeeeo.", "..oeo..", "...o..."].forEach((row, j) => [...row].forEach((q, i) => { if (q !== ".") mark(c - 1 + i, r + 5 - j, q === "o" ? "#6f0f32" : q === "w" ? TOOTH : "#e16052"); }));
  }
  // Hmm... one dot, two, three, in a little cloud.
  if (between(k, THINK + 4, WAVE - 2)) {
    const r = round(top * C45 * 10) + 5, c = -6 - d * 2;
    const cloud = ["...ooooooooo...", ".oowwwwwwwwwoo.", "owwwwwwwwwwwwwo", "owwwwwwwwwwwwwo", "owwwwwwwwwwwwwo", "owwwwwwwwwwwwwo", ".oowwwwwwwwwoo.", "...ooooooooo..."];
    cloud.forEach((row, j) => [...row].forEach((q, i) => { if (q !== ".") mark(c + i, r + 10 - j, q === "o" ? "#4d2b73" : TOOTH); }));
    for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) mark(c + 6 + a, r + b, "#4d2b73");
    for (let i = 0; i < 3; i++) if (k >= THINK + 10 + 6 * i) for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) mark(c + 3 + 4 * i + a, r + 6 + b, INK);
  }
  return dots;
};

// ---- the one who is the crocodile ----

function pose(_seat: number, k: number): Pose {
  // Where they face: in at 1, round to the 52, round to the 39, back again, and as they came.
  const face: Face = k < TURN ? 1 : k < TURN + 3 ? 0 : k < ROUND ? 3 : k < ROUND + 5 ? 0 : k < BACK ? 1 : k < BACK + 5 ? 0 : k < OFF[1] + 3 ? 3 : k < OFF[1] + 6 ? 0 : 1;
  const p: Pose = { face, blink: [4, 5, 56, 57, 140, 141, 172, 173, 224, 225].includes(k) };
  const side = face === 1 || face === 3, rest: Arm[] = [[-1, .12, 0, -.32], [1, .12, 0, -.32]];
  p.arms = rest;
  if (side && k >= GLOVES[0] - 4 && k < OFF[1]) {
    // The arms are drawn with the mittens, from shoulders that these give.
    p.arms = [[-1, 0, 0, 0], [1, 0, 0, 0]];
    p.hold = jaws(k, face === 1 ? 1 : -1);
  }
  // Leaning back to open wide, and into each snap. Toward 3 is to our left.
  p.lean = track(k, 0, [[32, 48, .06], [SNAPS[0] - 3, SNAPS[0], -.09], [65, 73, .05], [SNAPS[1] - 3, SNAPS[1], -.09], [MUNCH, MUNCH + 6, 0],
    [184, 195, .08], [LAST - 3, LAST, -.11], [LAST + 6, LAST + 12, 0]]);
  if (between(k, MUNCH, MUNCH + 26)) {
    p.blink = true;
    p.lean = .04 * Math.sin((k - MUNCH) * Math.PI / 12);
  }
  // Thinking about the 39: eyes up, head to one side; then a polite bow of the head with the wave.
  if (between(k, THINK, WAVE - 2)) { p.look = [0, 1]; p.lean = -.06 * swing(span(k, THINK, THINK + 8)); }
  if (between(k, WAVE, WAVE + 16)) { p.blink = between(k, WAVE + 4, WAVE + 12); p.lean = .04; }
  // One more, and pleased with it.
  if (between(k, LAST + 3, LAST + 11)) { p.hop = .18 * Math.sin(Math.PI * span(k, LAST + 3, LAST + 11)); p.blink = true; }
  return p;
}

export default {
  loop: LOOP, when: [],
  seats: [{ x: 0, y: 0, face: 1 }], least: 1,
  pose,
} satisfies Act;
