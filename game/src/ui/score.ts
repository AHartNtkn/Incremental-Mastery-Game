// The town's music, written down: one slow piece in C whose nine parts are written to fit together in any number, since
// the neighborhoods that bring them can open in any order. The hall's own piano is always there. All of it is built on
// C D E G A with an F or a B in passing, so the sounds of buildings and collecting (sound.ts) fall in tune with it.
//
// The piece is two phrases of eight bars, A and B, played over and over. A part is one string a bar, four beats of two
// steps each: a note such as "E5" starts there, "-" holds the note before it, "." is silence.

export const TEMPO = 58; // beats a minute
export const STEPS = 8; // in a bar
export const BARS = 8; // in a phrase

export type Phrase = "A" | "B";
export type Part = Record<Phrase, string[]>;

/** Under the bars, the chords: C  Am  F  G  |  Em  Am  Dm  G   and   F  C  Dm  Am  |  F  G  C  C. */
export const PIANO: Record<Phrase, string[][]> = {
  A: [["C3", "G3", "E4"], ["A2", "G3", "C4"], ["F2", "A3", "E4"], ["G2", "A3", "D4"], ["E3", "G3", "D4"], ["A2", "E3", "C4"], ["D3", "A3", "E4"], ["G2", "G3", "D4"]],
  B: [["F2", "A3", "C4"], ["C3", "G3", "D4"], ["D3", "A3", "C4"], ["A2", "G3", "E4"], ["F2", "A3", "G4"], ["G2", "A3", "D4"], ["C3", "G3", "E4"], ["C3", "G3", "D4"]],
};

/** Each instrument's part. */
export const PARTS: Record<string, Part> = {
  // soft mallets on wood: a rocking figure
  "wood-blocks": {
    A: ["G4 . E4 . C4 . . .", ". . E4 . G4 . A4 .", "A4 . . E4 . . C4 .", "D4 . . . . . . .", "G4 . E4 . D4 . . .", ". . E4 . A4 . G4 .", "E4 . . D4 . . A3 .", "G3 . . . . . . ."],
    B: ["C4 . . A4 . . G4 .", "E4 . . . . . . .", "D4 . . A4 . . G4 .", "E4 . . . . . . .", "A4 . G4 . E4 . . .", ". . D4 . G4 . . .", "E4 . . G4 . . C5 .", "G4 . . . . . . ."],
  },
  // a breathy flute: long, singing lines
  "reed-flute": {
    A: [". . . . . . . .", "E5 - - - - - D5 -", "C5 - - - - - - .", ". . . . . . . .", "D5 - - - - - E5 -", "C5 - - - - - . .", "A4 - - - - - - -", "- - . . . . . ."],
    B: ["A4 - - - C5 - - -", "G4 - - - - - - .", ". . . . . . . .", "E5 - - - - - D5 -", "C5 - - - A4 - - -", "D5 - - - - - - .", "G4 - - - - - - -", "- - . . . . . ."],
  },
  // plucked rubber bands: light, off the beat
  "rubber-bands": {
    A: [". G3 . C4 . . . .", ". G3 . E4 . . . .", ". A3 . C4 . . . .", ". A3 . D4 . . B3 .", ". G3 . B3 . . . .", ". A3 . E4 . . . .", ". A3 . D4 . . . .", ". G3 . D4 . . . ."],
    B: [". A3 . C4 . . . .", ". G3 . E4 . . . .", ". A3 . D4 . . . .", ". G3 . C4 . . . .", ". A3 . E4 . . . .", ". G3 . D4 . . . .", ". G3 . C4 . . E4 .", ". . . . . . . ."],
  },
  // chalk and felt on a board: two gentle strokes and a tap (the note is only its brightness)
  "chalk-brushes": {
    A: ["C4 . . . G4 . . .", "C4 . . . G4 . . C5", "C4 . . . G4 . . .", "C4 . . . G4 . C5 .", "C4 . . . G4 . . .", "C4 . . . G4 . . C5", "C4 . . . G4 . . .", "C4 . . . . . . ."],
    B: ["C4 . . . G4 . . .", "C4 . . . G4 . . C5", "C4 . . . G4 . . .", "C4 . . . G4 . C5 .", "C4 . . . G4 . . .", "C4 . . . G4 . . C5", "C4 . . . G4 . . .", "C4 . . . . . . ."],
  },
  // rubbed glass: single tones held over two bars
  "glass-jars": {
    A: ["G5 - - - - - - -", "- - - - - - . .", "E5 - - - - - - -", "- - - - - - . .", "D5 - - - - - - -", "- - - - - - . .", "A5 - - - - - - -", "G5 - - - - - . ."],
    B: ["E5 - - - - - - -", "- - - - - - . .", "A5 - - - - - - -", "G5 - - - - - . .", "C5 - - - - - - -", "D5 - - - - - . .", "E5 - - - - - - -", "- - - - - - . ."],
  },
  // a small music box: a few high notes at the ends of lines
  "music-box": {
    A: [". . . . . . . .", ". . . . G5 . E5 .", "C5 . . . . . . .", ". . . . D5 . G5 .", ". . . . . . . .", ". . . . E5 . C5 .", "D5 . . . . . . .", ". . . . . . G5 ."],
    B: ["A5 . G5 . E5 . . .", ". . . . . . . .", ". . . . A5 . G5 .", "E5 . . . . . . .", ". . . . . . . .", ". . . . G5 . D5 .", "E5 . . . C5 . . .", ". . . . . . . ."],
  },
  // breath across bottles: low, round and slow
  "blown-bottles": {
    A: ["C3 - - - - . G3 -", "A2 - - - - - . .", "F2 - - - - . C3 -", "G2 - - - - - . .", "E3 - - - - . . .", "A2 - - - - . E3 -", "D3 - - - - - . .", "G2 - - - - - . ."],
    B: ["F2 - - - - . C3 -", "C3 - - - - - . .", "D3 - - - - . A2 -", "A2 - - - - - . .", "F2 - - - - . . .", "G2 - - - - . D3 -", "C3 - - - - - - -", "- - - - . . . ."],
  },
  // a ruler twanged on a desk edge: a short, springy low note
  "twanged-rulers": {
    A: ["C3 . . . . . . .", "A2 . . . . E3 . .", "F2 . . . . . . .", "G2 . . . . D3 . .", "E3 . . . . . . .", "A2 . . . . E3 . .", "D3 . . . . . . .", "G2 . . . G2 . . ."],
    B: ["F2 . . . . C3 . .", "C3 . . . . . . .", "D3 . . . . A2 . .", "A2 . . . . . . .", "F2 . . . . C3 . .", "G2 . . . . . . .", "C3 . . . . G2 . .", "C3 . . . . . . ."],
  },
  // a melodica: the tune, when it comes
  melodica: {
    A: ["E4 - - G4 - - - -", "- - . . . . . .", "A4 - - G4 - - E4 -", "D4 - - - - - . .", "G4 - - E4 - - - -", "- - . . C4 - D4 -", "E4 - - - D4 - - -", "- - - . . . . ."],
    B: ["C4 - - A4 - - - -", "G4 - - - - - . .", ". . . . D4 - E4 -", "G4 - - - - - . .", "A4 - - G4 - - E4 -", "D4 - - - - - . .", "E4 - - D4 - - C4 -", "- - - - - - . ."],
  },
};

/** The most instruments that play at once beside the piano, so nine neighborhoods are no louder than three. */
const TOGETHER = 3;
/** Pairs that would crowd each other: two basses, two tunes. */
const CROWDED = [["blown-bottles", "twanged-rulers"], ["reed-flute", "melodica"]];

/** Who plays phrase number `n` (from 0), out of the instruments the town has, in the order it got them. The first phrase
 *  of each playing is one instrument alone with the piano, the newest to begin with. After that whoever has played least
 *  goes next. While there are only one or two, the piano has the middle of the playing to itself. */
export function players(have: string[], n: number): string[] {
  const played = new Map(have.map((v) => [v, 0]));
  let now: string[] = [];
  for (let k = 0; k <= n && have.length; k++) {
    const turn = k % FORM.length;
    now = [];
    if (turn === 0) now = [have[(have.length - 1 + k / FORM.length) % have.length]];
    else if (turn !== 3 || have.length > 2)
      for (const v of [...have].sort((a, b) => played.get(a)! - played.get(b)!))
        if (now.length < TOGETHER && !CROWDED.some((c) => c.includes(v) && now.some((o) => c.includes(o)))) now.push(v);
    for (const v of now) played.set(v, played.get(v)! + 1);
  }
  return now;
}

/** The phrases of one playing, then it rests. */
export const FORM: Phrase[] = ["A", "A", "B", "A", "B", "B"];

export type Note = { step: number; steps: number; hz: number };
const NOTE = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 } as const;
export function pitch(name: string): number {
  const m = /^([A-G])(\d)$/.exec(name);
  if (!m) throw new Error(`not a note: ${name}`);
  return 440 * 2 ** ((NOTE[m[1] as keyof typeof NOTE] + 12 * (Number(m[2]) - 4) - 9) / 12);
}
/** A part's notes over a phrase, a held note running on across bars. */
export function notesOf(bars: string[]): Note[] {
  const out: Note[] = [];
  bars.join(" ").split(" ").forEach((s, step, all) => {
    if (s === "." || s === "-") {
      if (s === "-" && (step === 0 || all[step - 1] === ".")) throw new Error(`step ${step} holds no note`);
      if (s === "-") out[out.length - 1].steps++;
    } else out.push({ step, steps: 1, hz: pitch(s) });
  });
  return out;
}
