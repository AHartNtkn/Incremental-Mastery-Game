/** A small moment at the butterfly house (buildings/symmetric.1, sunset-paint.py). A fat run of orange paint trickles down
 *  on to the right-hand lower wing. Somebody strolls up and leans back in it, arms folded, eyes shut, very cool. Squelch.
 *  They stiffen, peel themselves off on strings of paint, and walk away: on their back is half an orange butterfly. They
 *  go round and round after it like a dog after its tail. An idea! Back they go, a little further along, and lean again:
 *  now it is a whole butterfly, both halves alike. They can't see it, but they just know, and stroll off delighted.
 *  At last it dries away, off their back and off the wing.
 *
 *  The wing is in the building's picture, so the paint on it is drawn here, behind them. */
import type { Dot, Solids } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Face, Hold, Pose } from "../../../../../src/life/figure";
import { mod, span, swing } from "../../../../../src/life/motion";
import { C45, line, px } from "../../../../../src/life/pixels";

/** The frames at which things happen. */
const DRIP = 4, GO = 12, THERE = 34, LEAN = 42, SQUELCH = 70, STIFF = 75, PEEL = 92, SNAP = 114, AWAY = 118, TURN = 136, UP = 140,
  STOP = 168, CHASE = 182, DONE = 254, IDEA = 258, BACK = 274, THERE2 = 298, LEAN2 = 306, SQUELCH2 = 320, PEEL2 = 340, FREE = 356,
  FRONT = 374, TURN2 = 396, HOME = 432, DRY = 448, DRY2 = 470;
const LOOP = 480;

/** building.json's `at`. Places are [x, y] from there. */
const AT = [2.9, -.3] as const;
type P = readonly [number, number];
const HERE: P = [0, 0], FIRST: P = [0, 1.45], OFF: P = [.2, -1.3], SEEN: P = [.35, -.3], SECOND: P = [-.7, 1.45], OUT: P = [-.2, -1.3];

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const move = (a: P, b: P, t: number): Pose => ({ dx: a[0] + (b[0] - a[0]) * t, dy: a[1] + (b[1] - a[1]) * t });
const stepping = (k: number) => Math.floor(k / 3) % 4;

const ORANGE = "#f4964c", DEEP = "#d57c47", GOLD = "#f9cc69", LIGHT = "#ffeea2", WHITE = "#faf3e0", DARK = "#461c7a", BODY = "#3a2532", INK = "#2b2140";

/** One wing of the print, its fold down its right side. */
const WING = [
  ".KKK..B",
  "KOOOK.B",
  "KOWWOKB",
  "KOWWOOB",
  "KOOOOOB",
  ".KKOOOB",
  ".KOOOKB",
  ".KOYOKB",
  "..KKK.B",
];
const SMALL = [
  ".KK..B",
  "KOOK.B",
  "KOWOKB",
  "KOOOOB",
  ".KKOOB",
  ".KOYKB",
  "..KK.B",
];
const INKS: Record<string, string> = { K: DARK, O: ORANGE, W: WHITE, Y: LIGHT, B: BODY };
/** The same wing seen from the side: a flap standing off their back. */
const EDGE = [".KK", "KOK", "KWO", "KOO", ".KO", "KOO", "KYK", ".KK"];
/** A scatter from 0 to 1, for things that come and go a few pixels at a time. */
const hash = (c: number, r: number) => mod(Math.sin(c * 12.9898 + r * 78.233) * 43758.5453, 1);
const dried = (k: number) => span(k, DRY, DRY2);

/** The print on their back: 1 wing or 2. */
function print(wings: 1 | 2, k: number, p: Body, shoulder: number): Dot[] {
  const gone = dried(k), dots: Dot[] = [], mid = Math.round((shoulder * .9 + p.up) * 10 * C45) + (shoulder < 1 ? 1 : 0);
  // A short back takes a smaller one.
  const art = shoulder < 1 ? SMALL : WING, w = art[0].length, top = art.length >> 1;
  const put = (c: number, r: number, q: string) => { if (q in INKS && hash(c, r) >= gone) dots.push(px(c, r, INKS[q], -.6)); };
  if (p.face === 2) {
    art.forEach((row, j) => [...row].forEach((q, i) => {
      put(i - w, mid + top - j, q);
      if (wings === 2) put(w - 1 - i, mid + top - j, q);
    }));
    // One wing alone ends flat at the fold; two share a body with a pair of feelers.
    if (wings === 2) for (const [c, r] of [[-2, 2], [-1, 1], [1, 2], [0, 1]]) put(c, mid + top + r, "K");
  } else if (p.face === 1 || p.face === 3) {
    const back = p.face === 1 ? -1 : 1;
    EDGE.forEach((row, j) => [...row].forEach((q, i) => put(back > 0 ? 5 - i : -6 + i, mid + 4 - j, q)));
  }
  return dots;
}

/** Wide eyes, over their own. */
const startled = (p: Body): Dot[] => {
  const z = p.eyeline ?? 1.3;
  return [-.17, .17].flatMap((x): Dot[] => [[x, -.6, z - .06, INK], [x, -.6, z + .08, INK], [x, -.6, z + .222, WHITE]]);
};
/** Over their head, a "!" or the glint of an idea. */
function over(p: Body, shoulder: number, what: "!" | "idea", age: number): Dot[] {
  const r = Math.round((Math.max(p.eyeline ?? 0, shoulder) + p.up) * 7.07) + 9 + (age < 3 ? age - 2 : 0), dots: Dot[] = [];
  const art = what === "!" ? ["YY", "YY", "YY", "YY", "..", "YY"] : age < 4 ? [".Y.", "YWY", ".Y."] : ["...Y...", ".Y.Y.Y.", "..YWY..", "YYWWWYY", "..YWY..", ".Y.Y.Y.", "...Y..."];
  const w = art[0].length, at = (c: number, d: number) => art[d]?.[c] !== undefined && art[d][c] !== ".";
  for (let c = -1; c <= w; c++) for (let d = -1; d <= art.length; d++) {
    const col = c - Math.floor(w / 2), row = r + art.length - 1 - d;
    if (at(c, d)) dots.push(px(col, row, art[d][c] === "W" ? WHITE : GOLD, -.7));
    else if (at(c - 1, d) || at(c + 1, d) || at(c, d - 1) || at(c, d + 1)) dots.push(px(col, row, BODY, -.7));
  }
  return dots;
}

const HANG: Arm[] = [[-1, .08, 0, -.36], [1, .08, 0, -.36]], FOLDED: Arm[] = [[-1, -.42, .12, -.08], [1, -.42, .16, -.22]], STIFFLY: Arm[] = [[-1, .3, 0, -.24], [1, .3, 0, -.24]];
/** A pose with what is on their back, and over their head. */
function dressed(pose: Pose, wings: 0 | 1 | 2, k: number, extra?: (p: Body, shoulder: number) => Dot[]): Pose {
  const arms = pose.arms ?? HANG;
  const hold: Hold = (_, p, hands) => {
    const shoulder = hands[0][2] - arms[0][3] - p.up;
    return [...(wings ? print(wings, k, p, shoulder) : []), ...(extra?.(p, shoulder) ?? [])];
  };
  return { ...pose, arms, hold };
}

/** Leaning back, very cool. `t` 0 to 1 settles into it, `sink` presses into the paint. */
const cool = (at: P, t: number, shut: boolean, sink: number): Pose =>
  ({ dx: at[0], dy: at[1] + .12 * sink, face: 0, lean: -.13 * t, hop: -.08 * sink, blink: shut, arms: t > .4 ? FOLDED : HANG });

function pose(_: number, k: number): Pose {
  if (k < GO) return { face: k < DRIP + 3 ? 0 : 1, blink: k === 2 };
  if (k < THERE) return { ...move(HERE, FIRST, ease(k, GO, THERE)), face: 2, step: stepping(k) };
  if (k < SQUELCH) return dressed(cool(FIRST, ease(k, THERE + 2, LEAN), k >= LEAN + 3 && !(k >= 56 && k < 62), 0), 0, k);
  if (k < STIFF) return dressed(cool(FIRST, 1, true, Math.sin(Math.PI / 2 * span(k, SQUELCH, STIFF - 1))), 0, k);
  if (k < PEEL) return dressed({ dx: FIRST[0], dy: FIRST[1] + .12, face: 0, hop: -.08, arms: k < STIFF + 4 ? FOLDED : STIFFLY }, 0, k, (p) => startled(p));
  if (k < AWAY) {
    // Gingerly off, tipped forward, the paint hanging on.
    const t = ease(k, PEEL, SNAP);
    return dressed({ dx: FIRST[0], dy: FIRST[1] + .12 - .72 * t, face: 0, lean: k < SNAP ? .04 * Math.sin((k - PEEL) / 3) : 0, hop: k >= SNAP ? .14 * Math.sin(Math.PI * span(k, SNAP, AWAY)) : -.08 * (1 - t), arms: STIFFLY }, 0, k, (p) => (k < SNAP ? startled(p) : []));
  }
  if (k < TURN) return dressed({ ...move([FIRST[0], FIRST[1] - .6], OFF, ease(k, AWAY, TURN)), face: 0, step: stepping(k) }, 1, k);
  if (k < UP) return dressed({ dx: OFF[0], dy: OFF[1], face: k < TURN + 2 ? 3 : 2 }, 1, k);
  if (k < STOP) return dressed({ ...move(OFF, SEEN, span(k, UP, STOP)), face: 2, step: stepping(k) }, 1, k);
  if (k < CHASE) {
    // What's that? A look over one shoulder.
    const face: Face = k < STOP + 6 ? 2 : 1;
    return dressed({ dx: SEEN[0], dy: SEEN[1], face, lean: k >= STOP + 6 ? -.1 : 0 }, 1, k, k >= STOP + 4 ? (p, s) => over(p, s, "!", k - STOP - 4) : undefined);
  }
  if (k < DONE) {
    // Round and round after it, lingering each time its back is to us.
    const turns: [Face, number][] = [[2, 10], [3, 8], [0, 8], [1, 8], [2, 10], [3, 7], [0, 7], [1, 7], [2, 7]];
    let n = 0, from = CHASE;
    while (n < turns.length - 1 && k >= from + turns[n][1]) from += turns[n++][1];
    const face = turns[n][0], a = (k - CHASE) / (DONE - CHASE) * Math.PI * 4, fade = Math.sin(Math.PI * span(k, CHASE, DONE)) ** .3;
    return dressed({ dx: SEEN[0] + .3 * Math.sin(a) * fade, dy: SEEN[1] + .25 * (1 - Math.cos(a)) * fade, face, step: stepping(k), lean: face === 1 ? -.1 : face === 3 ? .1 : .05 * Math.sin(k / 3), arms: [[-1, .2, -.12, -.2], [1, .28, 0, -.1]] }, 1, k);
  }
  if (k < BACK) {
    // Puffed. Then: an idea.
    const t = k - IDEA - 4;
    return dressed({ dx: SEEN[0], dy: SEEN[1], face: 0, blink: k === IDEA - 1 || k === IDEA, hop: t >= 0 && t < 6 ? .25 * Math.sin(Math.PI * t / 6) : 0, arms: t >= 0 ? [[-1, .1, .05, -.3], [1, .26, .1, .34]] : HANG }, 1, k, t >= 0 ? (p, s) => over(p, s, "idea", t) : undefined);
  }
  if (k < THERE2) return dressed({ ...move(SEEN, SECOND, ease(k, BACK, THERE2)), face: 2, step: stepping(k) }, 1, k);
  if (k < PEEL2) {
    const sink = swing(span(k, SQUELCH2, SQUELCH2 + 6));
    return dressed(cool(SECOND, ease(k, THERE2 + 2, LEAN2), k >= LEAN2, sink), 1, k);
  }
  if (k < FREE) {
    const t = ease(k, PEEL2, FREE - 3);
    return dressed({ dx: SECOND[0], dy: SECOND[1] + .12 - .72 * t, face: 0, blink: true, hop: -.08 * (1 - t), arms: STIFFLY }, 2, k);
  }
  const off: P = [SECOND[0], SECOND[1] - .6];
  // A happy wriggle: they just know.
  if (k < FREE + 8) return dressed({ dx: off[0], dy: off[1], face: 0, blink: true, lean: .12 * Math.sin((k - FREE) / 8 * Math.PI * 2), arms: [[-1, .34, .05, .18], [1, .34, .05, .18]] }, 2, k);
  const skip = (k: number) => .2 * Math.abs(Math.sin(k / 8 * Math.PI)), swung = (k: number): Arm[] => [[-1, .24, .14 * Math.sin(k / 8 * Math.PI), -.22], [1, .24, -.14 * Math.sin(k / 8 * Math.PI), -.22]];
  if (k < FRONT + 8) return dressed({ ...move(off, OUT, span(k, FREE + 8, FRONT + 8)), face: 0, step: stepping(k), hop: skip(k - FREE), blink: true, arms: swung(k) }, 2, k);
  if (k < TURN2) return dressed({ dx: OUT[0], dy: OUT[1], face: k < FRONT + 14 ? 3 : 2 }, 2, k);
  if (k < HOME) return dressed({ ...move(OUT, HERE, span(k, TURN2, HOME)), face: 2, step: stepping(k), hop: skip(k - TURN2), arms: swung(k) }, 2, k);
  if (k < DRY2 + 2) return dressed({ face: 2, lean: k < DRY ? .09 * Math.sin((k - HOME) / 16 * Math.PI * 2) : 0, arms: HANG }, 2, k);
  return { face: k < DRY2 + 5 ? 3 : 0 };
}

// The paint on the wing. The stand is placed so that column c, row r are the building's own pixels, counted from the
// middle of its front at the ground; behind everyone who leans there.
const ROWS = 12, WALL = { x: -AT[0], y: ROWS / 7.07 - AT[1] };
const onWing = (c: number, r: number, colour: string) => px(c, r - ROWS, colour);
/** The lower wing's white, inside its purple rim (building.png). */
const inWing = (c: number, r: number) => ((c - 23.5) / 11.5) ** 2 + ((r - 26) / 9.5) ** 2 <= 1;
/** Where the paint pools, spreading `t` 0 to 1 from where the run comes down. */
function pooled(c: number, r: number, t: number) {
  const x = (c - 25) / 11, y = (r - 24.5) / 8.5, ripple = .12 * Math.sin(c * .9) + .1 * Math.sin(r * 1.3 + c * .4);
  return t > 0 && inWing(c, r) && x * x + y * y <= (1 + ripple) * t && r >= 33 - 20 * t;
}

function paint(_: Solids, k: number): Dot[] {
  const dots: Dot[] = [], spread = ease(k, DRIP + 8, THERE), gone = dried(k);
  if (k < DRIP || k >= DRY2) return dots;
  // The run, from the upper wing's orange down to the pool, with a fat drop at its foot.
  const foot = Math.round(39 - 12 * swing(span(k, DRIP, DRIP + 14)));
  for (let r = foot; r <= 40; r++) for (let c = 24; c <= 26; c++) if (hash(c, r) >= gone) dots.push(onWing(c, r, c === 24 ? GOLD : c === 26 ? DEEP : ORANGE));
  if (k < DRIP + 16) for (const c of [23, 24, 25, 26, 27]) for (const r of [foot - 1, foot, foot + 1]) if ((c > 23 && c < 27) || r === foot) dots.push(onWing(c, r, c === 24 && r === foot ? LIGHT : ORANGE));
  // Prints pulled out of it: where their back was, darker.
  const dent = (c: number, r: number, at: number, side: number) => {
    const i = (c - at) * side, j = 27 - r;
    return WING[j]?.[i + 7] !== undefined && i < 0 && "KOWYB".includes(WING[j][i + 7]) ? WING[j][i + 7] : undefined;
  };
  for (let c = 10; c <= 37; c++) for (let r = 15; r <= 37; r++) {
    if (!pooled(c, r, spread) || hash(c, r) < gone) continue;
    const rim = !pooled(c - 1, r, spread) || !pooled(c + 1, r, spread) || !pooled(c, r - 1, spread);
    const shine = !rim && ((c - 19) ** 2 / 6 + (r - 29) ** 2 <= 2 || (c === 31 && r === 28));
    // The two pulled prints are a butterfly too, mirrored about the column between them.
    const mark = (k >= PEEL ? dent(c, r, 25, 1) : undefined) ?? (k >= PEEL2 ? dent(c, r, 24, -1) : undefined);
    dots.push(onWing(c, r, mark ? DEEP : shine ? LIGHT : rim ? DEEP : ORANGE));
  }
  // Slow drips off its lower edge.
  if (k > THERE) for (const [c, long] of [[18, 3], [32, 4]]) {
    let r = 16;
    while (r < 30 && !pooled(c, r, spread)) r++;
    const n = Math.round(long * ease(k, THERE, THERE + 60));
    for (let i = 1; i <= n; i++) if (hash(c, r - i) >= gone) dots.push(onWing(c, r - i, i === n ? DEEP : ORANGE));
  }
  // Strings of paint from the wing to their back, thinning until they part.
  if (k >= PEEL + 2 && k < SNAP + 5) {
    const t = ease(k, PEEL, SNAP), y = AT[1] + FIRST[1] + .12 - .72 * t, x = Math.round((AT[0] + FIRST[0]) * 10);
    // Two either side, out past their edges, pale with a dark underside to show against the orange.
    for (const [side, high, low] of [[-1, 30, 21], [-1, 21, 14], [1, 31, 19], [1, 20, 13]]) {
      const path = line([x + side * 10, high], [x + side * 2, Math.round((y + (low - 6) / 10) * 7.07)]);
      path.forEach(([c, r], i) => {
        const along = i / Math.max(1, path.length - 1), snapped = k >= SNAP && Math.abs(along - .5) < .15 + (k - SNAP) / 8;
        const sag = r - Math.round(3 * t * Math.sin(Math.PI * along));
        if (!snapped) dots.push(onWing(c, sag - 1, "#9e3443"), onWing(c, sag, Math.abs(along - .5) > .3 ? ORANGE : LIGHT));
      });
    }
  }
  return dots;
}

/** Drops that squirt out on each squelch, in front of everyone. */
const NEAR = { x: -AT[0], y: -1 - AT[1] };
function splash(_: Solids, k: number): Dot[] {
  const dots: Dot[] = [];
  for (const [when, at] of [[SQUELCH + 1, FIRST], [SQUELCH2 + 1, SECOND]] as const) {
    const t = span(k, when, when + 12);
    if (t < 0 || t >= 1) continue;
    const x = Math.round((AT[0] + at[0]) * 10), y = Math.round((AT[1] + at[1] + 1) * 7.07);
    for (const [side, far, high, from] of [[-1, 9, 8, 9], [-1, 7, 2, 4], [1, 9, 7, 10], [1, 8, 1, 5]]) {
      const c = x + side * Math.round(5 + far * swing(t)), r = y + from + Math.round(high * Math.sin(Math.PI * t) - 5 * t * t);
      dots.push(px(c, r, ORANGE), px(c + side, r, ORANGE), px(c, r + 1, LIGHT), px(c + side, r + 1, ORANGE), px(c, r - 1, DEEP));
      if (t < .5) for (let i = 0; i < 3; i++) dots.push(px(x + side * (8 + i + Math.round(6 * t)), y + from + (high > 4 ? 4 + i : -3 - i), BODY));
    }
  }
  return dots;
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [{ ...WALL, draw: paint }, { ...NEAR, draw: splash }],
} satisfies Act;
