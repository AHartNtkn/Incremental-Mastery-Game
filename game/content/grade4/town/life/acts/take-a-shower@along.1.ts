// Take a shower: a small moment on the Times-Three Nursery (along.1), under the great can's yellow rose. In cap and towel, a
// duck under one arm, they try the water with a toe, shiver, step in, and soap and sing and scrub their back while the foam
// grows into a tall hairdo. The water stops. One eye open, they look up into the rose, tap it, look at us: one drop, on the
// nose. Then all of it at once, and there they stand with flat hair and the duck on top.
import { MATERIALS, type Dot, type Solids, type V3 } from "../../../../../src/life/draw";
import type { Act, Body, Pose } from "../../../../../src/life/figure";

// The two streams over the roof stop, so what is behind them is drawn over them: every pixel where building.png differs
// from building.py drawn without those two streams (BARE), and the same with tiles.py on it (TILED). Each run is
// [column, row, colours] from the pixel (110, 68) of the building's images. The third stream pours past the roof, where
// the town's ground is behind it, and keeps running.
type Run = [number, number, string];
const PAL = ["#4c3d48", "#745f99", "#724f40", "#5e3b32", "#c39d63", "#8d7165", "#a48976", "#b09078", "#a57c5f", "#d7ae76", "#7c2938", "#8b5846", "#c34a48", "#d57c47", "#e16052", "#9e3443"];
const BARE: Run[] = [[9,-7,"0"], [7,-6,"0011"], [0,-5,"22333"], [7,-5,"1111"], [0,-4,"44555"], [7,-4,"55665"], [0,-3,"77722"], [8,-3,"22225"], [0,-2,"44445"], [9,-2,"85558"], [0,-1,"94999"], [9,-1,"54444"], [0,0,"99999"], [10,0,"4444"], [0,1,"99999"], [10,1,"44444"], [0,2,"99994"], [11,2,"4449"], [0,3,"44474"], [11,3,"99999"], [0,4,"99999"], [12,4,"9999"], [0,5,"44444"], [12,5,"4444"], [1,6,"555"], [13,6,"88"]];
const TILED: Run[] = [[9,-7,"0"], [7,-6,"0011"], [0,-5,"22333"], [7,-5,"aabb"], [0,-4,"caaaa"], [7,-4,"aaaaa"], [0,-3,"ccaaa"], [8,-3,"aaaaa"], [0,-2,"cccaa"], [9,-2,"aaaac"], [0,-1,"ccccc"], [9,-1,"ccccc"], [0,0,"dddcc"], [10,0,"cccc"], [0,1,"ddccc"], [10,1,"ccdcc"], [0,2,"eeccc"], [11,2,"deee"], [0,3,"eeeee"], [11,3,"deeee"], [0,4,"eeeee"], [12,4,"eeee"], [0,5,"fffff"], [12,5,"ffff"], [1,6,"bbb"], [13,6,"bb"]];

const LOOP = 300;
/** Where they shower, from their seat, and where they stand to try the water. */
const IN: [number, number] = [1.5, -.55], TRY: [number, number] = [1.82, -.55];
/** The right side of the rose's rim as their own picture has it, from where they stand under it. */
const ROSE: [number, number] = [-.55, 1.85];
const UP = Math.SQRT1_2, WATER = "#b0d3db", BRIGHT = "#faf3e0", DEEP = "#5596c4", HAIR = "#5e3b32", SHINE = "#a57c5f", INK = "#2b2140";

const ease = (t: number) => { const c = Math.max(0, Math.min(1, t)); return c * c * (3 - 2 * c); };
const from = (k: number, a: number, b: number) => ease((k - a) / (b - a));
const during = (k: number, a: number, b: number) => k >= a && k < b;

/** How much the streams run: all, thinning to drops and none, and back at once. */
const flow = (k: number) => (k < 150 ? 1 : k < 250 ? 1 - from(k, 150, 170) : from(k, 249, 254));
/** The background over the streams, but for the drops still falling through. */
const patch = (runs: Run[]) => (_: Solids, k: number): Dot[] => {
  const left = flow(k);
  if (left >= 1) return [];
  const kept = Math.ceil(left * 6);
  return runs.flatMap(([c, r, colours]) => [...colours].flatMap((ch, i): Dot[] => {
    const col = c + i, fall = k < 200 ? Math.floor(k * .7) : k * 2;
    if ((((r - fall + (col > 7 ? 3 : 0)) % 7) + 7) % 7 < kept) return [];
    return [[(col + .5) / 10, 0, -(r + .5) / (10 * UP), PAL[parseInt(ch, 36)]]];
  }));
};

/** One pixel, or a block of them, at a place in the picture: x across and z up, in units. */
const px = (x: number, z: number, c: string, w = 1, h = 1): Dot[] =>
  Array.from({ length: w * h }, (_, i): Dot => [x + (i % w) / 10, 0, z - Math.floor(i / w) / (10 * UP), c]);

/** How high and wide this one is, from the body already built: the top of its head, and half its width there and at a height. */
function shape(s: Solids) {
  const body = s.list.filter((q) => q.colour !== MATERIALS.black);
  const top = Math.max(...body.map((q) => q.hi[2]));
  const half = (z: number) => Math.min(.62, Math.max(.22, ...body.filter((q) => q.lo[2] <= z && q.hi[2] >= z).map((q) => Math.max(q.hi[0], -q.lo[0]))));
  const deep = (z: number) => Math.max(.2, ...body.filter((q) => q.lo[2] <= z && q.hi[2] >= z).map((q) => -q.lo[1]));
  return { top, half, deep };
}

/** A yellow duck facing left, its belly at z, with an edge of its own so that it shows on a yellow one too. */
function duck(s: Solids, x: number, y: number, z: number): Dot[] {
  s.ball("yellow", x + .05, y, z + .17, .24, .8);
  s.ball("yellow", x + .28, y, z + .27, .1);
  s.ball("yellow", x - .1, y - .03, z + .46, .18);
  s.box("orange", x - .34, y - .14, z + .35, .2, .1, .11);
  const at = (i: number, j: number, c: string): Dot => [x + i / 10, y - .3, z + j / (10 * UP) + .3, c];
  return [at(-1, 4, INK), ...[-1, 0, 1, 2].map((i) => at(i, -1, "#8b5846"))];
}

/** The foam's heaps, in the order they grow: across, above the head's top, and size. */
const FOAM: V3[] = [[-.22, 0, .17], [.22, .02, .17], [0, .1, .24], [-.3, .24, .16], [.27, .27, .17], [-.04, .38, .26],
  [.16, .6, .19], [-.17, .65, .2], [.02, .84, .2], [-.05, 1.04, .14], [.07, 1.16, .1]];

type Show = { cap?: boolean; towel?: boolean; duck?: "arm" | "head"; foam?: number; hair?: boolean; slide?: number };
function dress(s: Solids, p: Body, show: Show): Dot[] {
  const { top, half, deep } = shape(s), dots: Dot[] = [], eye = p.eyeline ?? top - .5, brow = half(top - .25);
  // where things on the head sit: its top, but never so low that they come over the eyes
  const crown = Math.max(top, eye + .64);
  if (show.towel) {
    // from under the eyes down, however low this one has them
    const high = Math.max(.72, Math.min(1.05, eye - .1)), low = Math.max(.12, high - .66), w = half((high + low) / 2) + .06, d = deep((high + low) / 2) + .06;
    s.box("white", 0, -d, low, w * 2, d * 2, high - low);
    s.box("blue", 0, -d - .03, low + (high - low) * .32, w * 2 + .06, d * 2 + .06, (high - low) * .36);
    // the end tucked in
    s.box("white", w * .45, -d - .08, high - .1, .16, .06, .18);
  }
  if (show.hair) {
    const low = Math.max(top - .2, eye + .46), r = Math.min(.52, brow + .04);
    s.ball("darkwood", 0, -.02, low + .08, r, .3);
    for (const [dx, long] of [[-1.05, 4], [-.78, 2], [.8, 2], [1.05, 3]]) for (let i = 0; i < long; i++) dots.push([dx * r, -deep(low) - .06, low + .02 - i * .13, HAIR]);
    dots.push([-.14, -r - .1, low + r + .16, SHINE], [-.04, -r - .1, low + r + .2, SHINE]);
  }
  if (show.cap) {
    const r = Math.min(.52, brow + .1), low = crown - .24;
    s.ball("purple", 0, 0, low + r * .42, r, .55);
    s.box("white", 0, -r - .02, low, r * 2 + .1, r * 2, .11);
    // its spots, nearer us than the cap and as much higher
    for (const [x, z] of [[-.5, .5], [.1, .72], [.55, .42]]) dots.push([x * r, -r - .1, low + z * r + r + .1, BRIGHT]);
  }
  const foam = (show.foam ?? 0) * FOAM.length, slide = show.slide ?? 0;
  FOAM.forEach(([x, z, r], i) => {
    const big = Math.min(1, foam - i) * (1 - slide * slide);
    if (big <= .15) return;
    // washed off, it slides down and apart
    s.ball(i % 3 === 1 ? "chalk" : "white", x * (1 + slide * 1.6) * Math.max(1, brow / .34), -.04, Math.max(.2, crown + .06 + z - slide * (z + 1.1)), r * big);
    if (i % 3 === 2 && !slide) dots.push([x - r * .4, -r - .1, crown + .08 + z + r * .3, WATER]);
  });
  if (show.duck === "arm") dots.push(...duck(s, half(eye - .4) + .24, -deep(eye - .4) - .02, Math.max(.3, eye - .72)));
  if (show.duck === "head") dots.push(...duck(s, 0, -.05, Math.max(top, eye + .62) + .03));
  return dots;
}

/** Water out of the rose, over in an arc and down onto the head: `much` of it. */
function spray(k: number, top: number, much: number): Dot[] {
  const [x0, z0] = ROSE, high = Math.max(top, z0) + .75;
  return Array.from({ length: 24 }, (_, i): Dot[] => {
    if ((i * 7) % 24 >= much * 24) return [];
    const t = (k / 16 + i / 24) % 1, u = 1 - t, spread = ((i % 4) - 1.5) * .18;
    const x = u * u * x0 + 2 * u * t * (x0 * .45) + t * t * (.05 + spread), z = u * u * z0 + 2 * u * t * high + t * t * (top - .05);
    return px(x, z, i % 3 === 0 ? BRIGHT : i % 3 === 1 ? WATER : DEEP, i % 5 ? 1 : 2, 2);
  }).flat();
}

/** Small drops leaping off where the water lands. */
const splash = (k: number, top: number, wide: number): Dot[] => [-1, 1].flatMap((q) => [0, 1].flatMap((i): Dot[] => {
  const t = (k / 9 + i / 2 + q / 4 + 1) % 1;
  return px(q * (wide + .05 + t * .35), top + .1 + .5 * t - .9 * t * t, i ? WATER : BRIGHT);
}));

/** Notes of the song, rising to the right. */
const notes = (k: number, top: number): Dot[] => [0, 1].flatMap((i): Dot[] => {
  const t = ((k - 92 + i * 15) % 30) / 30, x = -.95 - t * .45 + Math.sin(t * 7 + i) * .08, z = top + .15 + t * .9;
  if (k - 92 < i * 15) return [];
  // two joined notes, and one with its flag
  return i ? [...px(x - .25, z, INK, 2, 2), ...px(x + .25, z, INK, 2, 2), ...px(x - .15, z + .42, INK, 1, 3), ...px(x + .35, z + .42, INK, 1, 3), ...px(x - .15, z + .56, INK, 6, 1)]
    : [...px(x, z, INK, 2, 2), ...px(x + .1, z + .56, INK, 1, 4), ...px(x + .2, z + .49, INK), ...px(x + .3, z + .35, INK, 1, 2)];
});

/** Round bubbles drifting off. */
const bubbles = (k: number, top: number): Dot[] => [0, 1, 2].flatMap((i): Dot[] => {
  const t = ((k + i * 16) % 48) / 48, x = (i === 1 ? -.8 : .7 + i * .05) + Math.sin(t * 6 + i * 2) * .14, z = .7 + i * .25 + t * (top - .4);
  return [...px(x, z + .14, BRIGHT), ...px(x - .1, z, WATER), ...px(x + .1, z, DEEP), ...px(x, z - .14, DEEP)];
});

const eye = (p: Body, top: number) => p.eyeline ?? top - .5;

function pose(_: number, k: number): Pose {
  const out = from(k, 16, 36), inside = from(k, 62, 74), back = from(k, 274, 292);
  let dx = TRY[0] * out + (IN[0] - TRY[0]) * inside, dy = TRY[1] * out;
  if (k >= 274) { dx = IN[0] * (1 - back); dy = IN[1] * (1 - back); }
  const walking = during(k, 16, 36) || during(k, 274, 292), dressed = during(k, 7, 296), washed = k >= 256;
  const me: Pose = { dx, dy, face: during(k, 16, 36) ? 1 : during(k, 274, 292) ? 3 : 0 };
  if (walking) me.step = Math.floor(k / 3) % 4;
  // a little hop as the things are put on, one into the water, and one as they are put away
  for (const [a, b, h] of [[3, 11, .25], [62, 74, .3], [292, 300, .25]]) if (during(k, a, b)) me.hop = h * Math.sin(Math.PI * (k - a) / (b - a));
  me.blink = during(k, 26, 28) || during(k, 172, 175) || during(k, 236, 241) || during(k, 244, 256) || during(k, 266, 269);
  me.arms = [[-1, .12, .05, -.32], [1, .12, .05, -.32]];
  if (during(k, 38, 62)) {
    // a toe into the stream, snatched back
    const toe = from(k, 39, 47) * (1 - from(k, 50, 54));
    if (toe > .05) me.legs = [[.55 * toe, .1 * toe, .42 * toe * (1 - .6 * from(k, 45, 49))], [0, 0, 0]];
    me.look = [-1, 0];
    me.arms = [[-1, .3, 0, -.1 + .1 * toe], [1, .12, .05, -.32]];
  }
  if (during(k, 52, 62)) { me.lean = (Math.floor(k / 2) % 2 ? .05 : -.05); me.blink = k >= 54; me.arms = [[-1, 0, .3, -.1], [1, 0, .3, -.1]]; }
  const scrub = during(k, 76, 112), brush = during(k, 112, 148);
  if (scrub) {
    const t = Math.sin((k - 76) / 12 * Math.PI * 2);
    me.arms = [[-1, -.05 + .1 * t, .3, .05 + .14 * Math.cos((k - 76) / 6 * Math.PI)], [1, .12, .05, -.3]];
    me.lean = .03 * t;
  }
  if (brush) {
    const t = Math.sin((k - 112) / 14 * Math.PI * 2);
    me.arms = [[-1, .35, 0, .12 + .14 * t], [1, .35, 0, -.22 + .14 * t]];
    me.lean = -.06 * t;
  }
  // eyes shut for the high notes
  if (during(k, 100, 112) || during(k, 128, 144)) me.blink = true;
  if (during(k, 74, 148)) me.hop = .06 * Math.abs(Math.sin((k - 74) / 12 * Math.PI));
  if (during(k, 176, 244)) me.wink = -1;
  if (during(k, 188, 214)) me.look = [-1, 1];
  if (during(k, 196, 214)) {
    // two taps on the rose
    const tap = Math.abs(Math.sin((k - 196) / 9 * Math.PI));
    me.arms = [[-1, .34 + .18 * tap, 0, .34], [1, .12, .05, -.32]];
  }
  if (during(k, 234, 244)) me.look = [0, -1];
  if (during(k, 244, 256)) me.lean = k % 4 < 2 ? .03 : -.03;

  me.hold = (s, p, hands) => {
    const { top, half } = shape(s), dots: Dot[] = [];
    const slide = from(k, 248, 258);
    dots.push(...dress(s, p, {
      cap: dressed && k < 252, towel: dressed, hair: k >= 252 && k < 296,
      duck: !dressed ? undefined : washed ? "head" : "arm",
      foam: during(k, 78, 258) ? .1 + .9 * from(k, 78, 146) : 0, slide,
    }));
    const [left, right] = hands;
    if (scrub && left) s.box("pink", left[0], left[1] - .12, left[2] - .1, .34, .16, .22);
    if (brush) {
      // the long brush, slanting behind their back: the bristles high on the clear side, the handle's end low on the other
      const t = .16 * Math.sin((k - 112) / 14 * Math.PI * 2), w = half(.8), eye = p.eyeline ?? top - .5;
      const a: V3 = [-w - .5, .1, Math.max(.3, eye - .75) - t], b: V3 = [w + .72, .1, eye + .45 + t];
      for (let i = 0; i <= 18; i++) s.ball("red", a[0] + (b[0] - a[0]) * i / 18, a[1], a[2] + (b[2] - a[2]) * i / 18, .09);
      // its wooden back, and the tufts of bristles under it
      s.box("darkwood", b[0], -.05, b[2] + .04, .6, .2, .16);
      for (let i = 0; i < 4; i++) dots.push(...px(b[0] - .28 + i * .17, b[2] + .02, BRIGHT, 1, 3).map(([x, , z, c]): Dot => [x, -.3, z + .3, c]));
    }
    if (during(k, 74, 172)) {
      const much = from(k, 73, 77) * flow(k), crown = top + (k > 100 ? .25 * from(k, 100, 146) : 0);
      dots.push(...spray(k, crown, much));
      if (much > .5) dots.push(...splash(k, top, half(top - .25)));
    }
    // the toe in the stream: cold drops fly off it
    if (during(k, 45, 52)) for (const [x, z] of [[-1, .55], [-.78, .75], [-1.08, .25], [-.62, .6]]) dots.push(...px(x - (k - 45) * .02, z + (k - 45) * .03, BRIGHT), ...px(x - (k - 45) * .02, z + (k - 45) * .03 - .14, DEEP));
    // a tink on the rose at each tap
    if (during(k, 199, 202) || during(k, 208, 211)) for (const [x, z] of [[0, .22], [-.24, 0], [0, -.22], [-.18, .16], [-.18, -.16]]) dots.push([-half(eye(p, top) - .3) - .55 + x, -.9, eye(p, top) + .9 + z, BRIGHT]);
    if (during(k, 92, 148)) dots.push(...notes(k, top));
    if (during(k, 96, 250)) dots.push(...bubbles(k, top));
    if (during(k, 220, 244)) {
      // one drop, out of the rose, over, and down on the nose, where it sits
      const t = Math.min(1, (k - 220) / 14), [x0, z0] = ROSE, nose = (p.eyeline ?? top - .5) - .42, high = Math.max(top, z0) + .8, u = 1 - t;
      const x = u * u * x0 + 2 * u * t * (x0 * .4), z = u * u * z0 + 2 * u * t * high + t * t * nose;
      const shape = t < 1 ? ["..#..", ".#o#.", "#*oo#", "#ooo#", ".###."] : [".###.", "#*oo#"], colours: Record<string, string> = { "#": "#1e3986", o: "#5596c4", "*": BRIGHT };
      // before the face: nearer us, and as much higher, so that it lands on the same pixels
      shape.forEach((row, j) => [...row].forEach((c, i) => { if (c !== ".") dots.push([x + (i - 2) / 10, -.9, z + .9 - (j - (t < 1 ? 2 : 0)) / (10 * UP), colours[c]]); }));
      if (during(k, 234, 238)) for (const q of [-1, 1]) dots.push(...px(q * .28, nose + .12 + (k - 234) * .05, BRIGHT, 1, 2));
    }
    if (during(k, 244, 262)) {
      // all of it at once
      const down = from(k, 244, 247), gone = from(k, 254, 262), high = top + 1.3;
      for (let i = 0; i < 56; i++) {
        const x = ((i * 23) % 56) / 56 * 1.3 - .65, t = ((i * 37) % 56) / 56, fall = (t + (k - 244) / 6) % 1;
        const z = high - fall * (high - .1);
        if (t < gone || z < high - down * high) continue;
        dots.push(...px(x * (.6 + .6 * fall), z, i % 5 === 0 ? DEEP : i % 3 ? WATER : BRIGHT, i % 4 ? 1 : 2, 3));
      }
      for (let i = -8; i <= 8; i++) if (Math.abs(i) / 8 > gone) dots.push(...px(i / 10, .1 + (i % 2 ? .14 : 0), i % 3 ? WATER : BRIGHT));
    }
    // wet through: a drip from the duck or the hair now and then
    if (during(k, 260, 290)) {
      const t = (k % 12) / 12;
      dots.push(...px(-half(top - .25) - .1, top - .1 - t * 1.1, WATER, 1, 2));
    }
    return dots;
  };
  return me;
}

const act: Act = {
  loop: LOOP,
  when: [],
  least: 1,
  seats: [{ x: 0, y: 0, face: 0 }],
  pose,
  stand: [
    { x: 0, y: .1, draw: patch(BARE) },
    { needs: "tiles", x: 0, y: .08, draw: patch(TILED) },
  ],
};
export default act;
