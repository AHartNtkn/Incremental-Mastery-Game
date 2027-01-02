// What the game reads of a subject: its DAG (content/<subject>/dag.json, written by procedure/decompose.py), each skill's
// hand-made problems (content/<subject>/problems/<skill id>.json; interfaces/src/library/problems.ts), the components they
// are played on (interfaces/src/library/index.ts) and its town. The game hard-codes no subject content.

import type { BoardSet, ProblemSet } from "../../../interfaces/src/library/problems";
import type { Figure } from "../../../interfaces/src/board/problem";
import type { Puzzle } from "../../../interfaces/src/library/puzzle";
import type { Kinds } from "../../../interfaces/src/library/table";
import type { CoinSchedule } from "../core/coin-schedule";
import type { Act, Kind, Look } from "../life/figure";
import type { Animal } from "../life/wild";

export type UnitDecl = { title: string; role?: string };

export type DagNode = {
  id: string;
  title: string;
  role?: string;
  /** The skill's own memory unit: its step's unit, or for a composite skill its own id. */
  newUnit: string;
  composite?: boolean;
  /** Covering edges only. */
  prereqs: string[];
  /** K(node): every unit its gate exercises on every route, including the new one. */
  components: string[];
};

export type DagFile = {
  schema: string;
  subject: string;
  built?: string;
  build?: string;
  base?: unknown;
  /** Steps that are no unit (theory/137): committed where they occur, introduced by no node. */
  local?: string[];
  units?: Record<string, UnitDecl>;
  nodes: DagNode[];
  capstone?: unknown;
  /** The facts to recall, which are no skill's. */
  cards?: DagCard[];
};

/** A fact: what it is given and its answer, in the program's own terms ("_" fills an empty place of a number), and the
 *  skills it belongs with: those that work it out when `worked`, otherwise those that look it up. */
export type DagCard = { id: string; fact: string; given: (string | number)[]; answer: (string | number)[]; skills: string[]; worked?: boolean };

/** How a subject's facts read (game/content/<subject>/cards.json). */
export type CardWords = {
  /** The length of an average skill in program steps, on hard problems: a fact, one step, is worth 1 / skillSteps of
   *  a skill (docs/design.md "What a fact is worth"). */
  skillSteps: number;
  /** By fact: the sentence, {0} and {1} what it is given and {a} its answer; the words for the program's terms
   *  ("0:cm" for one that reads differently as {0}); and
   *  whether its two givens can be asked either way round. A fact about something that can be drawn is asked with a
   *  drawing (content/<subject>/figures.json), and `seen` is what it asks then, where the drawing stands for words. */
  facts: Record<string, { says: string; seen?: string; words?: Record<string, string>; either?: boolean }>;
};

/** One of a building's upgrades (buildings/<node>/building.json): its id, which names its image beside it
 *  (buildings/<node>/<id>.png), and its icon and name in the shop. */
export type Flourish = { id: string; icon: string; name: string };
/** Something residents do at a building once every upgrade it needs is bought (game/tools/life.py says how it is written). */
export type BuildingLife = { does?: string; joins?: string; needs?: string[]; at?: number[]; face?: string; out?: boolean; own?: boolean; small?: boolean; creature?: boolean; with?: string; how?: string };
export type Point = { x: number; y: number };

/** A sprite: one PNG image (its URL) and its width and height in pixels, which are town units, drawn with its centre at
 *  its anchor (a plot, the hall). */
export type Sprite = { src: string; width: number; height: number };

/** A place a building can stand: the street point its door opens onto (an index into streets.points), and the sprite of
 *  scenery/ that stands there until a building's plot does. */
export type Spot = Point & { door?: number; until?: string; width?: number };

/** One of the town's neighborhoods: its name, the instrument it brings to the town's music (src/ui/music.ts), its colour,
 *  its spots, and its open square, kept for a monument. */
export type Neighborhood = { name: string; instrument: string; colour?: string; spots?: Spot[]; square?: Spot };

/** layout.json: where the hall and each node's plot stand (plots keyed by node id, each on a spot of its neighborhood); the
 *  corner the ground's image is laid from (without one, the image repeats as a tile); the part of it that is town, which
 *  the view keeps to; the neighborhoods by id; the streets, as points and the pairs of points they join; and what always
 *  stands along them, each a sprite of scenery/. `greens` are the open places, each a middle and a size, where nothing
 *  stands and people may gather. A spot's and a plot's `width` is the room a building and its upgrades have, in units of
 *  ten pixels (game/tools/art/LOOK.md). `cards` is where the facts stand, by place: each fact's own spot by fact id, in the
 *  order they are learned; the sprites scenery/<art>-<state> for each CardState; and where the place's offer is written, or
 *  without one, under the first of its things that wait. */
export type Layout = {
  cards?: Record<string, { name: string; art: string; label?: Point; at: Record<string, Point> }>;
  hall?: Point; ground?: Point; city?: Point & { w: number; h: number };
  neighborhoods?: Record<string, Neighborhood>;
  streets?: { points: [number, number][]; links: [number, number][] };
  greens?: (Point & { w: number; h: number; neighborhood: string })[];
  props?: (Point & { art: string })[];
  plots?: Record<string, Point & { neighborhood?: string; width?: number }>;
};

/** How a fact's thing in the town looks: on offer, bought and not yet recalled, learned, mastered, or due to be recalled. */
export const CARD_STATES = ["open", "new", "learned", "mastered", "due"] as const;
export type CardState = (typeof CARD_STATES)[number];

/** buildings/<node>/building.json: the building's own upgrades (design.md A8: twelve, which the player buys in
 *  any order; every building has the same number), and where an upgrade with no image shows its icon, in the
 *  order bought; who lives there; and what residents do there. */
export type BuildingFile = { /** The kind of upkeep it needs when its review is due, for game/tools/art/upkeep.py. */ upkeep?: string; upgrades?: Flourish[]; spots?: Point[]; resident?: Look; lives?: BuildingLife[] };

/** A subject's town (game/TOWN.md): layout.json, monuments.json and each building's building.json (by node id)
 *  from game/content/<subject>/town/, each optional, and its PNG images by path under town/ without ".png"
 *  (scenery/<name>, buildings/<node>/building, buildings/<node>/ground for what lies under it, buildings/<node>/upkeep for what needs tending while its review is due (game/tools/art/upkeep.py), buildings/<node>/<upgrade id>, monuments/<id>). Art it leaves out comes from game/content/town-defaults/;
 *  every skill needs a plot in layout.json (game/tools/place_plots.py). Chosen inputs, the town's art (design.md "The town is
 *  the screen": the layout and the art are ours), never derived from learner data. */
export type TownFiles = { hidden?: Record<string, HiddenFile>; layout?: Layout; buildings?: Record<string, BuildingFile>; monuments?: Monument[]; art?: Record<string, Sprite>; life?: LifeFiles; wildlife?: Home[] };

/** What residents can be and do, by name: the modules of the subject's town/life/kinds/ and town/life/acts/, and the animals of town/life/wild/. */
export type LifeFiles = { kinds: Record<string, Kind>; acts: Record<string, Act>; wild?: Record<string, Animal> };

/** wildlife.json: where each animal lives. Its kind is a file of life/wild/ (src/life/wild.ts); n tells those of a kind apart. */
export type Home = Point & { kind: string; n: number };

/** hidden.json, by name: something in the town that does a little turn when it happens to be tapped, and that nothing points
 *  out. Its drawings are side by side in hidden/<name>.png, each `wide` pixels; it is part of the scenery `on`,
 *  the hall or whichever of the props drawn with that sprite stands nearest it, so it goes wherever that does, and its middle
 *  is at (x, y) from there; `tap` is the part of a drawing that answers; `play` is the drawing to show at each tenth of a
 *  second; and `sound` is one of the town's (src/ui/sound.ts). */
export type HiddenFile = Point & { wide: number; on: string; tap: Point & { w: number; h: number }; play: number[]; sound: string };

/** A monument and its one puzzle (note 88 §4c), named by id. The puzzle is a chosen input (note 76 §4 item 5),
 *  written as a module of the subject (interfaces/src/<subject>/puzzles.ts) that names the skills its moves use.
 *  When the monument opens is read from them (src/content/monuments.ts), never written here. */
export type Monument = Point & { id: string; puzzle: string };

/** One skill's problems, ready to play, with what the game works out from them. */
export type Lesson = {
  set: ProblemSet | BoardSet;
  /** The skills its problems need that don't come before it in the DAG: the game waits to unlock the skill until these
   *  are learned too (procedure/content-creation.md "Enough problems"). */
  after: string[];
  /** Its lesson and review in standard minutes (core/pace.ts minutesOf). */
  minutes: { lesson: number; review: number };
};

/** What the subject's players are like (game/content/<subject>/players.json, with its source): how fast the typical
 *  one reads. */
export type Players = { wordsPerMinute: number };

/** What the game needs from a content package. */
export type ContentPackage = {
  dag: DagFile;
  /** Each skill's problems, by skill id. A skill with none yet has no entry. */
  lessons: Record<string, Lesson>;
  /** The subject's components, by name, that problems and puzzles are played on. */
  kinds: Kinds;
  /** Present whenever the DAG has facts. */
  cards?: CardWords;
  /** The drawings of the facts that are asked with one, by fact id: several each, and one of them is drawn. */
  figures?: Record<string, Figure[]>;
  /** Present whenever there are problems. */
  players?: Players;
  /** The coin schedule calculated for this content (core/coin-schedule.ts; docs/theory/161). Absent until
   *  it is; then no coin side is shown. */
  schedule?: CoinSchedule;
  /** The subject's town (game/content/<subject>/town/), if any of it is authored. */
  town?: TownFiles;
  /** The subject's puzzles by id (interfaces/src/<subject>/puzzles.ts, PUZZLES), each held by one monument. */
  puzzles?: Record<string, Puzzle>;
  label: string;
};

/** The normalized node the game uses. */
export type Node = {
  id: string;
  title: string;
  unit: string;
  prereqs: string[];
  components: string[];
  /** Whether the skill has problems. One with none yet can't be taught, and is not offered. */
  taught: boolean;
  /** The skills beyond its prerequisites that must also be learned before its lesson opens (Lesson.after). */
  after: string[];
  /** The facts it looks up and no skill works out: they are learned before its lesson opens. */
  facts: string[];
  /** The skill's lesson and review in standard minutes, once it has problems: what skill prices are computed from
   *  (core/economy.ts). */
  minutes?: { lesson: number; review: number };
};

export function normalize(pkg: ContentPackage): Node[] {
  const nodes = pkg.dag.nodes.map((n): Node => {
    const lesson = pkg.lessons[n.id];
    return {
      id: n.id, title: n.title, unit: n.newUnit, prereqs: n.prereqs ?? [], components: n.components?.length ? n.components : [n.newUnit],
      taught: !!lesson, after: lesson?.after ?? [], facts: (pkg.dag.cards ?? []).filter((c) => !c.worked && c.skills.includes(n.id)).map((c) => c.id), ...(lesson ? { minutes: lesson.minutes } : {}),
    };
  });
  const ids = new Set(nodes.map((n) => n.id));
  for (const n of nodes) {
    for (const p of n.prereqs) if (!ids.has(p)) throw new Error(`node ${n.id}: unknown prerequisite ${p}`);
    for (const p of n.after) if (!ids.has(p)) throw new Error(`node ${n.id}: a problem needs unknown skill ${p}`);
  }
  return nodes;
}
