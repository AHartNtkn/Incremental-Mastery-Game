/** Two station masters on the forecourt, one for each train. Up go the flags, the whistles peep: each engine answers with
 *  one lazy puff and stays where it is. They blow until their cheeks are huge and it lifts them off their feet: nothing.
 *  They look at each other, turn to the empty street, and wave their train goodbye with handkerchiefs and a tear. Behind
 *  their backs, Old Puffer gives one tiny jolt. */
import { MATERIALS, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";

const LOOP = 360;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
/** Up from a to b, held, and down again from c to d. */
const held = (k: number, a: number, b: number, c: number, d: number) => ease(k, a, b) - ease(k, c, d);
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const UP = Math.SQRT1_2 * 10;

/** Seat 0 sends off the upper train, seat 1 the lower. They come from the door and stand off it, this far to the right. */
const HIGH = 0, APART = 3.3, STEP = [1.5, .6];

/** The frames at which things happen. */
const BLOW = [[40, 62], [58, 80]], PUFF = [56, 76], HARD = 150, DROP = 198, MEET = 228, TURN = 250, JOLT = 298, AWAY = 336;

// ---- What they hold and wear. ----

const INK = "#10142b", CREAM = "#faf3e0", RED = "#e16052", DEEP = "#6f0f32", PINK = "#eeada4", BRASS = "#e3b347", GOLD = "#f9cc69";
/** A pixel `i` right of x and `j` above the screen height `v` (which is y + z), both in pixels. */
const px = (x: number, v: number, i: number, j: number, c: string): Dot => [x + i / 10, 0, v + j / UP, c];
/** How near us its front reaches, and how far to the side it faces (dir), at height z: arms and legs aside. */
function front(s: Solids, z: number, dir: number): [number, number] {
  let near = .2, side = .2;
  for (const q of s.list) {
    if (q.colour === MATERIALS.black || (q.kind === "ball" && q.r === .075) || q.lo[2] > z || q.hi[2] < z) continue;
    // A box as it is; a round thing only as wide as it is at that height.
    const r = q.kind === "ball" ? q.r * Math.sqrt(Math.max(0, 1 - ((z - q.c[2]) / (q.r * q.tall)) ** 2))
      : q.kind === "cone" && q.axis === 2 ? q.r0 + (q.r1 - q.r0) * (z - q.c[2]) / q.length : undefined;
    near = Math.max(near, r === undefined || q.kind === "poly" ? -q.lo[1] : r - q.c[1]);
    side = Math.max(side, r === undefined || q.kind === "poly" ? (dir > 0 ? q.hi[0] : -q.lo[0]) : r + dir * q.c[0]);
  }
  return [near, side];
}
const eyes = (p: Body) => p.eyeline ?? 1;

/** A station master's flat cap, on the top of the head and never over the eyes: navy, a gold band and a shiny peak. */
function cap(s: Solids, p: Body): Dot[] {
  const top = Math.max(...s.list.filter((q) => !(q.kind === "ball" && q.r === .075)).map((q) => q.hi[2]));
  const z = Math.max(top - .1, eyes(p) + .27), x = p.at(z)[0], side = p.face === 1 ? 1 : p.face === 3 ? -1 : 0;
  s.cone("navy", x, 0, z, .3, .39, .28);
  const row = (from: number, to: number, down: number, c: string): Dot[] => Array.from({ length: to - from + 1 }, (_, i): Dot => [x + (from + i) / 10, -.5, z + .5 - down, c]);
  return [...row(-2 + side, 2 + side, .12, GOLD), ...row(-3 + 2 * side, 2 + 2 * side + (side ? 1 : 0), .26, INK)];
}

/** A flag on a stick from the hand, `tip` high at its top, leaning `a` back; the cloth flies behind. */
function flag(hand: V3, tip: number, a: number, cloth: string, shade: string, rim: string): Dot[] {
  const x = hand[0], v = hand[1] + hand[2], long = Math.round(Math.max(8, (tip - v) * UP)), dots: Dot[] = [];
  for (let j = -1; j <= long; j++) dots.push(px(x, v, Math.round(a * j), j, j === long ? GOLD : "#e9dabc"), px(x, v, Math.round(a * j) + 1, j, "#4e2c2f"));
  const at = Math.round(a * (long - 3)) + 1;
  for (let i = 0; i < 8; i++) {
    const wave = Math.round(.8 * Math.sin(i * .9 - a * 7)), low = long - 6 + wave + (i > 5 ? 1 : 0), high = long + wave - (i > 5 ? 1 : 0);
    for (let j = low; j <= high; j++) dots.push(px(x, v, at + i, j, i === 7 || j === low || j === high ? rim : j < low + 3 ? shade : cloth));
  }
  return dots;
}

/** Cheeks puffed `puff` (0 to 1) and the whistle in them, sounding `loud` (0 to 1). It faces left. */
function whistle(s: Solids, p: Body, puff: number, loud: number, k: number): Dot[] {
  const z = eyes(p) - .22, [near, side] = front(s, z, -1), x = -side, v = z - near, dots: Dot[] = [];
  const r = puff > .02 ? 1.3 + 2.2 * puff : 0, n = Math.ceil(r);
  // A round cheek standing out in front: pink, and huge and red when it is blown hard.
  for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) {
    const d = Math.hypot(i, j);
    if (d <= r) dots.push(px(x + .2, v, i, j, d > r - .9 && i <= 0 ? (puff > .6 ? DEEP : "#c34a48") : i < 0 && j > 0 && d > r - 2.3 ? (puff > .6 ? PINK : CREAM) : puff > .6 ? RED : PINK));
  }
  // The whistle: a short pipe and its round chamber.
  const w = x - Math.max(0, Math.round(r) - 1.5) / 10;
  for (const [i, j, c] of [[0, 0, BRASS], [-1, 0, BRASS], [-2, 0, GOLD], [-3, 0, BRASS], [-2, 1, GOLD], [-3, 1, CREAM], [-2, -1, BRASS], [-3, -1, "#a57c5f"], [-4, 0, INK], [-4, 1, INK], [-4, -1, INK], [-3, 2, INK], [-2, 2, INK], [-3, -2, INK], [-2, -2, INK], [-1, -1, INK], [-1, 1, INK]] as const) dots.push(px(w, v, i, j, c));
  // Little marks of sound, fanning out and drifting off.
  if (loud > .1) {
    const out = 6 + Math.floor(k / 4) % 2, long = loud > .7 ? 3 : 2;
    for (const [dx, dy] of [[-1, 1], [-1, 0], [-1, -1]]) for (let i = 0; i < long; i++) {
      const X = dx * (out + i * (dy ? .8 : 1)), Y = dy * (1.5 + (out - 5 + i) * .7);
      dots.push(px(w, v, Math.round(X), Math.round(Y), CREAM), px(w, v, Math.round(X), Math.round(Y) - 1, INK));
    }
  }
  return dots;
}

/** A white handkerchief hanging from (x, v), swinging `a`. */
function hanky(x: number, v: number, a: number): Dot[] {
  const rows = ["..###..", ".#####.", "#######", "#######", "###.###", "##...##", "#.....#"];
  return rows.flatMap((row, j) => [...row].flatMap((c, i): Dot[] => {
    if (c !== "#") return [];
    const X = i - 3 + Math.round(a * j / 2), edge = (row[i + 1] !== "#" && i > 2) || rows[j + 1]?.[i] !== "#";
    return [px(x, v, X, 1 - j, edge ? "#b4abc2" : "#ffffff")];
  }));
}

// ---- The two. ----

const BLINKS = [[12, 100, 101, 144, 212, 238, 239, 352], [30, 118, 136, 137, 220, 242, 320, 321]];
/** The flush of blowing, and how far each is off its feet. */
const hard = (k: number) => held(k, HARD, HARD + 26, DROP - 4, DROP + 6);
const lift = (k: number, i: number) => .5 * held(k, HARD + 12 + 4 * i, HARD + 28 + 4 * i, DROP - 8, DROP) + .04 * Math.sin(k / 3 + 2 * i) * held(k, HARD + 24, HARD + 30, DROP - 10, DROP - 6);
const gentle = (k: number, i: number) => held(k, BLOW[i][0], BLOW[i][0] + 6, BLOW[i][1] - 6, BLOW[i][1]);

/** With flag and whistle, facing the engines. */
const sending = (k: number, i: number): Hold => (s, p, hands) => {
  const g = gentle(k, i), h = hard(k), blowing = g > 0 || h > 0;
  const dots = cap(s, p);
  if (hands[0]) {
    const top = Math.max(2.3, eyes(p) + .9), waving = Math.max(g, h);
    // One sweeps the flag over in big slow arcs, the other chops it up and down.
    const a = i === HIGH ? .15 + .32 * waving * Math.sin(k / (h > .5 ? 3 : 4.5)) : .12 + .06 * waving * Math.sin(k / 3);
    const tip = top + (i === HIGH ? .35 * waving : -.5 * waving * Math.max(0, Math.sin(k / (h > .5 ? 2.6 : 3.8))));
    dots.push(...(i === HIGH ? flag(hands[0], tip, a, "#72a759", "#54924f", "#1e3841") : flag(hands[0], tip, a, RED, "#c34a48", CREAM)));
  }
  if (blowing && p.face === 3) dots.push(...whistle(s, p, Math.max(.3 * g, h), Math.max(.5 * g, h), k + 2 * i));
  return dots;
};

/** With a handkerchief, facing down the street: waving it, or dabbing at an eye with it. */
const parting = (k: number, i: number): Hold => (s, p, hands) => {
  const dots = cap(s, p), z = eyes(p), [near, side] = front(s, z, 1), x = side - .15, v = z - near;
  const dabs = i === HIGH ? k >= 296 : k < 296;
  if (dabs && k >= TURN + 14) {
    const dab = Math.round(Math.max(0, Math.sin(k / 3.5)));
    dots.push(...hanky(x + .35 + dab / 10, v + .42, 0));
  } else if (hands[0]) {
    // Held well up on the end of a corner, clear of the face.
    const hx = hands[0][0] + .55, hv = hands[0][1] + hands[0][2], top = Math.max(hv + .45, v + .95);
    for (let t = 0; t <= 1; t += .1) dots.push(px(mix(hands[0][0], hx, t), mix(hv, top, t), 0, 0, "#b4abc2"));
    dots.push(...hanky(hx, top, Math.sin(k / 3 + i)));
  }
  // A tear rolls, falls and is gone; then another.
  const drop = (k - TURN - 16 - 17 * i) % 30;
  if (k >= TURN + 16 + 17 * i && k < AWAY - 8 && !dabs && drop < 18) {
    const fall = Math.round((drop / 17) ** 2 * 3), at = x + .2;
    dots.push(px(at, v, 0, -2 - fall, "#b0d3db"), px(at, v, 0, -3 - fall, "#5596c4"), px(at, v, 1, -3 - fall, "#3d6db5"), px(at, v, 0, -4 - fall, "#3d6db5"));
  }
  return dots;
};

const capped: Hold = (s, p) => cap(s, p);

function pose(i: number, k: number): Pose {
  const there = ease(k, 0, i ? 14 : 22) - ease(k, AWAY, LOOP - 4);
  const p: Pose = { dx: STEP[i] * there, blink: BLINKS[i].includes(k), hold: capped };
  // Out from the door, and back.
  if (k < (i ? 14 : 22)) return { ...p, face: 1, step: Math.floor(k / 4) % 4 };
  if (k >= AWAY && k < LOOP - 4) return { ...p, face: 3, step: Math.floor(k / 4) % 4 };
  if (k >= LOOP - 4 || k < 28) return { ...p, face: 0 };
  if (k < MEET) {
    const g = gentle(k, i), h = hard(k), up = ease(k, 28, 38) - ease(k, DROP + 4, DROP + 16);
    const arms: Arm[] = [[1, .02, mix(0, -.42, up), mix(-.3, .22, up)]];
    // Puffed out after it all: shoulders heaving, looking up at the engine that hasn't moved.
    const pant = k > DROP + 2 && k < DROP + 18 ? .05 * Math.abs(Math.sin((k - DROP) / 2.6)) : 0;
    const look: [number, number] | undefined = (k >= 92 && k < HARD - 8) || k >= DROP + 14 ? [-1, 1] : undefined;
    // A deep breath before the big one.
    const breath = held(k, HARD - 12 + i, HARD - 4, HARD, HARD + 4);
    return { ...p, face: 3, arms, hold: sending(k, i), hop: lift(k, i) + .1 * breath + pant, lean: .05 * breath - .04 * g - .07 * h, look, blink: p.blink || h > .6, legs: lift(k, i) > .12 ? [[.06, -.14, .12], [.06, .12, .04]] : undefined };
  }
  // They look at each other. A long look.
  if (k < TURN) return { ...p, face: k < MEET + 4 ? 0 : i === HIGH ? 1 : 3, hop: .1 * held(k, 240, 243, 243, 247) };
  // Goodbye! Craning after it as it goes, further and further.
  const far = ease(k, TURN + 30, AWAY - 16), dabbing = (i === HIGH ? k >= 296 : k < 296) && k >= TURN + 14;
  const wave = Math.sin((k - TURN) / 3.4 + 2 * i);
  const arms: Arm[] = dabbing ? [[-1, .06, .2, .14]] : [[-1, .06, .12 + .16 * wave, mix(.42, .36, far)]];
  return { ...p, face: 1, hold: parting(k, i), arms: k < AWAY - 4 ? arms : [], lean: .09 * far * (dabbing ? .3 : 1), hop: dabbing ? 0 : .12 * far * (.6 + .4 * Math.sin((k - TURN) / 7)), look: k > TURN + 24 ? [1, 0] : undefined };
}

// ---- The engines, in the building's own units. The activity's middle is at (-1.65, -1.3) of the building. ----

const MX = 1.65, MY = 1.3;
/** One lazy puff out of a chimney whose top is `up` pixels above the building's front, its stand `back` pixels up. */
const puff = (from: number, up: number, back: number, x: number) => (s: Solids, k: number) => {
  s.floor = [0, 0, 0, 0];
  const t = span(k, from, from + 46);
  if (t <= 0 || t >= .92) return;
  const rise = swing(t * .9) , grow = t < .7 ? .55 + .45 * swing(t / .7) : 1 - swing(span(t, .7, 1)) * .8;
  const z = (up + 2 + 11 * rise - back) / UP, X = x + .55 * t * t;
  const apart = .14 * swing(span(t, .55, 1));
  for (const [dx, dz, r] of [[-.2 - apart, -.04, .24], [.12, .14 + apart, .34], [.36 + apart, -.08 - apart, .22]]) s.ball("white", X + dx * grow, 0, z + dz * grow, r * grow);
};

/** Old Puffer, copied pixel for pixel from front-engine.png (each row: py, first px, its colours). */
const INKS = ["#7c2938", "#e16052", "#83364f", "#4e0632", "#9e3443", "#2d514a", "#54924f", "#10142b", "#437454", "#1e3841", "#436156", "#724f40", "#72a759", "#c39d63", "#e3b347", "#faf3e0", "#e9dabc", "#c8c1c8", "#5e3b32", "#b0d3db", "#7bb4e0", "#f9cc69", "#5596c4", "#a57c5f", "#e6e3e3", "#132635", "#6f0f32", "#0d021e", "#8b5846"];
const ENGINE: [number, number, string][] = [
  [63, 105, "aaaaaaaaaaaaa"], [64, 95, "aaaaaaa"], [64, 105, "abbbbbbbbbbba"], [65, 95, "abbbbba"],
  [65, 105, "abbbbbbbbbbba"], [66, 95, "cbbbbbc"], [66, 105, "abbbbbbbbbbba"], [67, 95, "deeeeed"],
  [67, 105, "abbbbbbbbbbba"], [68, 95, "ddeeedd"], [68, 105, "abbbbbbbbbbba"], [69, 95, "fghhhiijjjcbbbbbbbbbbbc"],
  [70, 95, "fghhhkkkkgdeeeeeeeeeeed"], [70, 130, "llll"], [71, 95, "fmhhhmmmmmeeeeeeeeeeeddll"], [71, 130, "llll"],
  [72, 95, "fmmmnmmmmmomipqqqqqrjssss"], [72, 130, "ssss"], [73, 95, "fmmmommmmmomirtttuurjllll"], [73, 130, "llll"],
  [74, 95, "fmmmvmmmmmvmmrwwrwwrj"], [74, 119, "j"], [74, 132, "l"], [75, 95, "fmmmxmmmmmxmmryrrrrrj"],
  [76, 95, "fgggxgggggxggruurwwrjs"], [77, 95, "fgggxgggggxggruuywwrj"], [78, 95, "jiiixiiiiixiiiiiiiiij"], [79, 95, "zkkkxkkkkkxkk"],
  [79, 113, "iij"], [80, 95, "{ccbxccbccxccchhhbbb{"], [81, 95, "deehxhhheexeehhhhhhed"], [82, 95, "deehhxnhheeehhhxnhheehh"],
  [83, 98, "hhxxhh|"], [83, 107, "hhhxxhh"], [83, 115, "|"], [84, 97, "s"],
  [84, 99, "hhhh"], [84, 108, "hhhhh"], [84, 114, "sss"], [85, 101, "s}"],
  [85, 108, "s"], [85, 115, "}}}"], [86, 100, "}}}}"], [86, 109, "}"],
  [86, 116, "}}}"],
];
/** For a few frames it is drawn one pixel further left, its own picture staying under it, with three little lines of movement. */
function jolt(_s: Solids, k: number): Dot[] | void {
  if (k < JOLT || k >= JOLT + 14) return;
  const at = (i: number, py: number, c: string): Dot => [(i + .5 - 140) / 10, 0, (108 - py - .5) / UP, c];
  const dots: Dot[] = [];
  if (k < JOLT + 8) dots.push(...ENGINE.flatMap(([py, from, row]) => [...row].map((c, i) => at(from + i - 1, py, INKS[c.charCodeAt(0) - 97]))));
  // Ticks beside the cab and under the wheels, spreading.
  const o = Math.floor((k - JOLT) / 4);
  for (const py of [70, 76, 82]) for (let n = 0; n < 3; n++) dots.push(at(119 + o + n + (py === 76 ? 1 : 0), py, CREAM), at(119 + o + n + (py === 76 ? 1 : 0), py + 1, INK));
  return dots;
}

export default {
  loop: LOOP,
  when: ["recess", "evening"],
  seats: [{ x: -APART / 2, y: 0, face: 0 }, { x: APART / 2, y: 0, face: 0 }],
  least: 2,
  pose,
  stand: [
    // Upper chimney, then lower, then the jolting engine: all far behind the two.
    { x: MX, y: MY + 42 / UP, draw: puff(PUFF[0], 80, 42, -4.15) },
    { x: MX, y: MY, draw: puff(PUFF[1], 44, 0, -4.15) },
    { x: MX, y: MY, draw: jolt },
  ],
} satisfies Act;
