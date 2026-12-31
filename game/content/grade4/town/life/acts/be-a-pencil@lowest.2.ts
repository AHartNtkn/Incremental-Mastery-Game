/** A small moment at the pencil tower (buildings/lowest.2): being one of the pencils on show. A look about, a rubber
 *  round the feet, a paper point on the head, hands together above it, and not a muscle moves: only the eyes. Then a
 *  tickle. The point trembles, and a sneeze sends everything flying. Nobody saw? They put themselves together again,
 *  very slowly; the tickle comes back at once, and they give it up and wander off as themselves. A resident who is a
 *  pencil already simply becomes the pointiest one there is. */
import { draw, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import { SIZE, type Act, type Body, type Face, type Hold, type Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45, px } from "../../../../../src/life/pixels";

const LOOP = 264;
/** The frames at which things happen. */
const BAND = 30, HAT = 36, ON = 48, POINT = 62, TICKLE = 112, SNEEZE = 150, ROUND = 170, AGAIN = 192, DONE = 232, OFF = 248;
const WOOD = "#e4bd83", INK = "#2b2140", PALE = "#faf3e0", CREAM = "#e9dabc";

const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const within = (k: number, a: number, b: number) => k >= a && k < b;
const mix = (a: number, b: number, t: number) => a + (b - a) * t;

type Show = {
  /** How far the rubber is pulled up round the feet, 0 to 1. */ band?: number;
  /** The paper point: where it is, from on the head (0, 0, 0), or gone. */ hat?: V3;
  /** How far the hands have come from hanging (0) to meeting above the point (1). */ reach?: number;
  /** The tremble of the point, in units sideways. */ shake?: number;
  /** Where the eyes have slid, in pixels; left out, they are the resident's own. */ eyes?: number;
  /** Arms flung out, 0 to 1. */ fling?: number;
};

/** How big whoever it is is: half their width and depth about the middle of them, and the top of their head. */
function measure(s: Solids) {
  const top = Math.max(...s.list.map((q) => q.hi[2]));
  const mid = s.list.filter((q) => q.hi[2] > top * .35 && q.lo[2] < top * .55 && q.hi[2] - q.lo[2] > .2);
  const half = Math.min(.55, Math.max(.26, ...mid.map((q) => Math.max(-q.lo[0], q.hi[0]))));
  const deep = Math.min(.45, Math.max(.14, ...mid.map((q) => -q.lo[1])));
  return { top, half, deep };
}

/** Their eyes moved `by` pixels: the face is painted again as it is without them, and two eyes put where they look. */
function glance(s: Solids, p: Body, deep: number, by: number): Dot[] {
  if (p.eyeline === undefined) return [];
  const bare = draw((o) => { o.list = s.list; }, SIZE.w, SIZE.h, SIZE.foot);
  const row = Math.floor((p.eyeline - deep) * C45 * 10), dots: Dot[] = [];
  for (let c = -4; c <= 3; c++) for (let r = row - 1; r <= row + 2; r++) {
    const at = ((SIZE.foot - r - 1) * SIZE.w + c + SIZE.w / 2) * 4;
    if (bare.data[at + 3] === 255) dots.push(px(c, r, "#" + [0, 1, 2].map((i) => bare.data[at + i].toString(16).padStart(2, "0")).join("")));
  }
  for (const c of [-2, 1]) dots.push(px(c + by, row, INK), px(c + by, row + 1, INK));
  return dots;
}

const costume = ({ band = 0, hat, reach, shake = 0, eyes, fling }: Show): Hold => (s, p, hands) => {
  const { top, half, deep } = measure(s), shoulder = hands[0]?.[2] ?? top * .5, out = Math.abs(hands[0]?.[0] ?? half);
  const dots: Dot[] = eyes === undefined ? [] : glance(s, p, deep, eyes);
  // The rubber and its metal ring, from the ground up to the body.
  if (band > 0) {
    const round = Math.abs(half - deep) < .1, high = .66 * band;
    const ring = (mat: string, z: number, h: number, more: number) => (round ? s.cyl(mat, 0, 0, z, half + more, h) : s.box(mat, 0, -deep - more, z, 2 * (half + more), 2 * (deep + more), h));
    ring("#f08c98", 0, high * .76, .02);
    ring("metal", high * .76, high * .24 + .02, .02);
  }
  const tall = .72, wide = Math.min(.36, Math.max(.27, half * .72)), base = top + wide * .5 - .16;
  if (hat) {
    const [x, y, z] = hat, lead = tall * .3;
    s.cone(WOOD, x + shake * .5, y, base + z, wide, wide * .3, tall - lead);
    s.cone("black", x + shake, y, base + z + tall - lead, wide * .34, .03, lead);
  }
  // Long thin arms, up past each side of the head until the hands meet in a sharper point still.
  const limb = (a: V3, b: V3) => { for (let i = 0; i <= 10; i++) s.ball("black", mix(a[0], b[0], i / 10), mix(a[1], b[1], i / 10), mix(a[2], b[2], i / 10), .075); };
  if (reach !== undefined) for (const q of [-1, 1]) {
    const from: V3 = [q * out, 0, shoulder];
    // Out and up past the head, and in to the top.
    const elbow: V3 = [q * (Math.max(out, wide) + mix(.2, .1, reach)) + shake * .5, -.02, mix(shoulder - .25, base + .2, reach)];
    const hand: V3 = [q * mix(out + .12, .05, swing(reach)) + shake, -.02, mix(shoulder - .45, base + tall + .14, reach)];
    limb(from, elbow);
    limb(elbow, hand);
  }
  if (fling !== undefined) for (const q of [-1, 1]) limb([q * out, 0, shoulder], [q * (out + .48 * fling), -.1, shoulder + mix(-.45, .25, fling)]);
  return dots;
};

/** The tickle: little strokes by the nose, more of them as it grows. */
function tickle(p: Body, half: number, deep: number, much: number, k: number): Dot[] {
  const row = Math.floor(((p.eyeline ?? 1.3) - deep) * C45 * 10) - 2, c = Math.round(half * 10) + 2, on = Math.floor(k / 4) % 2;
  return [[c, row + on], [c + 1, row + 1 + on], ...(much > 1 ? [[-c - 1, row + 1 - on], [-c - 2, row + 2 - on]] : []), ...(much > 2 ? [[c, row - 2 - on], [-c - 1, row - 2 + on]] : [])]
    .map(([x, y]) => px(x, y, "#e16052"));
}

const withTickle = (show: Show, much: number, k: number): Hold => (s, p, hands) => {
  const { half, deep } = measure(s);
  return [...(costume(show)(s, p, hands) ?? []), ...(much ? tickle(p, half, deep, much, k) : [])];
};

/** The arms' places are only asked for so that the hold learns where the shoulders are. */
const SHOULDERS: Pose["arms"] = [[-1, 0, 0, 0], [1, 0, 0, 0]];
const posed = (rest: Pose, hold: Hold): Pose => ({ ...rest, arms: SHOULDERS, hold });
const HANG = (side: -1 | 1): [-1 | 1, number, number, number] => [side, .1, 0, -.38];

function pose(_seat: number, k: number): Pose {
  const blink = [4, 5, 68, 69, 106, 107, 258, 259].includes(k);
  if (k < 10) return { blink };
  // Is anybody looking?
  if (k < 24) return { face: k < 17 ? 3 : 1 };
  // Down, and up with a rubber round the feet.
  if (k < HAT) return posed({ hop: -.2 * Math.sin(Math.PI * span(k, 24, HAT)) }, costume({ band: ease(k, BAND - 3, HAT - 1), fling: k < BAND ? 0 : .1 }));
  // On goes the point.
  if (k < ON) return posed({ blink: k >= ON - 3 }, costume({ band: 1, hat: [0, -.3 * (1 - ease(k, HAT, ON - 2)), -1.1 * (1 - ease(k, HAT, ON - 2))], reach: .75 * Math.sin(Math.PI * span(k, HAT - 4, ON + 6)) }));
  if (k < POINT) return posed({ hop: .1 * ease(k, ON + 6, POINT) }, costume({ band: 1, hat: [0, 0, 0], reach: ease(k, ON, POINT) }));
  const stiff: Show = { band: 1, hat: [0, 0, 0], reach: 1 };
  // A pencil. Only the eyes: this way, and that.
  if (k < TICKLE) return posed({ hop: .1, blink }, costume({ ...stiff, eyes: within(k, 74, 86) ? 1 : within(k, 90, 102) ? -1 : 0 }));
  // The nose. It trembles more and more; three breaths in, each higher than the last.
  if (k < SNEEZE) {
    const much = k < 124 ? 1 : k < 138 ? 2 : 3;
    const breath = k < 124 ? 0 : k < 134 ? .08 * ease(k, 124, 130) : k < 144 ? mix(.08, .16, ease(k, 134, 140)) - .06 * ease(k, 130, 134) : .1 + .16 * ease(k, 144, SNEEZE - 1);
    const shake = k < 120 ? 0 : (Math.floor(k / 3) % 2 ? 1 : -1) * (much > 2 ? .1 : .06);
    return posed({ hop: .1 + breath, blink: within(k, 126, 132) || k >= 140 }, withTickle({ ...stiff, shake, eyes: k < 124 ? 0 : undefined }, much, k));
  }
  // CHOO. Head down, arms anywhere, the point off and away, the rubber round the ankles.
  if (k < ROUND) {
    const t = span(k, SNEEZE, SNEEZE + 14), air = Math.min(1, t), fly: V3 = [mix(0, .95, air), -.25 * air, mix(0, -1.7, air * air) + 1.3 * Math.sin(Math.PI * air)];
    const fling = k < SNEEZE + 7 ? ease(k, SNEEZE - 1, SNEEZE + 3) : 1 - .85 * ease(k, SNEEZE + 7, SNEEZE + 16);
    return posed({ blink: k < ROUND - 5, hop: -.26 * (1 - ease(k, SNEEZE + 9, ROUND)), lean: .11 * ease(k, SNEEZE + 2, SNEEZE + 8) * (1 - ease(k, SNEEZE + 12, ROUND - 1)) }, (s, p, hands) => {
      const { top } = measure(s);
      // Where the point comes down is the ground, whoever's head it left.
      const floor = -(top + .02), z = t >= 1 ? floor : Math.max(floor, fly[2] - (top - 1.8) * air * air);
      const dots = costume({ band: 1 - .65 * ease(k, SNEEZE, SNEEZE + 4), hat: [fly[0], fly[1], z], fling })(s, p, hands) ?? [];
      const age = k - SNEEZE;
      if (age < 10) for (const [dx, dz] of [[-1, 0], [1, 0], [-.7, -.6], [.7, -.6], [0, -.9]]) {
        const far = .55 + age * .08;
        for (const d of [0, .1]) dots.push([dx * (far + d), -.5, (p.eyeline ?? top * .6) - .2 + dz * (far + d) * .8, age < 6 ? PALE : CREAM]);
      }
      return dots;
    });
  }
  const floorHat = (s: Solids): V3 => [.95, -.25, -(measure(s).top + .02)];
  const fallen = (show: Show, at?: (on: V3) => V3): Hold => (s, p, hands) => costume({ ...show, hat: at ? at(floorHat(s)) : floorHat(s) })(s, p, hands);
  // Did anybody see that?
  if (k < AGAIN) return posed({ face: k < 174 ? 0 : k < 183 ? 3 : k < AGAIN - 2 ? 1 : 0, lean: within(k, 176, 182) ? -.04 : within(k, 184, 189) ? .04 : 0 }, fallen({ band: .35, fling: .05 }));
  // As if nothing had happened, ever so slowly: the point, the rubber, the hands.
  if (k < DONE) {
    const back = ease(k, AGAIN + 4, AGAIN + 22), reach = ease(k, AGAIN + 20, DONE - 4);
    return posed({ hop: .1 * ease(k, DONE - 10, DONE - 4), blink: within(k, 214, 216) },
      fallen({ band: .35 + .65 * ease(k, AGAIN, AGAIN + 14), ...(k < AGAIN + 4 ? { fling: .05 } : { reach: k < AGAIN + 20 ? .7 * Math.sin(Math.PI * span(k, AGAIN + 4, AGAIN + 28)) : reach }) },
        ([x, y, z]) => [x * (1 - back), y * (1 - back), z * (1 - back) + .5 * Math.sin(Math.PI * back)]));
  }
  // A pencil once more... and there's that tickle again.
  if (k < OFF) return posed({ hop: .1, blink: k >= OFF - 4 }, withTickle({ ...stiff, shake: k >= OFF - 8 ? (Math.floor(k / 3) % 2 ? .06 : -.06) : 0, eyes: within(k, DONE, DONE + 6) ? 1 : undefined }, k >= DONE + 6 ? 1 : 0, k));
  // Oh, never mind.
  if (k < 256) return { arms: [HANG(-1), HANG(1)], lean: .05 * Math.sin(Math.PI * span(k, OFF, 256)), blink: k < 253 };
  return { blink };
}

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 0 as Face }],
  least: 1,
  pose,
} satisfies Act;
