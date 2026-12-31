/** Ride the sail, on the flower shop along.1's roof windmill: a jump, a grab at the tip of a sail, legs kicking. Nothing
 *  turns. A great blow at it, cheeks huge: still nothing. So they go round by themselves, hand over hand up one side, a
 *  wide-eyed look down from the top with the sail hugged tight, a silent whee down the other side, a soft landing on their
 *  bottom, stars, and a finger up: once more.
 *
 *  The sails in the building's picture stay where they are: behind them is the town's ground, so they can't be drawn
 *  turned without their old selves showing. */
import type { Dot } from "../../../../../src/life/draw";
import type { Act, Arm, Body, Pose } from "../../../../../src/life/figure";
import { span, swing } from "../../../../../src/life/motion";
import { C45 } from "../../../../../src/life/pixels";

const LOOP = 240;
const ease = (k: number, a: number, b: number) => swing(span(k, a, b));
const mix = (a: number, b: number, t: number) => a + (b - a) * t;
const PIXEL = .1414;

// ---- places, as columns and rows of the building's 280 by 136 canvas. Where someone is: the column of their middle and
// the row of the line their feet would stand on.
const SEAT = { col: 113, row: 56 };
/** The row of a hand above that line, when their weight hangs from it: more than the tallest of them needs, since what
 *  hangs below the line is cut off. */
const REACH = 21;
type Spot = [col: number, row: number];
/** Hanging under the tips: lower left, upper left, upper right, lower right. Rows are the hands'. The left side, with only
 *  sky-green behind it, is where the kicking is. */
const LL: Spot = [102, 43], UL: Spot = [102, 30];
/** Down the other side, hands free: where their line passes. */
const SLIDE_FROM: Spot = [124, 39], SLIDE_TO: Spot = [126, 49];
/** Where they jump from, the back left corner of the roof; the top, behind the upper right sail; where they come down. */
const EDGE: Spot = [108, 49], TOP: Spot = [117, 38], LAND: Spot = [119, 47];
/** At the top, the row their eyes come to, whatever their height: just over the sail they hug. */
const EYES = 26;
const under = ([c, r]: Spot): Spot => [c, r + REACH];

/** How high above their feet they grip: over the head of any of them. */
const gripAt = (body: Body) => (body.eyeline ?? 1.1) + 1.15;
/** Them with their line at (col, row). \`grip\` 0 to 1: how much they hang by the hands, the grip then REACH above the line,
 *  and the arms, stretched by their own weight, are drawn up to it. `peep` 0 to 1: how far their eyes are brought to EYES. */
function at([col, row]: Spot, pose: Pose, grip = 0, jump = 0, peep = 0): Pose {
  const p: Pose = { ...pose, dx: (col - SEAT.col) / 10, dy: (SEAT.row - row) / (10 * C45), sunk: PIXEL, hop: PIXEL + jump };
  const hold = pose.hold;
  p.hold = (s, body, hands) => {
    const more = hold?.(s, body, hands) ?? [];
    const top = gripAt(body);
    p.hop = PIXEL + jump + grip * (REACH / (10 * C45) - top) + peep * ((TOP[1] - EYES) / (10 * C45) - eyeline(body));
    if (!grip) return more;
    // Behind their own body, so that only what is over their head is seen.
    hands.forEach(([x, y, z], i) => {
      const q = i ? .08 : -.08, up = mix(z, top, grip);
      for (let n = 0; n <= 16; n++) {
        const t = n / 16;
        for (const side of [-.04, .04]) s.ball("black", mix(x, q, t) + side, mix(y, .2, t), mix(z, up - .2, t), .065);
      }
      s.ball("black", q, .2, up - .2, .13);
    });
    return more;
  };
  return p;
}
const between = (a: Spot, b: Spot, t: number, arc = 0): Spot => [mix(a[0], b[0], t), mix(a[1], b[1], t) - arc * Math.sin(Math.PI * t)];

// ---- arms, faces and legs
const DOWN: Arm[] = [[-1, .06, 0, -.32], [1, .06, 0, -.32]];
const HANG: Arm[] = [[-1, .14, .1, .24], [1, .14, .1, .24]];
const WIDE: Arm[] = [[-1, .34, .05, .4], [1, .34, .05, .4]];
const HUG: Arm[] = [[-1, -.14, .42, .02], [1, .2, .35, .24]];
const INK = "#10142b", WHITE = "#faf3e0", PINK = "#eeada4", MOUTH = "#6f0f32", GOLD = "#ffeea2", DEEPGOLD = "#e3b347";
const eyeline = (body: Body) => body.eyeline ?? 1.1;
/** A pixel so many columns right of their middle and rows above their eyes. */
const dot = (body: Body, c: number, r: number, colour: string): Dot => [(c + .5) / 10, 0, eyeline(body) + r / (10 * C45), colour];

/** Legs hanging long, and kicking: one out and up, then the other. */
const kick = (k: number): Pose["legs"] => {
  const t = Math.sin(2 * Math.PI * k / 12), l = Math.max(0, t), r = Math.max(0, -t);
  return [[.04 + .42 * l, .1 * l, -.22 + .55 * l], [.04 + .42 * r, .1 * r, -.22 + .55 * r]];
};
const DANGLE = kick(0);
/** Cheeks full to bursting, a small round mouth, and after a moment the breath going up toward the hub. */
const blow = (puff: number, breath: number): Pose["hold"] => (s, body) => {
  const z = eyeline(body) + .14;
  for (const q of [-1, 1]) s.ball(PINK, q * (.16 + .22 * puff), -.45, z, .09 + .12 * puff);
  const dots = [dot(body, -1, -3, MOUTH), dot(body, 0, -3, MOUTH), dot(body, -1, -2, MOUTH), dot(body, 0, -2, MOUTH)];
  if (breath >= 0) for (const [lag, c, r] of [[0, -6, 0], [.33, -8, 3], [.66, -6, 4]] as const) {
    const t = (breath + lag) % 1, x = Math.round(mix(-3, c, t)), y = Math.round(mix(-2, r, t));
    dots.push(dot(body, x, y, WHITE), dot(body, x - 1, y, WHITE), ...(t > .4 ? [dot(body, x - 2, y + 1, WHITE)] : []));
  }
  return dots;
};
/** Eyes as wide as they go, looking down. */
const wide: Pose["hold"] = (_s, body) => [-1, 1].flatMap((q) => [0, 1, 2].flatMap((i) => [-1, 0, 1, 2].map((r): Dot => {
  const c = q < 0 ? -4 + i : 1 + i;
  return dot(body, c, r, i === 1 && r < 1 ? INK : WHITE);
})));
/** A happy open mouth, not a sound out of it. */
const whee: Pose["hold"] = (_s, body) => [-1, 0].flatMap((c) => [dot(body, c, -2, MOUTH), dot(body, c, -3, MOUTH), dot(body, c, -4, PINK)]);
/** Three little stars going round above the head. */
const stars = (k: number): Pose["hold"] => (_s, body) => [0, 1, 2].flatMap((n) => {
  const a = 2 * Math.PI * (k / 30 + n / 3), c = Math.round(6 * Math.cos(a)), r = Math.round(7 + 2 * Math.sin(a));
  return [dot(body, c, r, WHITE), ...[[-1, 0], [1, 0], [0, -1], [0, 1]].map(([i, j]) => dot(body, c + i, r + j, n ? GOLD : DEEPGOLD))];
});
/** One finger held up: once more. */
const finger: Pose["hold"] = (_s, _body, hands) => {
  const [x, y, z] = hands[1];
  return [1, 2, 3, 4].flatMap((i): Dot[] => [[x, y, z + i * PIXEL, INK], [x + .1, y, z + i * PIXEL, i > 1 ? INK : PINK]]);
};

function pose(_i: number, k: number): Pose {
  const blink = [8, 9, 62, 63, 186, 187, 228, 229].includes(k);
  const step = Math.floor(k / 4) % 4;
  // A look up at it, and along to the corner of the roof.
  if (k < 4) return at([SEAT.col, SEAT.row], { face: 2, arms: DOWN });
  if (k < 18) return at(between([SEAT.col, SEAT.row], EDGE, ease(k, 4, 18)), { face: 3, arms: DOWN, step });
  // A look up at it. Crouch, jump, catch.
  if (k < 26) return at(EDGE, { face: 0, arms: DOWN, look: [-1, 1], blink });
  if (k < 30) return at(EDGE, { face: 3, arms: DOWN }, 0, -.14 * ease(k, 26, 30));
  if (k < 40) { const t = ease(k, 30, 40); return at(between(EDGE, under(LL), t, 6), { face: 0, arms: HANG, legs: [[.05, .2, .2], [.05, .2, .2]] }, t); }
  // Kick. Nothing turns. Blow at it; nothing turns.
  if (k < 54) return at(under(LL), { face: 0, arms: HANG, legs: kick(k - 40), lean: .05 * Math.sin((k - 40) / 2) }, 1);
  if (k < 78) {
    const puff = ease(k, 54, 60) - ease(k, 74, 78);
    return at(under(LL), { face: 0, arms: HANG, blink: k >= 60 && k < 74, legs: k >= 66 && k < 74 ? kick(k) : DANGLE, hold: blow(puff, k < 60 ? -1 : (k - 60) / 12) }, 1);
  }
  if (k < 84) return at(under(LL), { face: 0, arms: HANG, legs: DANGLE, blink: k >= 81 && k < 83, look: [1, 1] }, 1);
  // Round they go themselves, slowly up, a heave at a time.
  if (k < 108) {
    const n = (k - 84) / 8, t = (Math.floor(n) + swing(n % 1)) / 3;
    return at(between(under(LL), under(UL), t), { face: 0, arms: HANG, lean: (Math.floor(n) % 2 ? .08 : -.08) * Math.sin(Math.PI * (n % 1)), legs: kick(k) }, 1);
  }
  if (k < 116) { const t = ease(k, 108, 116); return at(between(under(UL), TOP, t, 5), { face: 0, arms: HANG, legs: kick(k) }, 1 - t, 0, t); }
  // At the top: hold on tight, and a look down.
  if (k < 142) return at(TOP, { face: 0, arms: HUG, lean: k < 124 ? .04 : .04 + .03 * Math.sin((k - 124) / 2), hold: k >= 120 ? wide : undefined }, 0, 0, 1);
  // Over, and down the other side.
  if (k < 158) {
    const t = span(k, 142, 158), u = t * t * (3 - 2 * t);
    const spot = u < .4 ? between(TOP, SLIDE_FROM, u / .4, 3) : between(SLIDE_FROM, SLIDE_TO, (u - .4) / .6);
    return at(spot, { face: 0, arms: WIDE, blink: true, lean: -.1 * Math.sin(Math.PI * t), legs: [[.18, .1, .2], [.18, .1, .2]], hold: whee });
  }
  if (k < 170) {   // let go
    const t = span(k, 158, 170);
    return at(between(SLIDE_TO, LAND, t, 9), { face: 0, arms: WIDE, sit: t > .75, legs: t > .75 ? undefined : [[.15, .2, .15], [.15, .2, .15]] });
  }
  if (k < 176) return at(LAND, { face: 0, sit: true, arms: [[-1, .3, 0, -.2], [1, .3, 0, -.2]], blink: true }, 0, -.12 * Math.sin(Math.PI * span(k, 170, 176)));
  if (k < 200) return at(LAND, { face: 0, sit: true, arms: DOWN, lean: .1 * Math.sin((k - 176) / 4) * (1 - ease(k, 192, 200)), blink: k >= 196, hold: stars(k) });
  // Up, and a finger: once more.
  if (k < 220) {
    const up = ease(k, 204, 209) - ease(k, 217, 220);
    return at(LAND, { face: 0, blink, arms: [DOWN[0], [1, mix(.06, .3, up), .1 * up, mix(-.32, .46, up)]], hold: up > .9 ? finger : undefined }, 0, k < 204 ? .2 * Math.sin(Math.PI * span(k, 200, 204)) : 0);
  }
  if (k < 226) return at(LAND, { face: 0, arms: DOWN, blink });
  if (k < 238) return at(between(LAND, [SEAT.col, SEAT.row], ease(k, 226, 238)), { face: 0, arms: DOWN, step });
  return at([SEAT.col, SEAT.row], { face: 2, arms: DOWN });
}

// ---- pieces of the building drawn again in front, pixel by pixel. A stand's point is the seat, a little nearer us.
function pixels(colours: string, rows: [col: number, row: number, pixels: string][]): () => Dot[] {
  const paint = colours.split(" ");
  const dots = rows.flatMap(([col, row, q]) => [...q].flatMap((c, i): Dot[] => c === "." ? [] : [[(col + i - SEAT.col + .5) / 10, 0, -(row - SEAT.row + .5) / (10 * C45), "#" + paint[c.charCodeAt(0) - 97]]]));
  return () => dots;
}
/** The great rose of the can and its spout, which are nearer than the back of the roof: building.png, rows 50 to 60. */
const rose = pixels("724f40 d7ae76 8b5846 f9cc69 2d717f 54a89f 368e90 c39d63 2a566a e3b347 a57c5f 233461", [
  [107, 50, "abcdddddeffffgggg"], [108, 51, "cddddddhieeefffg"], [107, 52, "cdddddddhheeeeeef"], [105, 53, "ccddddddjjhhheeeeee"], [105, 54, "cdddddddjjhhhkeeeee"],
  [104, 55, "cddddddddjjjhhhkeeee"], [104, 56, "cddddddddjjjhhhhklll"], [104, 57, "cddddddddjjjjhhh"], [104, 58, "cddddddddjjjjhhh"], [104, 59, "addddddddjjjjjj"], [104, 60, "ahddddddddjjjjj"],
]);
/** The spout's golden trim, over it: gold.png. */
const trim = pixels("a57c5f e3b347 c39d63 8d7165 5e3b32", [
  [107, 50, "........abbbccccc"], [108, 51, "........daabbbbc"], [107, 52, "..........aaaaaab"], [105, 53, ".............aaaaaa"], [105, 54, "..............aaaaa"], [104, 55, "................aaaa"], [104, 56, ".................eee"],
]);
/** The upper right sail, for whoever hugs it from behind: windmill.png, rows 27 to 33; and their two hands round it. */
const sail = pixels("ac98c4 745f99 c8c1c8 8b7cac 6f0f32 4e0632 faf3e0 e16052 9e3443", [
  [116, 27, "...ab..."], [115, 28, "...accbde"], [115, 29, "..bcccccf"], [114, 30, ".abccccbf"], [114, 31, "dcccccf."], [114, 32, "gbccbf"], [114, 33, "hicf"],
]);
const hands = pixels("38343f", [[115, 31, "aa"], [115, 32, "aa"], [120, 30, "aa"], [120, 31, "aa"]]);
const hugging = (k: number) => k >= 115 && k < 142;

export default {
  loop: LOOP,
  when: [],
  seats: [{ x: 0, y: 0, face: 2 }],
  least: 1,
  pose,
  stand: [
    // Behind everyone who is further back than the seat.
    { x: 0, y: -.04, draw: (s) => { s.floor = [99, 99, 99, 99]; return rose(); } },
    { needs: "gold", x: 0, y: -.05, draw: trim },
    { x: 0, y: -.06, draw: (_s, k) => hugging(k) ? [...sail(), ...hands()] : [] },
  ],
} satisfies Act;
