// The dare at the crocodile house (buildings/climb.2). Someone tiptoes into the open mouth, looking up at the teeth,
// strikes a hero's pose and counts to three on their own fingers: one, two... and the upper jaw creaks. A crumb of dust,
// a shine on a tooth, and the crocodile's eyes roll down to look. They are out in one leap before three, and from the
// safety of the ground below hold up three fingers to us, very proud, knees still knocking.
//
// The eyes are drawn over building.png's own (and stay clear of eyelids.png's lids). The bottom teeth in front of them
// are bottom-teeth.png's pixels, columns 104 to 135 and rows 80 to 89.
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Hold, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px, spot, stamp } from "../../../../../src/life/pixels";

const LOOP = 252;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const within = (k: number, a: number, b: number) => k >= a && k < b;

/** How far in they dare to go, from where they came in. */
const DEEP = .7;
/** A step further back inside the mouth, so that their knees show above the lower teeth. */
const NEAR = .45;
/** Creak; they spring; they land. */
const CREAK = 136, LEAP = 160, LAND = 176;

/** Where they are safe: at street level on the sandy bank before the left paw, clear of the reeds and the 52. And the
 *  place on the bottom lip they hop up to on the way back, between two teeth. Each as dx and dy from their seat, which is
 *  up in the mouth (building.json, 2.72 high). */
const GROUND: [number, number] = [-2.3 - -1.8, -1.4 - 2.72 - 1.2], LIP: [number, number] = [-.7, NEAR - .7];

// ---- Arms, hands and knees of their own. ----

function limb(s: Solids, a: V3, b: V3, r = .075) {
  for (let i = 0; i < 7; i++) s.ball("black", mix(a[0], b[0], i / 6), mix(a[1], b[1], i / 6), mix(a[2], b[2], i / 6), r);
}
/** No reach at all: what the hold is then given as hands are the two shoulders. */
const SHOULDERS: Arm[] = [[-1, 0, 0, 0], [1, 0, 0, 0]];

/** A hand with one, two or three fingers up, each two pixels wide. One is a lone pointing finger on a small fist; two and
 *  three stand on a broad palm, a dark line between them. */
const ONE = ["...kk...", "..khhk..", "..khhk..", "..khhk..", "..khhk..", ".kkhhkk.", "khhkkhhk", "khhhhhhk", ".khhhhk.", "..kkkk.."];
const HANDS = [ONE, ...[2, 3].map((n) => {
  const up = (yes: string, no: string) => [0, 1, 2].map((i) => (i < n ? yes : no)).join("");
  const sides = up("khh", "...") + ".", finger = sides.slice(0, 3 * n) + "k" + sides.slice(3 * n + 1);
  const knuckles = up("khh", "kkk") + "k";
  return [up(".kk", "...") + ".", finger, finger, finger, knuckles, "khhhhhhhhk", "khhhhhhhhk", ".khhhhhhk.", "..kkkkkk.."];
})];
const SKIN = { h: "#e9dabc", k: "#230820" };

/** A fist on the hip, the elbow out. */
function onHip(s: Solids, shoulder: V3, q: number) {
  const [x, y, z] = shoulder, elbow: V3 = [x + q * .24, y - .06, z - .14], fist: V3 = [x - q * .02, y - .2, z - .3];
  limb(s, shoulder, elbow);
  limb(s, elbow, fist);
  s.ball("black", ...fist, .11);
}

/** Legs with knees in them, knocking: -1 knees apart, 1 knees together. */
function knees(s: Solids, knock: number) {
  const legs = s.list.filter((q) => q.colour === "#38343f" && q.lo[2] < .1);
  if (!legs.length) return;
  const top = Math.max(...legs.map((q) => q.hi[2]));
  s.list = s.list.filter((q) => !legs.includes(q));
  for (const q of [-1, 1]) {
    const hip: V3 = [q * .17, 0, top], knee: V3 = [q * (.17 - .14 * knock), -.06, top * .5], foot: V3 = [q * .24, 0, .1];
    limb(s, hip, knee, .09);
    limb(s, knee, foot, .09);
    s.ball("black", foot[0] + q * .04, -.05, .08, .13, .7);
  }
}

/** Little shivers beside the knees. */
const shivers = (n: number): Dot[] => [-1, 1].flatMap((q) => [1, 3].flatMap((r, i) => [px(q * (6 + ((n + i) % 2)) - (q > 0 ? 1 : 0), r, "#faf3e0", -.6)]));

/** The hero: left fist on the hip; the right one too, or else up and counting. */
const hero = (fingers: number, rise = 1): Hold => (s, _p, hands) => {
  if (fingers === 0) { onHip(s, hands[0], -1); onHip(s, hands[1], 1); return; }
  onHip(s, hands[1], 1);
  return counting(s, hands[0], fingers, rise);
};
/** An arm raised to side q, its hand showing the count to us. */
function counting(s: Solids, shoulder: V3, fingers: number, rise: number, q = -1): Dot[] {
  const [x, y, z] = shoulder, to: V3 = [x + q * mix(.16, .24, rise), y - .2, z + mix(-.2, .14, rise)];
  limb(s, shoulder, to);
  const [c, r] = spot(to);
  const art = HANDS[fingers - 1], wide = art[0].length;
  return stamp(art, SKIN, c - (q < 0 ? wide - 3 : 3), r + art.length - 1, to[1] - .2);
}

/** Their own shadow and body stay; knees knock under them, and three fingers are held high. */
const proud = (rise: number, knock: number, n: number): Hold => (s, _p: Body, hands) => {
  const [left, right] = hands;
  knees(s, knock);
  onHip(s, left, -1);
  return [...counting(s, right, 3, rise, 1), ...shivers(n)];
};

// ---- What they do. ----

/** Three careful steps in, with a stop between each to look up: from, to. */
const STEPS: [number, number][] = [[18, 28], [34, 44], [50, 60]];
const BLINKS = [8, 9, 47, 48, 82, 83, 112, 113, 196, 197, 246, 247];

function pose(_seat: number, k: number): Pose {
  const blink = BLINKS.includes(k);
  // Just in, a look up at all those teeth.
  if (k < 14) return { face: 0, blink, look: k >= 4 ? [1, 1] : [0, 0] };
  // Tiptoe... tiptoe... tiptoe.
  if (k < 64) {
    const gone = STEPS.reduce((sum, [a, b]) => sum + ease(k, a, b) / STEPS.length, 0);
    const going = STEPS.some(([a, b]) => within(k, a, b));
    return {
      face: 1, blink, dx: DEEP * gone, dy: NEAR * gone, hop: going ? .14 + (k % 6 < 3 ? .07 : 0) : .1,
      step: going ? Math.floor(k / 3) % 4 : undefined, look: [going ? 0 : 1, 1],
      arms: [[-1, .02, .3, -.12], [1, .02, .3, -.12]],
    };
  }
  const there = { face: 0 as const, dx: DEEP, dy: NEAR };
  const stance: [number, number, number][] = [[.04, 0, 0], [.24, .26, 0]];
  // Behold! Fists on hips, one foot forward.
  if (k < 88) return { ...there, blink, hop: .2 * Math.sin(Math.PI * span(k, 66, 76)) * (within(k, 66, 76) ? 1 : 0), legs: stance, arms: SHOULDERS, hold: hero(0) };
  // One... two...
  if (k < CREAK + 4) {
    const fingers = k < 112 ? 1 : 2, from = fingers === 1 ? 88 : 112;
    return { ...there, blink, legs: stance, hop: within(k, from, from + 8) ? .1 * Math.sin(Math.PI * span(k, from, from + 8)) : 0, arms: SHOULDERS, hold: hero(fingers, ease(k, from, from + 7)) };
  }
  // ...creak? Stock still, eyes up; then a crouch.
  if (k < LEAP) {
    const crouch = ease(k, LEAP - 7, LEAP);
    return { ...there, look: [1, 1], legs: stance, hop: -.14 * crouch, arms: SHOULDERS, hold: hero(2) };
  }
  // Out, in one, all the way down to the ground. (A pixel sunk, so that no shadow flies with them.)
  if (k < LAND) {
    const t = span(k, LEAP, LAND);
    return {
      face: 0, dx: mix(DEEP, GROUND[0], swing(t)), dy: mix(NEAR, GROUND[1], t * t), hop: .95 * Math.sin(Math.PI * t), sunk: .14,
      legs: [[.22, 0, .22], [.22, 0, .22]], arms: [[-1, .34, 0, .32], [1, .34, 0, .32]],
    };
  }
  const safe = { face: 0 as const, dx: GROUND[0], dy: GROUND[1] };
  // Down with a bump.
  if (k < 183) return { ...safe, blink: k < 179, hop: -.14 * Math.sin(Math.PI * span(k, LAND, 183)), arms: [[-1, .36, 0, -.02], [1, .36, 0, -.02]] };
  // "Three!" Very proud. The knees have not heard.
  if (k < 214) {
    const n = Math.floor(k / 3) % 2;
    return { ...safe, blink, lean: n ? .03 : -.03, arms: SHOULDERS, hold: proud(ease(k, 183, 191), n ? 1 : -.4, n) };
  }
  // And back: a hop up on to the bottom lip, and a second to where they came in.
  const up: Arm[] = [[-1, .3, 0, .18], [1, .3, 0, .18]];
  if (k < 218) return { ...safe, hop: -.14 * Math.sin(Math.PI * span(k, 214, 220)) };
  if (k < 228) {
    const t = span(k, 218, 228);
    return { face: 0, dx: mix(GROUND[0], LIP[0], swing(t)), dy: mix(GROUND[1], LIP[1], 1 - (1 - t) ** 2), hop: .7 * Math.sin(Math.PI * t), sunk: .14, arms: up };
  }
  if (k < 232) return { face: 0, dx: LIP[0], dy: LIP[1], hop: -.14 * Math.sin(Math.PI * span(k, 228, 232)) };
  if (k < 241) {
    const t = span(k, 232, 241);
    return { face: 0, dx: LIP[0] * (1 - swing(t)), dy: LIP[1] * (1 - swing(t)), hop: .55 * Math.sin(Math.PI * t), arms: up };
  }
  return { face: 0, blink };
}

// ---- The crocodile. Its pictures are placed by the building's own columns and rows (from the foot of its front). ----

/** Where seat 0 is (building.json), and two places for pieces to stand: behind whoever is in the mouth, and before them.
 *  Each is a whole number of rows from the building's foot. */
const AT = { x: -1.8, y: 1.2, z: 2.72 };
const piece = (rows: number, paint: (k: number) => Dot[]) => ({
  x: -AT.x, y: rows / (10 * C45) - AT.z - AT.y,
  draw: (_s: Solids, k: number) => paint(k).map(([x, y, z, c]): Dot => [x, y, z - rows / (10 * C45), c]),
});

const WHITE = "#faf3e0", PUPIL = "#230820", RIM = "#2d514a";
/** An eye that has bulged down to look, and its pupil, drawn a row or two lower as it goes. */
const EYE = [".wwwwww.",
             "wwwwwwww",
             "wwwwwwww",
             "wwwwwwww",
             "wwwwwwww",
             "gwwwwwwg",
             ".gggggg."];
const IRIS = [".pp.",
              "pwpp",
              "pppp",
              ".pp."];

/** How far the eyes have rolled down, 0 to 2. */
const rolled = (k: number) => Math.round(2 * (ease(k, CREAK, CREAK + 12) - ease(k, 202, 214)));

function eyes(k: number): Dot[] {
  const down = rolled(k);
  if (!within(k, CREAK, 214)) return [];
  // They follow the leap out.
  const aside = Math.round(mix(1, 0, ease(k, LEAP, LAND)));
  return [10, 25].flatMap((c) => [
    ...stamp(EYE, { w: WHITE, g: RIM }, c, 45),
    ...stamp(IRIS, { p: PUPIL, w: WHITE }, c + 1 + aside, 45 - down, -.01),
  ]);
}

const DUST = "#d7ae76", SHADE = "#8b5846";
/** A crumb of dust from the upper jaw, a creak, and a shine on a tooth. */
function creak(k: number): Dot[] {
  const dots: Dot[] = [];
  const t = span(k, CREAK, CREAK + 18);
  if (t >= 0 && t < 1) {
    const r = Math.round(mix(40, 28, t * t));
    dots.push(...stamp([".dd", "ddd", "ss."], { d: DUST, s: SHADE }, -2, r));
    for (const [c, lag] of [[3, 3], [-4, 6]]) if (t * 18 >= lag) dots.push(px(c, Math.round(mix(39, 28, ((t * 18 - lag) / 18) ** 2)), DUST));
  }
  // Two little jolts in the jaw, twice over.
  if (within(k, CREAK - 2, CREAK + 6) || within(k, CREAK + 9, CREAK + 16)) for (const [c, r] of [[4, 40], [5, 41], [6, 41], [5, 37], [6, 38], [7, 38]]) dots.push(px(c, r, WHITE), px(c, r - 1, PUPIL));
  return dots;
}

const STAR = ["..a..",
              "..b..",
              "abbba",
              "..b..",
              "..a.."];
function shine(k: number): Dot[] {
  if (!within(k, CREAK + 6, CREAK + 20)) return [];
  const small = k < CREAK + 9 || k >= CREAK + 17;
  return stamp(small ? [".a.", "aba", ".a."] : STAR, { a: "#ffeea2", b: WHITE }, small ? 1 : 0, small ? 34 : 35);
}

/** The lower teeth as bottom-teeth.png has them, from column -36, row 27. */
const TEETH = [
  "...............a................",
  ".....ab........a........ac......",
  ".....aa.......adc......eaa......",
  "....afdbe....afdgb.he..afdb.....",
  "...affdgie...ffddieehhfffdgie...",
  "..idffdgij..fffddgi..efffdgik...",
  "..affdddgi..fffddgi..dffdddgi...",
  "..fffdddgg.dfffddggildffdddgil..",
  "..fffdddgi..fffdddgllfffdddggl..",
  "...ffdddg....ffddd....ffdddg....",
];
const IVORY = { a: "#8b7cac", b: "#5e448b", c: "#745f99", d: "#e6e3e3", e: "#9e3443", f: "#faf3e0", g: "#c8c1c8", h: "#c34a48", i: "#b4abc2", j: "#7c2938", k: "#6f0f32", l: "#54924f" };

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 }],
  least: 1,
  pose,
  stand: [
    piece(31, (k) => [...eyes(k), ...creak(k)]),
    { needs: "top-teeth", ...piece(30, shine) },
    { needs: "bottom-teeth", ...piece(21, () => stamp(TEETH, IVORY, -36, 27)) },
  ],
} satisfies Act;
