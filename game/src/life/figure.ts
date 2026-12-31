// Residents as drawn: any kind of resident in any pose. A kind (content/<subject>/town/life/kinds/) knows only its own
// body, an activity (.../life/acts/) only the pose it wants, so every activity suits every resident.

import { draw, MATERIALS, rgbOf, Solids, type Dot, type Picture, type V3 } from "./draw";

/** Which way: 0 to us, 1 right, 2 away, 3 left. */
export type Face = 0 | 1 | 2 | 3;
/** A hand, from its shoulder: which side (-1 or 1), how far out sideways, forward and up. */
export type Arm = [side: -1 | 1, out: number, forward: number, up: number];
export type Hold = (s: Solids, p: Body, hands: V3[]) => Dot[] | void;
/** What an activity asks of whoever is in a seat. All of it may be left out. */
export type Pose = {
  /** Sideways sway, -.15 to .15. */ lean?: number;
  /** Sitting, legs out in front. */ sit?: boolean;
  /** Off the ground, in units. */ hop?: number;
  /** How much of it, from its feet up, in units, is out of sight below the line it stands on: behind a wall, in water, at a window. */ sunk?: number;
  /** The walking step, 0 to 3. */ step?: number;
  blink?: boolean;
  /** Shuts only the eye on that side. */ wink?: -1 | 1;
  /** The eyes looking that many pixels to the right and up, 1 or so. */ look?: [number, number];
  /** Where the legs are instead, for one who isn't walking: none to be seen, or how far each is put out to its own side, forward and up, left first. */
  legs?: "none" | [out: number, forward: number, up: number][];
  /** Only what of it shows here is seen, through a door or a window: left, right, bottom and top, in units from where its feet stand. */
  within?: [number, number, number, number];
  /** Turned from, and moved from, the seat's own. */ face?: Face; dx?: number; dy?: number;
  arms?: Arm[];
  /** Draws what is in the hands. Knowing how tall this one is (`p.eyeline`), it may still change `p.pose.hop`. */ hold?: Hold;
};
/** How a resident looks: its kind, its own colour if it has one, and what it wears. */
export type Look = { kind: string; colour?: string; wears?: string };
export type Kind = {
  /** Half its width and half its depth, and the height of its shoulders, standing. */
  half: number; deep: number; shoulder: number;
  /** The height of its head's top and half its width there, for what it wears. */
  top: number; brow: number;
  build: (s: Solids, p: Body, colour?: string) => Dot[];
};
/** Something worn, about (x, y) at the top z of a head `brow` half wide. */
export type Worn = (s: Solids, p: Body, at: V3, brow: number) => Dot[] | void;

/** A material or colour so far toward white. */
export const lighter = (mat: string, by: number) => "#" + rgbOf(MATERIALS[mat] ?? mat).map((c) => Math.round(c + (255 - c) * by).toString(16).padStart(2, "0")).join("");

/** Pixels to a unit of height. */
const PER_UP = 10 * Math.SQRT1_2;
const INK = "#2b2140", SHUT = "#a5626a", LIMB = "black";
/** The figure's own frame: f its forward, r its own side; and the parts all kinds share. */
export class Body {
  fx: number; fy: number; rx: number; ry: number;
  /** How far its body is raised by its step, or lowered by sitting. */
  up: number;
  lean: number;
  /** The height of its eyes once they are drawn, for what is held up to them; a kind that draws its own has none. */
  eyeline?: number;
  private stride: number;
  constructor(readonly face: Face, readonly pose: Pose) {
    [this.fx, this.fy] = ([[0, -1], [1, 0], [0, 1], [-1, 0]] as const)[face];
    this.rx = -this.fy; this.ry = this.fx;
    const f = pose.step;
    this.stride = f === undefined ? 0 : [1, 0, -1, 0][f];
    this.up = (f === 1 || f === 3 ? .1 : 0) - (pose.sit ? .36 : 0);
    this.lean = f === undefined ? pose.lean ?? 0 : [.05, 0, -.05, 0][f];
  }
  /** Where the body's middle is at a height, leaning as it does. */
  at(h: number): [number, number] { return [this.rx * this.lean * h, this.ry * this.lean * h]; }
  /** How far forward the leg on side q is, and how far it is lifted. */
  leg(q: -1 | 1): [number, number] { const f = this.pose.step; return [q * this.stride, (f === 1 && q === 1) || (f === 3 && q === -1) ? .12 : 0]; }
  legs(s: Solids, gap = .17, h = .66, stride = .24, r = .07) {
    const put = this.pose.legs;
    if (put === "none") return;
    if (put) {
      for (const q of [-1, 1] as const) {
        const [out, forward, up] = put[q < 0 ? 0 : 1];
        for (let i = 0; i < 8; i++) s.ball(LIMB, this.rx * q * (gap + out * i / 7) + this.fx * forward * i / 7, this.ry * q * (gap + out * i / 7) + this.fy * forward * i / 7, h * (1 - i / 7) + (.08 + up) * i / 7, r);
        s.ball(LIMB, this.rx * q * (gap + out) + this.fx * (forward + .06), this.ry * q * (gap + out) + this.fy * (forward + .06), .08 + up, .13, .7);
      }
      return;
    }
    for (const q of [-1, 1] as const) {
      const at = (f: number): [number, number] => [this.rx * q * gap + this.fx * f, this.ry * q * gap + this.fy * f];
      if (this.pose.sit) {
        for (let i = 0; i < 4; i++) s.ball(LIMB, ...at(.2 + .14 * i), .12, .09);
        s.ball(LIMB, ...at(.68), .17, .13);
        continue;
      }
      const [a, lift] = this.leg(q);
      s.cyl(LIMB, ...at(a * stride), .08 + lift, r, h);
      s.ball(LIMB, ...at(a * stride + .06), .08 + lift, .13, .7);
    }
  }
  /** Whether the eye on that side is shut, and how far the eyes look aside, in units: for a kind that draws its own. */
  shut(q: -1 | 1): boolean { return !!this.pose.blink || this.pose.wink === q; }
  gaze(): [number, number] { const [x, y] = this.pose.look ?? [0, 0]; return [x * .1, y / PER_UP]; }
  /** Two eyes, each two pixels high and shut one, on a front `front` nearer us than the middle x. In a side view they are
   *  at the two distances `side` toward the way it faces. */
  eyes(x: number, front: number, z: number, half = .17, side: [number, number] = [.02, .24]): Dot[] {
    this.eyeline = z;
    if (this.face === 2) return [];
    const at = this.face === 0 ? [-half, half] : side.map((e) => e * this.fx), [right, up] = this.gaze();
    return at.flatMap((e, i): Dot[] => {
      const shut = this.shut(i ? 1 : -1), c = shut ? SHUT : INK, X = x + e + (shut ? 0 : right), Z = z + (shut ? 0 : up);
      return [[X, -front, Z, c], ...(shut ? [] : [[X, -front, Z + .142, c] as Dot])];
    });
  }
  /** A box w across and d deep as the figure sees itself, its foot at z. */
  block(s: Solids, mat: string, w: number, d: number, z: number, h: number) {
    const [X, Y] = this.face % 2 ? [d, w] : [w, d], [x, y] = this.at(z);
    s.box(mat, x, y - Y / 2, z, X, Y, h);
  }
}

/** The size of a resident's picture. */
export const SIZE = { w: 44, h: 48, foot: 38 };

export function figure(kind: Kind, colour: string | undefined, worn: Worn | undefined, face: Face, pose: Pose): Picture {
  const down = Math.round((pose.sunk ?? 0) * PER_UP), whole = draw((s) => {
    const p = new Body(face, pose), dots = [...kind.build(s, p, colour)], hands: V3[] = [];
    if (worn) dots.push(...(worn(s, p, [...p.at(kind.top), kind.top + p.up], kind.brow) ?? []));
    const [x, y] = p.at(kind.shoulder);
    for (const [side, out, forward, up] of pose.arms ?? []) {
      const f = forward + (forward > 0 ? kind.deep : 0), x0 = x + p.rx * side * (kind.half - .02), y0 = y + p.ry * side * (kind.half - .02);
      const dx = p.rx * side * out + p.fx * f, dy = p.ry * side * out + p.fy * f, z = kind.shoulder + p.up;
      for (let i = 0; i < 7; i++) s.ball(LIMB, x0 + dx * i / 6, y0 + dy * i / 6, z + up * i / 6, .075);
      hands.push([x0 + dx, y0 + dy, z + up]);
    }
    if (pose.hold) dots.push(...(pose.hold(s, p, hands) ?? []));
    // A hop lifts all of it off its shadow.
    const hop = pose.hop ?? 0;
    s.lift(hop);
    return dots.map(([a, b, c, d]): Dot => [a, b, c + hop, d]);
  }, SIZE.w, SIZE.h + down, SIZE.foot);
  if (pose.within) {
    const [l, t, b, u] = pose.within, x = [SIZE.w / 2 + l * 10, SIZE.w / 2 + t * 10].map(Math.round), y = [SIZE.foot + down - u * PER_UP, SIZE.foot + down - b * PER_UP].map(Math.round);
    for (let i = 0; i < whole.data.length; i += 4) { const X = i / 4 % whole.w, Y = Math.floor(i / 4 / whole.w); if (X < x[0] || X >= x[1] || Y < y[0] || Y >= y[1]) whole.data[i + 3] = 0; }
  }
  if (!down) return whole;
  // Lowered, and cut off at the line; its shadow, which falls on the ground, is out of sight with its feet.
  const { w, foot } = SIZE, data = new Uint8ClampedArray(w * SIZE.h * 4);
  for (let y = down; y < foot; y++) data.set(whole.data.subarray((y - down) * w * 4, (y - down + 1) * w * 4), y * w * 4);
  for (let i = 3; i < data.length; i += 4) if (data[i] < 255) data[i] = 0;
  return { ...whole, h: SIZE.h, data };
}

/** An activity as a file of .../life/acts/ gives it (src/life/life.ts Activity says who does it and when). A creature that
 *  lives at a building is one with no seats: it is there all day. */
export type Act = {
  /** Frames in its loop, 12 a second. */
  loop: number;
  /** The parts of the day it belongs to; none for a creature or a small life, which are not planned by the day. */
  when: string[];
  /** The creature it draws itself (another act, one with no seats), which is not shown meanwhile. It begins as the
   *  creature's loop does. A small life that meets a creature has a loop as long as the creature's, or some times as long. */
  instead?: string;
  /** Where each is, from the activity's middle, and which way they face. The first `least` must come for it to happen. */
  seats: { x: number; y: number; face: Face }[];
  least: number;
  pose: (seat: number, k: number, thing?: Thing) => Pose;
  /** What lies on the ground, drawn under everyone. */
  flat?: ((s: Solids, k: number, thing?: Thing) => Dot[] | void)[];
  /** What stands or moves, each drawn about its own x and y and sorted with the residents. `needs`: only there when that
   *  upgrade of the building is bought, such as a roof's posts, drawn again to stand in front of someone. */
  stand?: { needs?: string; x: number | ((k: number) => number); y: number | ((k: number) => number); draw: (s: Solids, k: number, thing?: Thing) => Dot[] | void }[];
};
/** An upgrade's own thing, for an activity done with one: drawn about (x, y, z), its middle on the ground or in a hand. */
export type Thing = (s: Solids, x: number, y: number, z: number, k: number) => Dot[] | void;
/** The size of a thing's picture. */
export const THING = { w: 100, h: 90, foot: 60 };
