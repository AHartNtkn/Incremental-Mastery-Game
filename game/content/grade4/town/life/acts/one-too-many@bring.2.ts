/** A small moment at the packing house: there is one ball too many, and someone tries to find it a home. They pick it up
 *  off its saucer, hold it out over each tub in turn, shake their head every time (it would not be fair on the other
 *  two), give us a look, put it back and pat it. */
import type { Dot, Solids, V3 } from "../../../../../src/life/draw";
import type { Act, Body, Face, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { px, spot, stamp } from "../../../../../src/life/pixels";

/** The seat in the building's units (building.json), and the ball on its saucer and the tubs (building.py). */
const AT = [2.9, -1.7], SAUCER: V3 = [2.2, -1.2, .6], R = .4, TUBS = [-4.45, 0, 4.45];
/** Where they stand: at the saucer, and beside each tub, a little behind its middle so the ball shows above it. */
const BY = .2, BESIDE = 1.12, BACK = -.45, AISLE = -2;

const LIFT = 22, DOWN = 306;
/** An offer: turn and raise the ball, look into the tub, shake, lower it. */
const OFFER = 42, SHAKE = 16, SHAKEN = 36, LOOKED = 292;

/** The ball, pixel for pixel as building.png has it on its saucer. */
const BALL = ["...aa...", ".aabbac.", "abbbbddc", "abbbbddc", "abbbbddc", "abbbddec", ".ddddef.", "..eeef.."];
const REDS = { a: "#6f0f32", b: "#e16052", c: "#4e0632", d: "#c34a48", e: "#9e3443", f: "#7c2938" };
const ballAt = (v: V3) => { const [c, r] = spot(v); return stamp(BALL, REDS, c - 4, r + 4, v[1]); };

/** Walks, each from a frame to a frame by way of places [dx, dy] from the seat. */
const at = (x: number, y: number): [number, number] => [x - AT[0], y - AT[1]];
const HOME = at(AT[0] + BY, AT[1]);
const TUB = [at(TUBS[0] + BESIDE, BACK), at(TUBS[1] - BESIDE, BACK), at(TUBS[2] - BESIDE, BACK)];
const OFFERS = [72, 126, 214];
const WALKS: [from: number, to: number, way: [number, number][]][] = [
  [4, 12, [[0, 0], HOME]],
  [34, OFFERS[0], [HOME, at(2.6, AISLE), at(-2.5, AISLE), TUB[0]]],
  [OFFERS[0] + OFFER, OFFERS[1], [TUB[0], TUB[1]]],
  [OFFERS[1] + OFFER, OFFERS[2], [TUB[1], at(-.4, AISLE), at(2.7, AISLE), TUB[2]]],
  [OFFERS[2] + OFFER, 264, [TUB[2], HOME]],
  [332, 340, [HOME, [0, 0]]],
];

/** Where they are at frame k, and which way they walk, if they do. */
function place(k: number): { dx: number; dy: number; going?: Face } {
  let here: [number, number] = [0, 0];
  for (const [a, b, way] of WALKS) {
    if (k < a) break;
    if (k >= b) { here = way[way.length - 1]; continue; }
    const long = way.slice(1).map((p, i) => Math.hypot(p[0] - way[i][0], p[1] - way[i][1]));
    // Eased only at the very start and end.
    const t = span(k, a, b);
    let far = (.7 * t + .3 * swing(t)) * long.reduce((s, l) => s + l, 0), i = 0;
    while (i < long.length - 1 && far > long[i]) far -= long[i++];
    const u = far / long[i], [p, q] = [way[i], way[i + 1]];
    return { dx: p[0] + (q[0] - p[0]) * u, dy: p[1] + (q[1] - p[1]) * u, going: q[0] < p[0] ? 3 : 1 };
  }
  return { dx: here[0], dy: here[1] };
}

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const limb = (s: Solids, from: V3, to: V3) => {
  for (let i = 0; i < 9; i++) s.ball("black", ...mix(from, to, i / 8), .075);
  s.ball("black", ...to, .11);
};

function pose(_seat: number, k: number): Pose {
  const { dx, dy, going } = place(k);
  const offer = OFFERS.findIndex((from) => k >= from && k < from + OFFER), t = offer < 0 ? -1 : k - OFFERS[offer];
  const shaking = t >= SHAKE && t < SHAKEN;
  const no = shaking ? Math.sin((2 * Math.PI * (t - SHAKE)) / 10) : 0;
  const looking = k >= 264 && k < LOOKED;
  const face: Face = going ?? (offer >= 0 || looking ? 0 : 3);
  const sway = Math.round(no * 1.2) * .1;
  return {
    dx: dx + sway, dy, face,
    lean: sway * .8,
    step: going === undefined ? undefined : Math.floor(k / 3) % 4,
    blink: shaking || [2, 3, 52, 53, 180, 181, 282, 283, 342, 343].includes(k),
    // Both arms start at the shoulders and are drawn here, to wherever the ball is.
    arms: [[-1, 0, 0, 0], [1, 0, 0, 0]],
    hold(s, p: Body, hands): Dot[] {
      const [left, right] = hands, sh = left[2];
      const saucer: V3 = [SAUCER[0] - AT[0] - dx - sway, SAUCER[1] - AT[1] - dy, SAUCER[2]];
      const hang = (h: V3): V3 => [h[0] + (p.fx ? 0 : Math.sign(h[0]) * .12), h[1] - (p.fx ? 0 : .05), h[2] - .36];
      // Carried low in front, in both hands.
      const reach = Math.max(Math.abs((left[0] + right[0]) / 2) + .1, .62);
      const carry: V3 = p.fx ? [p.fx * reach, -.05, sh - .15] : [0, -.55, Math.min(Math.max(.55, sh - .4), (p.eyeline ?? 2) - .55)];
      const beside = (b: V3): [V3, V3] => (p.fx
        ? [[b[0] - p.fx * .18, b[1] - R * .9, b[2] - .12], [b[0] - p.fx * .18, b[1] + R * .9, b[2] - .12]]
        : [[b[0] - R, b[1] - .1, b[2] - .12], [b[0] + R, b[1] - .1, b[2] - .12]]);
      // Which hand is which side of the ball, seen from us.
      const two = (b: V3, much: number) => {
        const [a, c] = beside(b), swap = p.fx ? left[1] > right[1] : left[0] > right[0];
        const l = mix(hang(left), swap ? c : a, much), r = mix(hang(right), swap ? a : c, much);
        limb(s, left, l);
        limb(s, right, r);
        if (much === 1) grips.push(l, r);
      };
      let ball: V3 | undefined;
      // Hands on the ball, which is drawn over the arms.
      const grips: V3[] = [];
      if (offer >= 0) {
        // Held out over the tub on one hand, up on tiptoe if need be.
        const q = offer === 0 ? -1 : 1, up = ease(t, 0, 10) - ease(t, SHAKEN + 1, OFFER);
        const hop = Math.max(0, 1.2 - sh) * .6 * up;
        p.pose.hop = hop;
        const own = q < 0 === left[0] < right[0] ? left : right, other = own === left ? right : left;
        const out: V3 = [q * BESIDE - q * .08 - sway, -.1, Math.max(2.1, sh + .85)];
        ball = mix(carry, out, up);
        const under: V3 = [ball[0] - q * .14, ball[1] - .12, ball[2] - R - .02];
        limb(s, own, under);
        grips.push(under);
        // The other hand lets go.
        limb(s, other, mix([ball[0] + q * R, ball[1] - .1, ball[2] - .12], hang(other), Math.min(1, up * 1.6)));
      } else if (k >= LIFT && k < DOWN) {
        ball = k < 34 ? mix(saucer, carry, ease(k, LIFT, 34)) : k >= DOWN - 12 ? mix(carry, saucer, ease(k, DOWN - 12, DOWN)) : carry;
        two(ball, 1);
      } else if (k >= 12 && k < LIFT) {
        two(saucer, ease(k, 12, LIFT));
      } else if (k >= DOWN && k < DOWN + 22) {
        // Both hands let go, then one gives it two little pats.
        const away = ease(k, DOWN, DOWN + 5), back = ease(k, DOWN + 17, DOWN + 22);
        const near = left[1] < right[1] ? left : right, far = near === left ? right : left;
        const [a] = beside(saucer);
        limb(s, far, mix(a, hang(far), away));
        const lift = .3 * Math.abs(Math.sin((Math.PI * Math.max(0, k - DOWN - 5)) / 6)) * (k < DOWN + 17 ? 1 : 0);
        const top: V3 = [saucer[0] + .08, saucer[1] - .15, saucer[2] + R + .05 + lift];
        const hand = mix(mix(a, top, away), hang(near), back);
        limb(s, near, hand);
        if (away === 1 && back === 0) grips.push(hand);
      } else {
        limb(s, left, hang(left));
        limb(s, right, hang(right));
      }
      // Up there, its shadow would be painted across the tub and the wall: only the ground about their feet.
      if (offer >= 0) s.floor = [-3, 3, -3, .35];
      const dots: Dot[] = ball ? ballAt(ball) : [];
      for (const [gx, gy, gz] of grips) {
        const [c, r] = spot([gx, gy, gz]);
        for (const [i, j] of [[-1, 0], [0, 0], [-1, -1], [0, -1]]) dots.push(px(c + i, r + j, "#3a2532", gy));
      }
      if (!shaking) return dots;
      // "No, no": a little curl each side above the head, whichever way it swings.
      const top = Math.max(...s.list.filter((o) => Math.abs((o.lo[0] + o.hi[0]) / 2 + sway) < .45).map((o) => o.hi[2]));
      const [u, v] = [Math.round(-sway * 10), Math.round((top + .15) * 7.07)], side = no > 0 ? 1 : -1;
      return [...dots, ...[[5, 0], [6, 1], [6, 2], [5, 3], [8, 1], [8, 2]].map(([c, r]) => px(u + (side > 0 ? c : -1 - c), v + r - 1, "#faf3e0", -.6))];
    },
  };
}

// ---- the empty saucer, over the building's picture while the ball is away ----

/** The pixels that the ball changes, as the building draws them without it (building.py less its last ball, over the
 *  town's ground): on the bare paving, and on the Sock-Skating Planks. A letter a pixel, from column 15 of the building's
 *  middle and the row just below its front's foot. */
const COLOURS: Record<string, string> = {
  a: "#b1a9ba", b: "#a096b4", c: "#c39d63", d: "#e3b347", e: "#faf3e0", f: "#c8c1c8", g: "#f9cc69", h: "#d7ae76", i: "#a57c5f", j: "#e4bd83",
};
const PAVED = [
  "......aa..........", "....aabaaa........", "...aaaaaaaa.......", "...accccccaaa.....", "...deeeeeecdaaa...", "aa.eeeeeeeedaaaa..",
  "...eeeeeeeeddaaff.", "f.deeeeeeeeddffff.", "f.de.eeeeeed..ffff", "f..d...ee.d.......", ".f......g.........",
];
const PLANKS = [
  "......aa..........", "....hihhhh........", "...hhihhhhh.......", "...hcccccchhi.....", "...deeeeeecdihh...", "jj.eeeeeeeedijjj..",
  "...eeeeeeeeddjjjj.", "j.deeeeeeeeddjjjj.", "j.de.eeeeeed..jjjj", "j..d...ee.d.......", ".j......g.........",
];
/** The stand's place: far enough back to be drawn before whoever stands there, its column and row on the building. */
const STAND = [2, 0];
const empty = (rows: string[]) => (_s: Solids, k: number): Dot[] => (k < LIFT || k >= DOWN ? [] : rows.flatMap((row, j) =>
  [...row].flatMap((c, i) => (c in COLOURS ? [px(15 + i - STAND[0] * 10, -1 - j, COLOURS[c])] : []))));

const [x, y] = at(STAND[0], STAND[1]);
export default {
  loop: 348,
  when: [],
  seats: [{ x: 0, y: 0, face: 3 }],
  least: 1,
  pose,
  stand: [
    { x, y, draw: empty(PAVED) },
    { needs: "plank-deck", x, y, draw: empty(PLANKS) },
  ],
} satisfies Act;
