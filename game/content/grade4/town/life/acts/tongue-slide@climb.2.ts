/** Down the crocodile's wet tongue: plump down at the top, a squelch, arms up and a slow slither that sticks halfway.
 *  It comes unstuck, the tip curls up like a ski jump, and plop on the doorstep. A string of drool follows from seat to
 *  tongue until it snaps. Arms held well away, dripping; a wring of the seat makes a puddle. Then the tongue comes down,
 *  scoops them up and puts them back where they began, very pleased. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { line, px, type Spot } from "../../../../../src/life/pixels";

const LOOP = 264;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
/** A path through [frame, value] points, easing from each to the next. */
const path = (k: number, points: [number, number][]) => {
  let v = points[0][1];
  for (let i = 1; i < points.length; i++) if (k > points[i - 1][0]) v = mix(points[i - 1][1], points[i][1], ease(k, points[i - 1][0], points[i][0]));
  return v;
};

// Places are pixels of the building's pictures: a column right of the middle of its front, a row up from the ground.
/** The seat is at x .4, y .4, z 2.74: this column, and this many rows up. */
const COL = 4, TOP = 22.2, ROWS = 7.0711;
/** Feet rows: the lip of the tongue's top, where they stick, and the doorstep. */
const STUCK = 18, DOORSTEP = -5;
/** When things happen. */
const SIT = 16, GO = 36, HELD = 56, FREE = 90, DIP = 104, FLY = 116, PLOP = 132, RISE = 148, SNAP = 176,
  WRING = 200, BACK = 222, ON = 232, UP = 252;

/** Where their feet are. */
const col = (k: number) => Math.round(path(k, [[RISE + 6, COL], [SNAP, COL + 12], [BACK, COL + 12], [ON, COL]]));
function row(k: number) {
  if (k >= FLY && k < PLOP) {
    const t = (k - FLY) / (PLOP - FLY);
    return mix(13, DOORSTEP, t) + 44 * t * (1 - t);
  }
  if (k >= UP) return TOP;
  return path(k, [[GO, TOP], [HELD, STUCK], [FREE, STUCK], [DIP, 9], [FLY, 13], [FLY + .1, DOORSTEP], [RISE + 6, DOORSTEP], [SNAP, DOORSTEP - 2], [BACK, DOORSTEP - 2], [ON, DOORSTEP], [UP, TOP]]);
}

// ---- The tongue's tip, copied from building.png with tongue-porch.png over it, and without: columns -3 to 12, rows 16 to 5. ----

const INKS: Record<string, string> = {
  A: "#437454", B: "#436156", C: "#568559", D: "#c8c1c8", E: "#c39d63", F: "#7c2938", G: "#e16052", H: "#c34a48", I: "#83364f", J: "#f4964c", K: "#9e3443", L: "#4e0632", M: "#b4abc2", N: "#2d514a", O: "#a57c5f",
};
const BARE = [
  "AAAAAABCAAAAAAAB", "AAAAAABCAAAAAAAB", "AAAAAABCAAAAAAAB", "DDDDDDDDDDDDDDDB", "DDDDDDDDDDDDDDDB",
  "DEEEEEEEEEEEEDDB", "DEEEEEEEEEEEEDDB", "DEEEEEEEEEEEEDDB", "DEEEEEEEEEEEEDDB", "DEEEEEEEEEEEEDDB",
  "DEEEEEEEEEEEEDDB", "DEEEEEEEEEEEEDDB",
];
const TONGUE = [
  "FGGGGGGGGHGGGFBB", "IGGGJJKKGGGGGIBB", "LKKKKKKLKKKKKLBB", "LKKKKKKLKKKKKLMN", "LKKKKKKLKKKKKLMN",
  "LKKKKKKLKKKKKLMN", "DLKKKKKLKKKKLMMN", "DLKKKKKLKKKKLMMN", "DELLKKKLKKKLOMMN", "DEEELLLLLLLOOMMN",
  "DEEEEEEEOEOOOMMN", "DEEEEEEEEEEOEMDN",
];
const RED = "FGHIJKL";
const HIGH = 16, LEFT = -3;

/** The tip's lowest row: 5 as it is, higher when curled up under them, lower when it reaches down. */
function tip(k: number) {
  if (k >= BACK) return Math.round(path(k, [[BACK, 5], [ON, DOORSTEP - 1], [UP - 6, 5], [LOOP - 2, 5]]));
  // A wobble as they land on it, a curl up under them, and a springy flick as they leave.
  return Math.round(path(k, [[SIT + 4, 5], [SIT + 8, 3], [SIT + 13, 6], [SIT + 18, 5], [FREE + 4, 5], [DIP, 4], [FLY, 11], [FLY + 6, 13], [FLY + 11, 4], [FLY + 16, 7], [FLY + 21, 5]]));
}

/** The tongue with its tip there, drawn over the picture's own. */
function tongue(low: number): Dot[] {
  const dots: Dot[] = [], n = HIGH - low + 1;
  if (low === 5) return dots;
  TONGUE.forEach((line, j) => [...line].forEach((q, i) => {
    if (RED.includes(q)) dots.push(px(LEFT + i, HIGH - j - OFF, INKS[BARE[j][i]]));
  }));
  for (let j = 0; j < n; j++) {
    // The top rows stay; the middle is stretched or squeezed; the round end keeps its shape.
    const end = n - 1 - j, from = j < 2 ? j : end < 4 ? 11 - end : 2 + Math.floor((j - 2) * 6 / Math.max(1, n - 6));
    [...TONGUE[from]].forEach((q, i) => { if (RED.includes(q)) dots.push(px(LEFT + i, HIGH - j - OFF, INKS[q])); });
  }
  return dots;
}

/** The end turned up and over in a lip that cups whoever is on it, `wide` from the middle. */
function lip(c: number, r: number, wide: number): Dot[] {
  const dots: Dot[] = [];
  for (let d = -wide; d <= wide + 1; d++) {
    const t = Math.abs(d - .5) / (wide + .5), base = r - 2 + Math.round(3 * t * t * t), thick = t > .92 ? 2 : 3;
    dots.push(px(c + d, base - 1 - OFF, "#4e0632"), px(c + d, base + thick - OFF, t > .6 ? "#eeada4" : "#f4964c"));
    for (let i = 0; i < thick; i++) dots.push(px(c + d, base + i - OFF, i ? "#e16052" : "#c34a48"));
  }
  return dots;
}

// ---- Wet. ----

const WATER = "#b0d3db", SHINE = "#faf3e0", DEEP = "#7bb4e0";
/** The back stand's own row 0 is this row of the building. */
const OFF = 23;

/** A few drops thrown out to both sides, from frame a. */
function splash(k: number, a: number, c: number, r: number, wide: number, colour = WATER): Dot[] {
  const t = (k - a) / 9;
  if (t < 0 || t >= 1) return [];
  return [-1, 1].flatMap((side) => [0, 1, 2].map((n) => px(Math.round(c + side * (wide + t * (2 + 2 * n))), Math.round(r + t * (9 - 2 * n) - t * t * 9) - OFF, n === 1 ? SHINE : colour)));
}

/** The string of drool, sagging less as it is drawn out, then two ends that shrink back. */
function drool(k: number): Dot[] {
  if (k < PLOP + 6 || k >= SNAP + 16) return [];
  const from: Spot = [COL, tip(k) + 2], seat: Spot = [col(k) - Math.round(4 * ease(k, RISE, RISE + 12)), Math.round(row(k)) + Math.round(mix(2, 5, ease(k, PLOP + 8, RISE + 8)))];
  const taut = ease(k, RISE, SNAP), sag = (1 - taut) * 3;
  const mid: Spot = [Math.round((from[0] + seat[0]) / 2), Math.round((from[1] + seat[1]) / 2 - sag)];
  const way = [...line(from, mid), ...line(mid, seat).slice(1)];
  const put = ([c, r]: Spot, i: number) => px(c, r - OFF, i % 4 === 2 ? DEEP : SHINE);
  if (k < SNAP) {
    const bead = way[Math.floor(way.length * .5)];
    // Thick while it is short, thinning to a thread.
    return [...way.map(put), ...(k < SNAP - 6 ? way.map(([c, r]) => px(c, r - 1 - OFF, DEEP)) : []), px(bead[0], bead[1] - 1 - OFF, WATER), px(bead[0] + 1, bead[1] - 1 - OFF, SHINE)];
  }
  // Snapped: each end springs back to where it hangs from, and hangs a drop.
  const left = 1 - ease(k, SNAP, SNAP + 8), a = Math.round(way.length * .5 * left), dots: Dot[] = [];
  for (let i = 0; i <= Math.max(2, a); i++) dots.push(px(from[0], from[1] - i - OFF, i === Math.max(2, a) ? DEEP : SHINE));
  if (k < SNAP + 10) for (let i = 0; i < a; i++) dots.push(px(seat[0] - Math.round(i * .4), seat[1] + Math.round(2 * left) - i - OFF, SHINE));
  return [...dots, ...splash(k, SNAP, mid[0], mid[1], 0)];
}

/** What is behind them: the tongue, its wet trail, the drool and the splashes. */
function behind(_s: Solids, k: number): Dot[] {
  const dots = tongue(tip(k));
  // A shining trail down the tongue, that dries.
  if (k >= GO && k < FLY + 30) {
    const low = Math.max(7, Math.round(row(Math.min(k, FLY - 1))) + 1);
    for (let r = low; r < 22; r++) if (r % 4 !== 1 && (k < FLY + 14 || (r + k) % 3)) dots.push(px(COL - 3, r - OFF, "#eeada4"), px(COL + 4, r - 2 - OFF, r % 5 ? "#eeada4" : SHINE));
  }
  // Stuck: little bridges of goo stretch as they tug.
  if (k >= HELD && k < FREE + 6) {
    const pull = Math.round(STUCK - row(k)) + (mod(k, 14) < 7 && k > HELD + 10 && k < FREE ? 1 : 0);
    for (const d of [-5, 6]) for (let i = 0; i <= 2 + pull; i++) dots.push(px(COL + d, STUCK + 2 - i + pull - OFF, i % 3 ? SHINE : WATER));
  }
  return [...dots, ...drool(k), ...splash(k, SIT + 4, COL, 22, 6), ...splash(k, FREE + 2, COL, 17, 6), ...splash(k, PLOP, COL, -3, 6), ...splash(k, PLOP + 2, COL, -5, 4, DEEP), ...splash(k, ON, COL, -4, 6)];
}

/** The puddle on the doorstep: it grows as they wring, and dries. */
function puddle(_s: Solids, k: number): Dot[] {
  const size = k < PLOP ? 0 : path(k, [[PLOP, 0], [PLOP + 4, .35], [WRING, .4], [BACK - 2, 1], [UP - 8, 1], [LOOP - 2, 0]]);
  if (size <= 0) return [];
  const c = k < WRING - 20 ? COL : mix(COL, COL + 8, ease(k, WRING - 20, WRING)), w = 8 * size, dots: Dot[] = [];
  for (let dr = -2; dr <= 1; dr++) {
    const half = Math.round(w * [.55, 1, .9, .5][dr + 2]);
    for (let d = -half; d <= half; d++) dots.push(px(Math.round(c) - COL + d, DOORSTEP + dr - 22, dr === -2 ? DEEP : d === -Math.round(half / 2) && dr === 0 ? SHINE : WATER));
  }
  return dots;
}

// ---- They. ----

const DOWN: Arm[] = [[-1, .05, 0, -.32], [1, .05, 0, -.32]];
const UPS: Arm[] = [[-1, .27, .04, .45], [1, .27, .04, .45]];
const HALF: Arm[] = [[-1, .34, .06, .14], [1, .34, .06, .14]];
const AWAY: Arm[] = [[-1, .44, 0, -.08], [1, .44, 0, -.08]];

/** Drops falling from their hands, one hand after the other. */
const dripping = (k: number): Hold => (_s, _p, hands) => hands.flatMap(([x, y, z], i): Dot[] => {
  const t = mod(k + i * 6, 12) / 12, fall = t * t * z;
  return [[x, y - .1, z - .12 - fall, SHINE], [x, y - .1, z - .22 - fall, DEEP]];
});

/** Water running from the wrung seat. */
const wringing = (k: number): Hold => (s) => {
  const near = Math.min(...s.list.map((q) => q.lo[1])) - .05;
  return [0, 1, 2, 3, 4, 5].flatMap((n): Dot[] => {
    const z = .45 - mod(k + n * 2, 12) * .04;
    return z < 0 ? [] : [[(n % 2) * .1, near, z + .1, SHINE], [(n % 2) * .1, near, z, DEEP]];
  });
};

function pose(_seat: number, k: number): Pose {
  const c = col(k), r = row(k), blink = [6, 7, 140, 141, 144, 145, 192, 193, 258, 259].includes(k);
  const at: Pose = { dx: (c - COL) / 10, dy: (Math.round(r) - TOP) / ROWS, blink };
  if (k < SIT) return { ...at, face: 0, arms: DOWN, look: k > 8 ? [0, -1] : undefined };
  // Plump: down, and it is very wet.
  if (k < GO) return { ...at, sit: true, arms: k < 26 ? HALF : UPS, blink: blink || (k >= SIT + 3 && k < SIT + 10) };
  if (k < HELD) return { ...at, sit: true, arms: UPS, lean: .05 * Math.sin((k - GO) / 3) };
  if (k < FREE) {
    // Stuck. Looks down, then aside at us, and tugs from side to side.
    const tug = k >= 70;
    return { ...at, sit: true, arms: k < 62 ? UPS : tug ? HALF : DOWN, look: k >= 60 && k < 66 ? [0, -1] : k < 70 && k >= 66 ? [1, 0] : undefined, lean: tug ? .13 * Math.sin((k - 70) * Math.PI / 7) : 0 };
  }
  if (k < FLY) return { ...at, sit: true, arms: UPS, blink: k >= DIP - 4 && k < DIP + 4 };
  if (k < PLOP) return { ...at, sit: true, arms: UPS };
  // Plop. Sits a moment, surprised, and then likes it.
  if (k < RISE) return { ...at, sit: true, arms: k < PLOP + 5 ? HALF : DOWN, blink: blink || (k >= PLOP && k < PLOP + 5) };
  const step = Math.floor(k / 4) % 4;
  if (k < SNAP) return { ...at, face: 0, arms: DOWN, step: k >= RISE + 8 ? step : undefined, look: k >= SNAP - 12 ? [-1, 0] : undefined };
  if (k < WRING) return { ...at, face: 0, arms: AWAY, hold: k >= SNAP + 6 ? dripping(k) : undefined, lean: k >= 190 && k < 198 ? .06 * Math.sin(k * Math.PI / 2) : 0 };
  if (k < BACK - 4) {
    const twist = Math.sin((k - WRING) * Math.PI / 6);
    return { ...at, face: 2, lean: .09 * twist, arms: [[-1, -.14 + .05 * twist, -.22, -.24], [1, -.14 - .05 * twist, -.22, -.24]], hold: k >= WRING + 4 ? wringing(k) : undefined };
  }
  if (k < ON) return { ...at, face: k < BACK ? 0 : 3, arms: AWAY, step: k >= BACK ? step : undefined };
  // Scooped up, and delighted.
  if (k < UP) return { ...at, face: 0, sit: true, arms: UPS, blink: k >= ON + 6 };
  return { ...at, face: 0, arms: k < UP + 6 ? HALF : DOWN };
}

/** The lip that is nearer than they are: curled under their seat before the jump, and carrying them back up. */
function before(_s: Solids, k: number): Dot[] {
  if (k >= DIP - 5 && k < FLY + 5) {
    const grow = k < DIP + 4 ? 4 + Math.round(4 * ease(k, DIP - 5, DIP + 4)) : 9;
    return lip(COL, k < FLY ? Math.round(row(k)) : tip(k) + 1, grow);
  }
  if (k >= BACK + 6 && k < UP + 3) return lip(COL, k < ON ? tip(k) + 1 : Math.round(row(k)), 8);
  return [];
}

/** Rows up to here are the back stand's own 0; it stands just behind the seat, and everyone is nearer than that. */
const BEHIND = OFF / ROWS - 3.14;
/** The front stand is drawn nearer than they ever are, its dots put back up by as much. */
const AHEAD = -36 / ROWS - 3.14;

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  flat: [puddle],
  stand: [
    { x: -.4, y: BEHIND, draw: behind },
    // Its picture is anchored 36 rows below the ground, so each dot is raised by 36 + OFF to land where `behind`'s would.
    { x: -.4, y: AHEAD, draw: (s, k) => before(s, k).map(([x, y, z, colour]): Dot => [x, y, z + (36 + OFF) / ROWS, colour]) },
  ],
} satisfies Act;
