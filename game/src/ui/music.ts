// Plays the town's music (score.ts) on instruments made here from plain tones, noise and plucked strings. It is quiet,
// it rests between playings, and it fades away while a problem is open or the page is out of sight.

import { BARS, FORM, PARTS, PIANO, STEPS, TEMPO, notesOf, pitch, players, type Phrase } from "./score";

const STEP = 60 / TEMPO / 2;
const PHRASE = BARS * STEPS * STEP;
/** Seconds of silence between one playing and the next. */
const REST = 75;

type Bus = { ctx: BaseAudioContext; dry: AudioNode; wet: AudioNode };
type Play = (b: Bus, at: number, hz: number, lasts: number, loud: number) => void;

/** A room for it to sound in: a soft tail of noise that dies over two and a half seconds. */
function room(ctx: BaseAudioContext): ConvolverNode {
  const n = Math.ceil(ctx.sampleRate * 2.5), buf = ctx.createBuffer(2, n, ctx.sampleRate), c = ctx.createConvolver();
  for (const ch of [0, 1]) {
    const d = buf.getChannelData(ch);
    let low = 0;
    for (let i = 0; i < n; i++) { low += 0.25 * (Math.random() * 2 - 1 - low); d[i] = low * Math.exp((-5.5 * i) / n) * Math.min(1, i / 400); }
  }
  c.buffer = buf;
  return c;
}

function send(b: Bus, node: AudioNode, wet: number) {
  const g = b.ctx.createGain();
  g.gain.value = wet;
  node.connect(b.dry);
  node.connect(g).connect(b.wet);
}
/** A loudness that swells over `rise`, holds till `until`, and lets go over `fall`. */
function swell(b: Bus, at: number, loud: number, rise: number, until: number, fall: number): GainNode {
  const g = b.ctx.createGain();
  g.gain.setValueAtTime(0, at);
  g.gain.linearRampToValueAtTime(loud, at + rise);
  g.gain.setTargetAtTime(0, Math.max(at + rise, at + until), fall / 4);
  return g;
}
function osc(b: Bus, into: AudioNode, at: number, hz: number, end: number, type: OscillatorType = "sine", wobble = 0) {
  const o = b.ctx.createOscillator();
  o.type = type;
  o.frequency.value = hz;
  if (wobble) {
    const l = b.ctx.createOscillator(), d = b.ctx.createGain();
    l.frequency.value = 4.6;
    d.gain.setValueAtTime(0, at);
    d.gain.linearRampToValueAtTime(hz * wobble, at + 1.2);
    l.connect(d).connect(o.frequency);
    l.start(at); l.stop(end);
  }
  o.connect(into);
  o.start(at); o.stop(end);
}
/** Tones struck together that die away: each [times the note, share of the loudness, seconds]. */
const struck = (over: [number, number, number][], rise: number, wet: number): Play => (b, at, hz, _lasts, loud) => {
  for (const [k, share, fall] of over) {
    const g = swell(b, at, loud * share, rise, 0, fall);
    osc(b, g, at, hz * k, at + fall * 2);
    send(b, g, wet);
  }
};
let hiss: AudioBuffer | undefined;
/** Noise around one pitch, swelling and going. */
function breath(b: Bus, at: number, hz: number, q: number, loud: number, rise: number, until: number, fall: number, wet: number) {
  if (!hiss || hiss.sampleRate !== b.ctx.sampleRate) {
    hiss = b.ctx.createBuffer(1, b.ctx.sampleRate * 2, b.ctx.sampleRate);
    const d = hiss.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
  }
  const s = b.ctx.createBufferSource(), f = b.ctx.createBiquadFilter(), g = swell(b, at, loud, rise, until, fall);
  s.buffer = hiss;
  s.loop = true;
  f.type = "bandpass";
  f.frequency.value = hz;
  f.Q.value = q;
  s.connect(f).connect(g);
  s.start(at, Math.random()); s.stop(at + until + rise + fall * 2);
  send(b, g, wet);
}
/** A plucked string, worked out sample by sample (Karplus and Strong): `dull` rounds the pluck, `hold` is how long it rings. */
const plucked = (dull: number, hold: number, wet: number): Play => (b, at, hz, _lasts, loud) => {
  const sr = b.ctx.sampleRate, len = sr / hz - 0.5, period = Math.floor(len), frac = len - period, n = Math.ceil(sr * hold * 1.5);
  const buf = b.ctx.createBuffer(1, n, sr), d = buf.getChannelData(0), line = new Float32Array(period + 1);
  let low = 0, most = 0;
  for (let i = 0; i <= period; i++) { low += dull * (Math.random() * 2 - 1 - low); line[i] = low; }
  const mean = line.reduce((a, x) => a + x, 0) / line.length;
  for (let i = 0; i < line.length; i++) { line[i] -= mean; most = Math.max(most, Math.abs(line[i])); }
  const keep = 0.001 ** (1 / (hold * hz));
  const get = (i: number) => (i < 0 ? 0 : i <= period ? line[i] / most : d[i]);
  for (let i = 0; i < n; i++) {
    if (i <= period) d[i] = line[i] / most;
    else { const x = (k: number) => (1 - frac) * get(k - period) + frac * get(k - period - 1); d[i] = keep * 0.5 * (x(i) + x(i - 1)); }
  }
  for (let i = 0; i < 200; i++) d[i] *= i / 200;
  for (let i = 0; i < 2000; i++) d[n - 1 - i] *= i / 2000;
  const s = b.ctx.createBufferSource(), g = b.ctx.createGain();
  s.buffer = buf;
  g.gain.value = loud;
  s.connect(g);
  s.start(at);
  send(b, g, wet);
};

const felt = struck([[1, 1, 2.6], [2, 0.22, 1.4], [3, 0.07, 0.7]], 0.02, 0.5);

/** The instruments, by the names a town's neighborhoods give (layout.json), each with its place from left to right. */
export const INSTRUMENTS: Record<string, { pan: number; play: Play }> = {
  "wood-blocks": { pan: -0.35, play: (b, at, hz, l, v) => struck([[1, 0.13, 0.9], [3.93, 0.022, 0.18], [9.2, 0.006, 0.06]], 0.006, 0.45)(b, at, hz, l, v) },
  "reed-flute": {
    pan: 0.25, play: (b, at, hz, lasts, v) => {
      const g = swell(b, at, 0.05 * v, 0.16, lasts, 0.4);
      osc(b, g, at, hz, at + lasts + 1.5, "sine", 0.004);
      const h = swell(b, at, 0.008 * v, 0.2, lasts, 0.3);
      osc(b, h, at, 2 * hz, at + lasts + 1.5, "sine", 0.004);
      send(b, g, 0.9); send(b, h, 0.9);
      breath(b, at, hz * 2, 3, 0.016 * v, 0.12, lasts, 0.3, 0.8);
    },
  },
  "rubber-bands": { pan: 0.4, play: (b, at, hz, l, v) => plucked(0.35, 0.9, 0.35)(b, at, hz, l, 0.085 * v) },
  "chalk-brushes": {
    pan: -0.15, play: (b, at, hz, _l, v) => {
      if (hz > 500) breath(b, at, 2300, 2, 0.03 * v, 0.004, 0, 0.09, 0.4); // the tap
      else if (hz > 300) breath(b, at, 2000, 0.7, 0.02 * v, 0.14, 0.14, 0.4, 0.4); // the stroke away
      else breath(b, at, 1300, 0.7, 0.022 * v, 0.18, 0.2, 0.5, 0.4); // the stroke toward
    },
  },
  "glass-jars": {
    pan: 0.1, play: (b, at, hz, lasts, v) => {
      for (const [k, share] of [[1, 1], [1.003, 0.7], [2.01, 0.1]]) { const g = swell(b, at, 0.021 * share * v, 1.1, lasts, 1.8); osc(b, g, at, hz * k, at + lasts + 5); send(b, g, 1); }
    },
  },
  "music-box": { pan: 0.5, play: (b, at, hz, l, v) => struck([[1, 0.05, 1.8], [2.0, 0.012, 0.9], [5.4, 0.005, 0.2]], 0.004, 0.8)(b, at, hz, l, v) },
  "blown-bottles": {
    pan: -0.1, play: (b, at, hz, lasts, v) => {
      const g = swell(b, at, 0.095 * v, 0.13, lasts, 0.35), h = swell(b, at, 0.02 * v, 0.13, lasts, 0.25);
      osc(b, g, at, hz, at + lasts + 1.5); osc(b, h, at, 3 * hz, at + lasts + 1.5);
      send(b, g, 0.4); send(b, h, 0.4);
      breath(b, at, hz * 4, 2, 0.02 * v, 0.06, lasts * 0.6, 0.3, 0.4);
    },
  },
  "twanged-rulers": { pan: 0, play: (b, at, hz, l, v) => plucked(0.12, 1.1, 0.25)(b, at, hz, l, 0.17 * v) },
  melodica: {
    pan: -0.25, play: (b, at, hz, lasts, v) => {
      const f = b.ctx.createBiquadFilter(), g = swell(b, at, 0.042 * v, 0.09, lasts, 0.25);
      f.type = "lowpass";
      f.frequency.value = Math.min(1500, hz * 3);
      osc(b, f, at, hz, at + lasts + 1, "triangle", 0.003); osc(b, f, at, hz * 1.002, at + lasts + 1, "sawtooth", 0.003);
      f.connect(g);
      send(b, g, 0.7);
    },
  },
};

/** The way out for the whole band: a dry line and the room, into `to`. */
export function stage(ctx: BaseAudioContext, to: AudioNode): (pan: number) => Bus {
  const verb = room(ctx), wet = ctx.createGain();
  wet.gain.value = 1.4;
  verb.connect(wet).connect(to);
  return (pan) => {
    const p = ctx.createStereoPanner();
    p.pan.value = pan;
    p.connect(to);
    return { ctx, dry: p, wet: verb };
  };
}

/** Lay down one bar of the piece from time `at`: the piano's chord and each player's notes, never quite on the beat. */
export function layBar(seat: (instrument: string) => Bus, who: string[], phrase: Phrase, bar: number, at: number) {
  const loose = () => 0.012 * Math.random(), touch = () => 0.85 + 0.3 * Math.random();
  PIANO[phrase][bar].forEach((n, i) => felt(seat("piano"), at + i * 0.09 + loose(), pitch(n), 0, (i ? 0.045 : 0.07) * touch()));
  for (const name of who) for (const n of notesOf(PARTS[name][phrase]))
    if (Math.floor(n.step / STEPS) === bar)
      INSTRUMENTS[name].play(seat(name), at + (n.step % STEPS) * STEP + loose(), n.hz, n.steps * STEP * 0.96, touch());
}

/** When each bar of playing number `n` begins, and what is played in it. */
export function* bars(have: () => string[], start: number): Generator<{ at: number; who: string[]; phrase: Phrase; bar: number }> {
  for (let n = 0, at = start; ; at += REST) for (const phrase of FORM) {
    const who = players(have(), n++).filter((x) => INSTRUMENTS[x] && PARTS[x]);
    for (let bar = 0; bar < BARS; bar++) { yield { at, who, phrase, bar }; at += PHRASE / BARS; }
  }
}

/** Start the music on a running context, into `to`, with the instruments `have` names whenever a phrase begins.
 *  Pausing the context pauses the music. */
export function startMusic(ctx: AudioContext, to: AudioNode, have: () => string[]) {
  const on = stage(ctx, to), seats = new Map<string, Bus>();
  const seat = (name: string) => {
    if (!seats.has(name)) seats.set(name, on(INSTRUMENTS[name]?.pan ?? 0));
    return seats.get(name)!;
  };
  const all = bars(have, ctx.currentTime + 1);
  let next = all.next().value!;
  // each bar is laid down a little before it sounds
  return setInterval(() => {
    while (next.at < ctx.currentTime + 1.5) { layBar(seat, next.who, next.phrase, next.bar, next.at); next = all.next().value!; }
  }, 300);
}
