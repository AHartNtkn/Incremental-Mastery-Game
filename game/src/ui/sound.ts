// The town's sounds: soft, short and low, made here from a few plain tones, so there is no sound file to load. They
// never ask for attention, and there are none while a problem is open. The browser lets a page make sound only once
// the player has touched it, so the first sound waits for that.

import { startMusic } from "./music";

const KEY = "mastery-town:quiet";
let quiet = (() => { try { return localStorage.getItem(KEY) === "1"; } catch { return false; } })();
export const isQuiet = () => quiet;
export function setQuiet(on: boolean) {
  quiet = on;
  try { localStorage.setItem(KEY, on ? "1" : "0"); } catch { /* it still holds until the page closes */ }
  if (live) live.out.gain.setTargetAtTime(on ? 0 : LEVEL, live.ctx.currentTime, 0.05);
  tune();
}

/** How loud the whole of it is. */
const LEVEL = 0.5;
type Out = { ctx: BaseAudioContext; out: GainNode };
let live: (Out & { ctx: AudioContext }) | undefined;

/** Where every sound goes: a low-pass that takes off any edge, then the volume. */
export function outOf<C extends BaseAudioContext>(ctx: C): { ctx: C; out: GainNode } {
  const out = ctx.createGain(), soft = ctx.createBiquadFilter();
  out.gain.value = LEVEL;
  soft.type = "lowpass";
  soft.frequency.value = 2600;
  out.connect(soft).connect(ctx.destination);
  return { ctx, out };
}

/** One struck tone that swells in over `rise` seconds and dies away over about `fall`. */
function tone({ ctx, out }: Out, at: number, hz: number, loud: number, rise: number, fall: number, to = hz) {
  const o = ctx.createOscillator(), g = ctx.createGain();
  o.frequency.setValueAtTime(hz, at);
  if (to !== hz) o.frequency.exponentialRampToValueAtTime(to, at + fall * 0.4);
  g.gain.setValueAtTime(0, at);
  g.gain.linearRampToValueAtTime(loud, at + rise);
  g.gain.setTargetAtTime(0, at + rise, fall / 5);
  o.connect(g).connect(out);
  o.start(at);
  o.stop(at + rise + fall * 1.6);
}
/** A wooden bar struck with a soft mallet: its note, and the faint fourth harmonic that dies first. */
function bar(o: Out, at: number, hz: number, loud: number) {
  tone(o, at, hz, loud, 0.012, 1.5);
  tone(o, at, 4 * hz, loud * 0.1, 0.008, 0.35);
}
/** Paper or dust: a breath of noise around one pitch. */
function breath({ ctx, out }: Out, at: number, hz: number, loud: number, lasts: number) {
  const n = Math.ceil(ctx.sampleRate * lasts), buf = ctx.createBuffer(1, n, ctx.sampleRate), d = buf.getChannelData(0);
  for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
  const src = ctx.createBufferSource(), band = ctx.createBiquadFilter(), g = ctx.createGain();
  src.buffer = buf;
  band.type = "bandpass";
  band.frequency.value = hz;
  band.Q.value = 0.8;
  g.gain.setValueAtTime(0, at);
  g.gain.linearRampToValueAtTime(loud, at + lasts * 0.35);
  g.gain.linearRampToValueAtTime(0, at + lasts);
  src.connect(band).connect(g).connect(out);
  src.start(at);
}

// Every note is one of C D E G A, so any that meet sound well together.
const C4 = 261.63, E4 = 329.63, G4 = 392, A4 = 440, C5 = 523.25, G3 = 196;

/** Each sound, laid down from time `at` (seconds). */
export const SOUNDS = {
  /** The sheet of paper opening. */
  paper: (o: Out, at: number) => { breath(o, at, 1300, 0.26, 0.7); breath(o, at + 0.45, 1000, 0.18, 0.8); },
  /** The building setting down, and the notes of what it adds. */
  land: (o: Out, at: number) => {
    // the thump, and the same an octave up for speakers too small for it
    tone(o, at, 105, 0.42, 0.02, 0.5, 62); tone(o, at, 210, 0.14, 0.02, 0.35, 124);
    breath(o, at, 380, 0.2, 0.9);
    bar(o, at + 0.35, C4, 0.16); bar(o, at + 0.6, E4, 0.14); bar(o, at + 0.85, G4, 0.13);
  },
  /** An upgrade standing up in its place. */
  upgrade: (o: Out, at: number) => { breath(o, at, 1100, 0.18, 0.5); tone(o, at + 0.75, 130, 0.25, 0.015, 0.3, 90); bar(o, at + 0.85, G4, 0.12); },
  /** A knuckle on a small door, and the door coming open: something hidden has been found. */
  knock: (o: Out, at: number) => {
    for (const [t, k] of [[0, 1], [0.17, 0.75]]) { tone(o, at + t, 300, 0.3 * k, 0.004, 0.13, 215); tone(o, at + t, 710, 0.07 * k, 0.003, 0.06); }
    breath(o, at + 0.5, 900, 0.09, 0.35); bar(o, at + 0.85, E4, 0.07); bar(o, at + 1.02, A4, 0.07);
  },
  /** Bubbles rising, and, when what made them has gone down again, one more. */
  bubbles: (o: Out, at: number) => {
    for (const [t, hz, loud] of [[0, 330, 0.12], [0.2, 415, 0.1], [0.37, 370, 0.09], [0.52, 494, 0.08], [5.6, 294, 0.1]]) tone(o, at + t, hz, loud, 0.02, 0.16, hz * 1.7);
  },
  /** A sleepy mouse: a yawn, as small as it is. */
  squeak: (o: Out, at: number) => { breath(o, at + 0.3, 700, 0.06, 0.8); tone(o, at + 3, 620, 0.06, 0.25, 0.9, 420); },
  /** A spring let go, wobbling to rest. */
  spring: (o: Out, at: number) => {
    tone(o, at + 0.1, 300, 0.12, 0.004, 0.08, 230); tone(o, at + 0.3, 300, 0.12, 0.004, 0.08, 230);
    for (let i = 0; i < 6; i++) tone(o, at + 0.72 + i * 0.13, i % 2 ? 330 : 262, 0.13 * 0.75 ** i, 0.01, 0.2, i % 2 ? 262 : 392);
    tone(o, at + 5.1, 190, 0.16, 0.005, 0.15, 130);
  },
  /** Five small voices, and one that won't stop. */
  choir: (o: Out, at: number) => {
    const sing = (t: number, hz: number, lasts: number, loud: number) => { tone(o, at + t, hz, loud, 0.12, lasts * 2.2); tone(o, at + t, 2 * hz, loud * 0.18, 0.15, lasts * 1.6); };
    for (const [t, notes] of [[1.2, [C4, E4]], [1.87, [E4, G4]], [2.53, [G4, C5]]] as [number, number[]][]) for (const n of notes) sing(t, n, 0.55, 0.07);
    sing(3.4, 587.33, 1.6, 0.05); sing(3.5, C5, 1.7, 0.1);
  },
  /** Pigeons, one after another and then together. */
  coo: (o: Out, at: number) => { for (const t of [0.5, 2.4, 3.7, 5, 5.15, 5.35]) { tone(o, at + t, 262, 0.1, 0.05, 0.22, 330); tone(o, at + t + 0.22, 330, 0.12, 0.06, 0.45, 247); } },
  /** Small careful steps up a ruler, and down it again. */
  tiptoe: (o: Out, at: number) => { [C4, E4, G4, 0, 0, 0, G4, E4, C4].forEach((hz, i) => { if (hz) bar(o, at + 0.4 + i * 0.8 + (i > 4 ? 0.1 : 0), hz, 0.09); }); bar(o, at + 3, C5, 0.06); },
  /** One contented croak, and rain on an umbrella. */
  ribbit: (o: Out, at: number) => {
    for (const t of [1.3, 1.42, 1.54, 5]) tone(o, at + t, 175, 0.16, 0.01, 0.1, 235);
    for (let i = 0; i < 14; i++) tone(o, at + 3.8 + i * 0.09, [880, 784, 1047][(i * 2) % 3], 0.025, 0.003, 0.05);
  },
  /** Paper wings. */
  flutter: (o: Out, at: number) => { breath(o, at + 0.2, 1500, 0.08, 0.6); for (let i = 0; i < 24; i++) if (i < 14 || i > 17) breath(o, at + 1.6 + i * 0.145 + (i > 17 ? 1.1 : 0), 900, 0.05, 0.1); },
  /** Four colours tried on, each its own note. */
  shimmer: (o: Out, at: number) => { [[1.3, C4], [2.4, E4], [3.4, G4], [4.4, C5], [5.6, A4]].forEach(([t, hz]) => { bar(o, at + t, hz, 0.07); bar(o, at + t + 0.12, hz * 1.5, 0.035); }); },
  /** The town's income collected. */
  collect: (o: Out, at: number) => { bar(o, at, G3, 0.1); bar(o, at + 0.09, C5, 0.13); bar(o, at + 0.24, A4, 0.1); },
} as const;

/** Play a sound, `wait` milliseconds from now. Returns how to call it off. */
export function play(name: keyof typeof SOUNDS, wait = 0): () => void {
  const h = setTimeout(() => {
    if (quiet || typeof AudioContext === "undefined") return;
    live ??= outOf(new AudioContext());
    const o = live;
    const go = () => SOUNDS[name](o, o.ctx.currentTime + 0.02);
    if (o.ctx.state === "running") go();
    else o.ctx.resume().then(go, () => {});
  }, wait);
  return () => clearTimeout(h);
}

/** How loud the music is under everything else. */
export const MUSIC_LEVEL = 0.55;
let band: { ctx: AudioContext; out: GainNode; rest?: ReturnType<typeof setTimeout> } | undefined;
let wanted = false, instruments: string[] = [];

/** Fades the music in, or away and then stops it where it is, as things stand now. It waits for the player's first touch. */
function tune() {
  const on = wanted && !quiet && !document.hidden;
  if (!band) {
    if (!on || typeof AudioContext === "undefined" || !navigator.userActivation?.hasBeenActive) return;
    const ctx = new AudioContext(), out = ctx.createGain();
    out.gain.value = 0;
    out.connect(ctx.destination);
    band = { ctx, out };
    startMusic(ctx, out, () => instruments);
  }
  const { ctx, out } = band;
  clearTimeout(band.rest);
  if (on) void ctx.resume().catch(() => {});
  else band.rest = setTimeout(() => void ctx.suspend(), 1800);
  out.gain.cancelScheduledValues(ctx.currentTime);
  out.gain.setTargetAtTime(on ? MUSIC_LEVEL : 0, ctx.currentTime, on ? 1 : 0.35);
}
/** Whether the music should be playing: it should whenever no problem is open. */
export function setMusic(on: boolean) { wanted = on; tune(); }
/** The instruments the town has, in the order it got them. A new one comes in at the next phrase. */
export function setInstruments(have: string[]) { instruments = have; }
if (typeof document !== "undefined") {
  document.addEventListener("visibilitychange", tune);
  document.addEventListener("pointerup", tune);
  document.addEventListener("keyup", tune);
}
