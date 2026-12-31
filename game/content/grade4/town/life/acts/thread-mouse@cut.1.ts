/** The thread mouse of the ribbon shop cut.1, who collects snipped ends. It peeks out from behind the right reel with its
 *  nose going, comes back out trotting along the foot of the wall with a scrap of ribbon, sits up and sniffs, ties the
 *  scrap round its middle as a sash, admires it, naps on the foot of the reel and slips home behind it.
 *
 *  It is placed pixel by pixel. An activity that meets it (`instead: "thread-mouse@cut.1"`) draws it with `mouse` from a
 *  `stand` at `STAND` from the place its building.json gives it, and begins and ends with `own(0)`, when it is at home. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { px } from "../../../../../src/life/pixels";

/** The stand, from building.json's place (5, -1.5): at x = 3, y = 0 of the building, so that its pixels are 30 right of
 *  the building's middle and level with the foot of the wall. */
export const STAND = { x: -2, y: 1.5 };
const COL = 30;
/** The column of the building's picture from which the foot of the right reel (building.py) hides what is behind it. */
const reelEdge = (r: number) => (r <= 4 ? 40 : r <= 7 ? 41 : 43);

export type MousePose = {
  /** The middle of its feet, in pixels right and up of the stand. */ at?: [number, number];
  /** -1 to our left, 1 to our right. */ face?: -1 | 1;
  /** On all fours, sitting up and facing us, or curled up asleep. */ as?: "walk" | "sit" | "nap";
  /** Walking, the step: 0 or 1; standing still when not given. */ step?: number;
  /** The nose up a pixel, whiskers out: a twitch. */ nose?: boolean;
  /** Eyes shut; "happy" for shut with pleasure. */ eyes?: "shut" | "happy";
  /** Sitting, the eyes turned down to one side. */ look?: -1 | 1;
  /** Asleep, a breath in. */ breath?: boolean;
  /** The scrap of ribbon: trailing from its mouth, lying beside it, held up, round its back, or tied as a sash. */
  ribbon?: "mouth" | "lying" | "held" | "round" | "sash";
  /** A wave of the trailing ribbon. */ wave?: number;
  /** Behind the right reel: only what is left of the reel's foot shows. */ behind?: boolean;
};

const COLOURS: Record<string, string> = {
  // fur, its light and shade, the dark rim; pink ears, their middles, nose and tail; eye; ribbon and its shade
  f: "#e9e3ee", w: "#fffaf0", s: "#bdb3d2", k: "#382046", p: "#f27f9f", q: "#ffc3cf", n: "#e24a74", t: "#f590ab",
  e: "#160a20", r: "#22d3c5", d: "#0d8a8c", z: "#461c7a", y: "#ffffff",
};

// Rows from the top, facing right; `x` is the column of the middle between its feet, `low` the lowest row's height.
type Sprite = { rows: string[]; x: number; low: number };
const WALK: Sprite = { x: 6, low: 1, rows: [
  "....ppp......",
  "...pqqqp.....",
  "...pqqqp.pp..",
  "....pppffqp..",
  "..fffsssffff.",
  ".fffffffffeff",
  "ffffffffffffn",
  "sfffffwwwww..",
  ".ssfffwwss...",
] };
const SIT: Sprite = { x: 4, low: 1, rows: [
  ".pp...pp.",
  "pqqp.pqqp",
  "pqqpfpqqp",
  ".ppfffpp.",
  "..fefef..",
  "..ffwff..",
  "...wnw...",
  "..ffwff..",
  ".ffwwwff.",
  ".ffwwwff.",
  ".sfwwwfs.",
] };
const NAP: Sprite = { x: 5, low: 0, rows: [
  "......ppp....",
  ".....pqqqp...",
  ".....pqqqppp.",
  "...fffpppfqp.",
  ".ffffffsssfff",
  "fffffffffffff",
  "ffffffffwwwwn",
  "sfffffwwwwww.",
] };

type Cell = [number, number, string];

/** The mouse's pixels, `u` right and `h` up of its feet, before the rim. */
function parts(pose: MousePose) {
  const { as = "walk", face = -1, step, nose = false, eyes, look, ribbon, wave = 0, breath = false } = pose;
  const sprite = as === "sit" ? SIT : as === "nap" ? NAP : WALK;
  const body = new Map<string, Cell>(), loose: Cell[] = [], feet: Cell[] = [];
  const put = (u: number, h: number, c: string) => body.set(`${u},${h}`, [u, h, c]);
  sprite.rows.forEach((row, j) => [...row].forEach((ch, i) => {
    if (ch !== ".") put(i - sprite.x, sprite.low + sprite.rows.length - 1 - j, ch);
  }));

  if (as === "walk") {
    // Eye and nose.
    put(4, 4, eyes ? "s" : "e");
    if (!eyes) put(4, 5, "e");
    if (nose) { put(6, 3, "w"); put(6, 4, "n"); }
    // Little pink feet, under the belly.
    for (const u of step === undefined ? [-4, -3, 2, 3] : step ? [-5, -1, 4] : [-3, 1, 2]) feet.push([u, 0, "p"]);
    // The long tail, up and over behind it.
    const tail: [number, number][] = step ? [[-7, 2], [-8, 2], [-9, 3], [-10, 3], [-11, 4], [-12, 5], [-12, 6], [-12, 7], [-11, 8]]
      : [[-7, 2], [-8, 2], [-9, 2], [-10, 3], [-11, 3], [-12, 4], [-13, 5], [-13, 6], [-12, 7]];
    for (const [u, h] of tail) put(u, h, "t");
  }
  if (as === "sit") {
    if (eyes) for (const u of [-1, 1]) { put(u, 7, eyes === "happy" ? "k" : "s"); }
    else {
      const to = look ?? 0;
      put(-1, 7, "f"); put(1, 7, "f");
      for (const u of [-1, 1]) { put(u + to, 7, "e"); if (!look) put(u, 8, "e"); }
    }
    if (nose) { put(0, 5, "n"); put(0, 6, "n"); put(0, 4, "w"); }
    for (const u of [-2, -1, 1, 2]) feet.push([u, 0, "p"]);
    // Its tail comes round on the ground.
    for (const [u, h] of [[5, 1], [6, 1], [7, 2], [7, 3], [7, 4], [6, 5]]) put(u, h, "t");
  }
  if (as === "nap") {
    put(4, 2, "k"); put(3, 2, "k");
    if (breath) for (const u of [-4, -3, -2]) put(u, u === -3 ? 5 : 4, "f");
    for (const [u, h] of [[-6, 1], [-6, 0], [-5, -1], [-4, -1], [-3, -1], [-2, -1], [-1, -1], [0, -1], [1, -1], [2, -1]]) put(u, h, "t");
  }

  if (ribbon === "sash") {
    if (as === "walk") {
      for (const h of [1, 2, 3, 4, 5]) for (const u of [-4, -3]) if (body.has(`${u},${h}`)) put(u, h, u === -4 ? "d" : "r");
      // The bow's two loops standing up on its back.
      for (const [u, h, c] of [[-4, 5, "r"], [-5, 6, "r"], [-6, 6, "r"], [-5, 5, "d"], [-3, 5, "r"]] as Cell[]) put(u, h, c);
    } else if (as === "nap") {
      for (const h of [1, 2, 3, 4, 5]) for (const u of [-2, -1]) if (body.has(`${u},${h}`)) put(u, h, u === -2 ? "d" : "r");
    } else {
      for (let u = -3; u <= 3; u++) { put(u, 3, "r"); if (Math.abs(u) < 3) put(u, 2, "d"); }
      // The bow on its hip.
      for (const [u, h, c] of [[3, 3, "d"], [4, 4, "r"], [5, 4, "r"], [4, 3, "r"], [4, 2, "r"], [5, 2, "r"], [2, 1, "r"], [2, 0, "d"]] as Cell[]) put(u, h, c);
    }
  }
  if (ribbon === "held") {
    // Stretched between its paws, in front of it.
    for (let u = -5; u <= 5; u++) { put(u, Math.abs(u) > 3 ? 4 : 3, "r"); if (Math.abs(u) < 3) put(u, 2, "d"); }
    for (const [u, h] of [[-6, 3], [-6, 2], [6, 3], [6, 2]]) put(u, h, "r");
    for (const u of [-4, 4]) put(u, 4, "p");
  }
  if (ribbon === "round") {
    // Round its back, the two ends pulled out wide.
    for (let u = -6; u <= 6; u++) put(u, 3, Math.abs(u) > 4 ? "d" : "r");
    for (const [u, h] of [[-7, 4], [7, 4], [-7, 2], [7, 2]]) put(u, h, "r");
    for (const u of [-4, 4]) put(u, 4, "p");
  }
  if (ribbon === "lying") for (const [u, h] of [[-12, 0], [-11, 0], [-10, 1], [-9, 1], [-8, 0], [-7, 0], [-6, 0]]) loose.push([u, h, "r"], [u, h - 1, "d"]);
  if (ribbon === "mouth") {
    // From its mouth down to the ground, under its belly, and fluttering on behind it.
    loose.push([6, 2, "r"], [6, 1, "r"], [6, 0, "r"], [5, -1, "r"]);
    for (let u = 4; u >= -15; u--) {
      const h = -1 + (u < -6 ? Math.round(1 + Math.sin((u + wave) / 1.5)) : 0);
      loose.push([u, h, "r"]);
      if (u < -5) loose.push([u, h - 1, "d"]);
    }
  }
  return { body: [...body.values()], loose, feet, face: as === "sit" ? 1 : face };
}

export function mouse(_s: Solids, pose: MousePose = {}): Dot[] {
  const { at = [0, 0], behind = false } = pose;
  const { body, loose, feet, face } = parts(pose);
  const has = new Set(body.map(([u, h]) => `${u},${h}`));
  // A dark line all about the fur and ears, so that it reads on grass and wall alike; the thin tail has none.
  const rim = new Map<string, Cell>();
  for (const [u, h, c] of body) if (c !== "t") for (const [a, b] of [[u - 1, h], [u + 1, h], [u, h + 1], [u, h - 1]])
    if (!has.has(`${a},${b}`)) rim.set(`${a},${b}`, [a, b, "k"]);
  // The ribbon on the ground lies under the rim, the pink feet over it.
  return [...loose, ...rim.values(), ...body, ...feet].flatMap(([u, h, c]) => {
    const col = at[0] + face * u, row = at[1] + h;
    return behind && col + COL >= reelEdge(row) ? [] : [px(col, row, COLOURS[c])];
  });
}

const LOOP = 384;
const within = (k: number, a: number, b: number) => k >= a && k < b;
const go = (k: number, a: number, b: number, from: number, to: number) => Math.round(from + (to - from) * swing(span(k, a, b)));

// Columns and rows of the building's picture.
const HOME = 52, PEEK = 39, STOP = 13, FOOT_OF_REEL = 33, LEDGE: [number, number] = [47, -2];

/** Its own day, as `mouse` draws it; nothing while it is at home behind the reel. */
export function own(k: number): MousePose | undefined {
  // A pixel up from the foot of the wall, so that its ribbon clears the bows of the presents in front.
  const at = (c: number, r = 0): [number, number] => [c - COL, r + 1];
  const blink = [66, 92, 162, 224].some((a) => within(k, a, a + 3)) ? "shut" as const : undefined;
  const twitch = (a: number, b: number) => within(k, a, b) && Math.floor((k - a) / 3) % 2 === 0;
  const step = Math.floor(k / 3) % 2;
  // Its nose, then its head, out from behind the reel, and back.
  if (within(k, 36, 108)) {
    const c = k < 56 ? go(k, 36, 48, HOME, PEEK + 2) - (k < 48 ? 0 : go(k, 50, 56, 0, 4)) : k < 96 ? PEEK - 2 : go(k, 96, 108, PEEK - 2, HOME);
    return { at: at(c), behind: true, nose: twitch(58, 72) || twitch(80, 92), eyes: blink };
  }
  // Out with a find.
  if (within(k, 116, 164)) return { at: at(go(k, 116, 164, 56, STOP)), behind: true, step, ribbon: "mouth", wave: Math.floor(k / 4) };
  if (within(k, 164, 172)) return { at: at(STOP), ribbon: "mouth", nose: twitch(164, 172) };
  // Sits up and sniffs.
  if (within(k, 172, 194)) return { at: at(STOP), as: "sit", ribbon: "lying", nose: twitch(174, 192), eyes: blink };
  // Ties it on: up in its paws, round its back, a tug and another, done.
  if (within(k, 194, 206)) return { at: at(STOP), as: "sit", ribbon: "held", look: k < 200 ? -1 : 1 };
  if (within(k, 206, 224)) {
    const tug = within(k, 210, 214) || within(k, 218, 222);
    return { at: at(STOP, tug ? 1 : 0), as: "sit", ribbon: tug ? "round" : "held", eyes: tug ? "shut" : undefined };
  }
  // Admires it: a look down at the bow, a proud little bob, and one side and then the other.
  if (within(k, 224, 240)) return { at: at(STOP), as: "sit", ribbon: "sash", look: 1, eyes: blink };
  if (within(k, 240, 250)) return { at: at(STOP, within(k, 242, 247) ? 1 : 0), as: "sit", ribbon: "sash", eyes: "happy" };
  if (within(k, 250, 262)) return { at: at(STOP), ribbon: "sash", face: -1 };
  if (within(k, 262, 274)) return { at: at(STOP), ribbon: "sash", face: 1, nose: twitch(268, 274) };
  // Back to the reel and up onto its foot.
  if (within(k, 274, 294)) return { at: at(go(k, 274, 294, STOP, FOOT_OF_REEL)), face: 1, step, ribbon: "sash" };
  if (within(k, 294, 304)) {
    const t = span(k, 294, 303);
    return { at: at(go(k, 294, 303, FOOT_OF_REEL, LEDGE[0]), Math.round(LEDGE[1] * Math.min(1, t) + 6 * Math.sin(Math.PI * Math.min(1, t)))), face: 1, ribbon: "sash" };
  }
  if (within(k, 304, 350)) return { at: at(...LEDGE), as: "nap", face: 1, ribbon: "sash", breath: Math.floor((k - 304) / 12) % 2 === 1 };
  // Wakes, hops down, and home.
  if (within(k, 350, 358)) return { at: at(...LEDGE), ribbon: "sash", nose: twitch(350, 358) };
  if (within(k, 358, 368)) {
    const t = Math.min(1, span(k, 358, 367));
    return { at: at(go(k, 358, 367, LEDGE[0], FOOT_OF_REEL), Math.round(LEDGE[1] * (1 - t) + 6 * Math.sin(Math.PI * t))), ribbon: "sash" };
  }
  if (within(k, 368, 383)) return { at: at(go(k, 368, 382, FOOT_OF_REEL, 56)), face: 1, step, ribbon: "sash", behind: true };
  return undefined;
}

/** A z or two over it while it sleeps. */
function snore(k: number): Dot[] {
  return [312, 330].flatMap((a) => {
    if (!within(k, a, a + 18)) return [];
    const t = k - a, c = LEDGE[0] - COL + 8 + Math.floor(t / 4), r = LEDGE[1] + 9 + Math.floor(t / 3);
    const z = [[0, 3], [1, 3], [2, 3], [2, 2], [1, 1], [0, 0], [1, 0], [2, 0]];
    // White in a dark line, to show on the reel full or bare.
    const rim = z.flatMap(([u, h]) => [[u - 1, h], [u + 1, h], [u, h - 1], [u, h + 1]]);
    return [...rim.map(([u, h]) => px(c + u, r + h, COLOURS.z)), ...z.map(([u, h]) => px(c + u, r + h, COLOURS.y))];
  });
}

export default {
  loop: LOOP, when: [], seats: [], least: 0, pose: () => ({}),
  stand: [{ ...STAND, draw: (s, k) => { const q = mod(k, LOOP), pose = own(q); return pose ? [...mouse(s, pose), ...snore(q)] : []; } }],
} satisfies Act;
