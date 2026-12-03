// Book I's template kit: a chosen input of the interfaces stage, written by Book I's translate thread
// (content/euclid-book1/TRANSLATE.md §5).
//
// responses: what a template offers at one commit, read from the translation record's `commits`
// (content/euclid-book1/procedure/tools/record.py), and for a stored instance from instance_commits.json
// (tools/instances.py, by the record's function), per problem, trace and the step's scope path
// (its id, inside a supposition "<supposition id>/<id>"; the compiler's at.id): the
// listed responses, the template's number of distinct responses there (m, every card on every legal
// binding for cite, note 69 §4 rule 4) and the listed response whose product is the step's result.
//
// product: the product a response sets on the step's inputs. Trace-restricted (note 69 §5): the right
// response gives the step's result; any other gives undefined (no product) until the production
// evaluator exists. For option-drop the right response is the result itself.
//
// face: the words a carrier shows: a fact in Book I's words, a card by its name and enunciation (the
// record's conventions.faces, from domain/faces.json), an option chip by what it says.
//
// givenCarrier / productCarrier: the carriers of TRANSLATE.md §1 by the value's shape: a point
// ({pt, at}), a line ({seg}, {ray}), a circle ({circle}), a fact-card (a fact, or a list of facts).
import type { CompiledStep, Language, StepAt, TemplateKit, Visible } from "../../engine/compile";
import record from "../../../../content/euclid-book1/procedure/translation.json";
// the stored instances' commits (content/euclid-book1/procedure/tools/instances.py), keyed <family>@<seed>
import instanceCommits from "../../../../content/euclid-book1/procedure/instance_commits.json";

type Commit = { size: number; listed: string[]; right: string };
const REC = record as unknown as {
  commits: Record<string, Record<string, Record<string, Commit>>>;
  conventions: { faces?: Record<string, string>; relations?: Record<string, { words: string }> };
  option_faces?: Record<string, string>;
};
// instance_commits.json stores each distinct listed-responses list once; a commit names its list by index
const INST = instanceCommits as unknown as {
  lists: string[][];
  commits: Record<string, Record<string, Record<string, Omit<Commit, "listed"> & { listed: number }>>>;
};
const decoded: typeof REC.commits = {};
for (const [p, ts] of Object.entries(INST.commits)) {
  decoded[p] = {};
  for (const [t, ss] of Object.entries(ts)) {
    decoded[p][t] = {};
    for (const [id, c] of Object.entries(ss)) decoded[p][t][id] = { ...c, listed: INST.lists[c.listed] };
  }
}
const COMMITS = { ...REC.commits, ...decoded };
const CARDS = REC.conventions?.faces ?? {};
// a relation-chip of the supposition tray, by its relation's words (TRANSLATE.md §1, "The supposition")
const RELATIONS = (REC.conventions?.relations ?? {}) as Record<string, { words: string; ports?: string[] }>;
const METHODS = REC.option_faces ?? {}; // a method option's words, from the stored traces (review 4, R4-2)

// ---- faces: a fact in Book I's words (TRANSLATE.md §1, fact-card)
const COUNT = ["", "", "two", "three", "four", "five", "six"];
function term(t: string): string {
  if (t === "R") return "a right angle";
  const [k, n] = [t.slice(0, t.indexOf(":")), t.slice(t.indexOf(":") + 1)];
  if (k === "a") return `the angle ${n}`;
  if (k === "s") return n;
  if (k === "t") return `the triangle ${n}`;
  if (k === "S") return `the square on ${n}`;
  if (k === "q") return `the figure ${n}`;
  return t;
}
function side(ts: string[]): string {
  const rights = ts.filter((t) => t === "R").length, rest = ts.filter((t) => t !== "R").map(term);
  if (!rest.length) return rights === 1 ? "a right angle" : `${COUNT[rights] ?? rights} right angles`;
  const parts = [...rest, ...(rights === 1 ? ["a right angle"] : rights > 1 ? [`${COUNT[rights] ?? rights} right angles`] : [])];
  return parts.length === 1 ? parts[0] : `${parts.slice(0, -1).join(", ")} and ${parts[parts.length - 1]} together`;
}
function sentence(f: unknown): string {
  if (!Array.isArray(f)) return String(f);
  const [k, a, b] = f as [string, unknown, unknown];
  if (k === "=" || k === ">") {
    const many = (a as string[]).length > 1;
    const verb = k === "=" ? (many ? "are equal to" : "is equal to") : many ? "are greater than" : "is greater than";
    return `${side(a as string[])} ${verb} ${side(b as string[])}`;
  }
  if (k === "par") return `${a} is parallel to ${b}`;
  if (k === "on") return `${a} lies on ${circleSaid([...(b as string)])}`;
  if (k === "segment") return `${segmentSaid([a as string, b as string])}`;
  if (k === "similar") return `${segmentSaid(a as string[])} and ${segmentSaid(b as string[])} are similar`;
  if (k === "line") return `${(a as string).split("").join(", ").replace(/, ([^,]*)$/, " and $1")} are in one straight line`;
  if (k === "pg") return `${a} is a parallelogram`;
  if (k === "sq") return `${a} is a square`;
  if (k === "rh") return `${a} is a rhombus`;
  if (k === "absurd") return "which is impossible";
  if (k === "not") return `it is not so that ${sentence(a)}`;
  return JSON.stringify(f);
}
const isFact = (v: unknown) => Array.isArray(v) && typeof v[0] === "string";
const OPTION: Record<string, string> = { same: "on the same side", opposite: "on the other side" };

// ---- faces: the figure's carriers and the tool tray (TRANSLATE.md §5), in Book I's words. A value is
// the record ({pt}, {seg}, {ray}, {circle}) or the name the strip shows (figureName in ItemView: "E",
// "AF", "○OA"); a tool response is the tool and its points in order, "join:A>F".
const said2 = (ps: string[]) => ps.join("");
function figure(carrier: string, value: unknown): string | undefined {
  if (isObj(value)) {
    if (typeof value.pt === "string") return `the point ${value.pt}`;
    if (typeof value.seg === "string") return `the straight line ${value.seg}`;
    if (Array.isArray(value.ray)) return `${said2(value.ray as string[])} produced beyond ${(value.ray as string[]).at(-1)}`;
    if (Array.isArray(value.circle)) return circleSaid(value.circle as string[]);
    return undefined;
  }
  if (typeof value !== "string" || !value) return undefined;
  if (carrier === "point") return `the point ${value}`;
  if (carrier === "line") return `the straight line ${value}`;
  if (carrier === "circle") return circleSaid([...value.replace(/^○/, "")]);
  return undefined;
}
function circleSaid([c, ...r]: string[]): string {
  return `the circle with centre ${c} through ${said2(r)}`;
}
// a segment of a circle (["OA", "ADB"]: the circle with centre O through A, cut off by AB through D)
function segmentSaid([cn, arc]: string[]): string {
  return `the segment ${arc} of ${circleSaid([...cn])}`;
}
const TOOL: Record<string, string> = { join: "join two points", produce: "produce a straight line", circle: "describe a circle" };
function toolSaid(v: string): string | undefined {
  const [tool, pts] = [v.slice(0, v.indexOf(":") < 0 ? v.length : v.indexOf(":")), v.includes(":") ? v.slice(v.indexOf(":") + 1).split(">") : []];
  if (!pts.length) return TOOL[tool];
  const [a, b] = pts;
  if (tool === "join") return `join ${a}${b}`;
  if (tool === "produce") return `produce ${a}${b} beyond ${b}`;
  if (tool === "circle") return `with centre ${a} and radius ${a}${b} describe a circle`;
  return undefined;
}
// a place on the figure (the point-maker's tray): shown on the figure, never spelled out as coordinates
const isPlace = (v: unknown) => {
  const x = typeof v === "string" && v.startsWith("[") ? (() => { try { return JSON.parse(v) as unknown; } catch { return v; } })() : v;
  return Array.isArray(x) && x.length === 2 && x.every((n) => typeof n === "number");
};

function commitAt(at: StepAt, step: CompiledStep, template: string): Commit {
  const c = COMMITS?.[at.problem]?.[String(at.trace)]?.[at.id];
  if (!c) throw new Error(`euclid-book1 kit: the translation record has no commit ${at.problem} trace ${at.trace} ${at.id} (${step.rule}, ${template}); run the translate and instances stages`);
  return c;
}

const isObj = (v: unknown): v is Record<string, unknown> => !!v && typeof v === "object" && !Array.isArray(v);

/** The carrier a value sits on in the figure layout. */
function carrierOf(value: unknown): string {
  if (isObj(value)) {
    if ("pt" in value) return "point";
    if ("seg" in value || "ray" in value) return "line";
    if ("circle" in value) return "circle";
    if ("facts" in value) return "fact-card";
  }
  if (Array.isArray(value)) return "fact-card"; // a fact, or a list of facts ([["=", ...], ...])
  throw new Error(`euclid-book1 kit: no carrier for ${JSON.stringify(value)}`);
}

const PRODUCT: Record<string, string> = {
  "option-drop": "option-chip",
  state: "fact-card",
  suppose: "fact-card",
};

/** A family's goal as the player reads it, when the family states it as a value, not a sentence (a
 *  written anchor: its one step's result as the trace stores it; a decision: what it decides). The
 *  item compiler takes it as the prompt (note 15 §7.18 rule 1); undefined: no sentence for it. */
export function goal(value: unknown): string | undefined {
  const cap = (x: string) => x.charAt(0).toUpperCase() + x.slice(1) + ".";
  const facts = (fs: unknown[]) => fs.map(sentence).join("; and ");
  if (isFact(value)) return (value as unknown[])[0] === "absurd" ? "Show that what is supposed is impossible." : cap(`show that ${sentence(value)}`);
  if (Array.isArray(value) && value.length && value.every(isFact)) return cap(`show that ${facts(value)}`);
  if (!isObj(value)) return undefined;
  if (typeof value.decide === "string") return value.plan ? "Choose a method." : value.decide ? cap(`decide ${value.decide}`) : undefined;
  if (typeof value.pt === "string")
    return Array.isArray(value.facts) && value.facts.length ? cap(`find a point ${value.pt} such that ${facts(value.facts)}`) : cap(`mark the point ${value.pt}`);
  // a construction that makes several points (productions.MAKES): {points: {name: place}, facts}
  if (isObj(value.points)) {
    const ns = Object.keys(value.points as Record<string, unknown>);
    const named = ns.length === 1 ? `a point ${ns[0]}` : `points ${ns.slice(0, -1).join(", ")} and ${ns[ns.length - 1]}`;
    return Array.isArray(value.facts) && value.facts.length ? cap(`find ${named} such that ${facts(value.facts)}`) : cap(`mark ${named}`);
  }
  const f = figure("line", value) ?? figure("circle", value);
  return f ? cap(`draw ${f}`) : undefined;
}

// The words that caption a step type's option row where an item draws several of one template
// (TemplateKit.typeName; decision 2026-12-01 "A step type's row or board is captioned where an item draws
// several of one template"). Player-facing: short and plain, each told apart from the others, taken from
// the stored features' own words for what the step decides (bank traces' `feature`).
const TYPE_NAMES: Record<string, string> = {
  "rec.between": "which line lies between",
  "rec.inside": "inside the angle or not",
  "rec.ray": "which ray it lies on",
  "rec.foot": "where the perpendicular falls",
  "rec.meets": "where the lines meet",
  "rec.on_line": "which straight line it lies on",
  "rec.sector": "which angle it falls in",
  "rec.side": "which side of the line",
  plan: "which method",
};

// ---- the supposition (TRANSLATE.md §1, "The supposition"): the fact a relation-chip makes of the carriers
// picked on its ports, in order, in the form the productions write it (tools/translate.py supposed_by, written
// again here because the session cannot run Python); undefined where a carrier does not fit its port, so
// the drop supposes nothing.
const factsOf = (v: unknown): unknown[] => (isFact(v) ? [v] : Array.isArray(v) && v.every(isFact) ? v : isObj(v) && Array.isArray(v.facts) ? v.facts as unknown[] : []);
const oneFact = (v: unknown): unknown[] | undefined => { const fs = factsOf(v); return fs.length === 1 ? fs[0] as unknown[] : undefined; };
/** Does a value fit a relation's port token (productions.py's sorts as the relations name them)? */
function fitsPort(token: string, v: unknown): boolean {
  const [sort, ref] = token.split(":");
  if (sort === "pt") return isObj(v) && typeof v.pt === "string";
  if (sort === "obj") return isObj(v) && (ref === "seg" ? typeof v.seg === "string" : ref === "circle" ? Array.isArray(v.circle) && v.circle.length === 2 : false);
  if (sort === "fact") return oneFact(v)?.[0] === ref;
  return false;
}
const sortStr = (x: string) => [...x].sort().join("");
const cmpList = (a: unknown[], b: unknown[]) => { const x = JSON.stringify(a), y = JSON.stringify(b); return x < y ? -1 : x > y ? 1 : 0; };
/** The fact relation `rel` makes of the carriers' values, in port order (translate.supposed_by). */
export function supposedBy(rel: string, vals: unknown[]): unknown[] | undefined {
  const ports = RELATIONS[rel]?.ports;
  if (!ports || ports.length !== vals.length || !vals.every((v, i) => fitsPort(ports[i], v))) return undefined;
  const o = vals as Record<string, unknown>[];
  if (rel === ">") return [">", [`s:${sortStr(String(o[0].seg))}`], [`s:${sortStr(String(o[1].seg))}`]];
  if (rel === "=") { const x = [`s:${sortStr(String(o[0].seg))}`], y = [`s:${sortStr(String(o[1].seg))}`]; return ["=", ...[x, y].sort(cmpList)]; }
  if (rel === ">R" || rel === "<R") {
    const [a, v, b] = o.map((x) => String(x.pt));
    if (new Set([a, v, b]).size < 3) return undefined;
    const [x, y] = [a, b].sort(), ang = [`a:${x}${v}${y}`];
    return rel === ">R" ? [">", ang, ["R"]] : [">", ["R"], ang];
  }
  if (rel === "not") { const [c, b, d] = o.map((x) => String(x.pt)); const [x, y] = [c, d].sort(); return ["not", ["line", x + b + y]]; }
  if (rel === "line") { const [c, b, d] = o.map((x) => String(x.pt)); const [x, y] = [c, d].sort(); return ["line", x + b + y]; }
  if (rel === "on") return ["on", o[0].pt, (o[1].circle as string[]).join("")];
  if (rel === "similar") return ["similar", ...vals.map((v) => oneFact(v)!.slice(1)).sort(cmpList)];
  return undefined;
}
/** The relation-chip that supposes `f` (translate.chip_of): its relation, except that an angle compared with a
 *  right angle has a chip of its own each way. */
export function chipOf(f: unknown[]): string {
  const isR = (t: unknown) => JSON.stringify(t) === JSON.stringify(["R"]);
  if (f[0] === ">" && (isR(f[1]) || isR(f[2]))) return isR(f[2]) ? ">R" : "<R";
  return String(f[0]);
}
/** A supposed fact in the form supposedBy writes it (productions.norm for the relations of the tray). */
function normSupposed(f: unknown[]): unknown[] {
  const [k, a, b] = f;
  if (k === ">") return [">", [...(a as string[])].sort(), [...(b as string[])].sort()];
  if (k === "line") { const t = String(a); const [x, y] = [t[0], t[2]].sort(); return ["line", x + t[1] + y]; }
  if (k === "=") return ["=", ...[[...(a as string[])].sort(), [...(b as string[])].sort()].sort(cmpList)];
  if (k === "not" && Array.isArray(a) && a[0] === "line") return ["not", normSupposed(a as unknown[])];
  if (k === "similar") return ["similar", ...(f.slice(1) as unknown[][]).sort(cmpList)];
  return f;
}

export const KIT: TemplateKit = {
  goal,
  typeName(rule: string): string | undefined {
    return TYPE_NAMES[rule];
  },
  responses(template: string, step: CompiledStep, _givens: Record<string, unknown>, at: StepAt): Language {
    const c = commitAt(at, step, template);
    return { listed: c.listed, size: c.size };
  },
  product(template: string, step: CompiledStep, response: string, at: StepAt): string | undefined {
    return response === commitAt(at, step, template).right ? step.result : undefined;
  },
  // a supposition's commit binds the carriers of its fact's terms: the first ordered group of the carriers
  // visible there, in their order, that its relation-chip makes the fact of (TRANSLATE.md §1)
  binding(template: string, step: CompiledStep, shown: Visible[]): string[] | undefined {
    if (template !== "suppose" || step.supposed === undefined) return undefined;
    const want = JSON.parse(step.supposed) as unknown[], rel = chipOf(want), ports = RELATIONS[rel]?.ports;
    if (!ports) return undefined;
    const goal = JSON.stringify(normSupposed(want));
    const fits = ports.map((t) => shown.filter((c) => fitsPort(t, c.value)));
    const pick = (i: number, acc: Visible[]): string[] | undefined => {
      if (i === ports.length) return JSON.stringify(supposedBy(rel, acc.map((c) => c.value))) === goal ? acc.map((c) => c.id) : undefined;
      for (const c of fits[i]) { const got = pick(i + 1, [...acc, c]); if (got) return got; }
      return undefined;
    };
    return pick(0, []);
  },
  givenCarrier(_layoutId: string, _name: string, value: unknown): string {
    return carrierOf(value);
  },
  face(carrier: string, value: unknown): string | undefined {
    if (carrier === "proposition-card") return CARDS[String(value)];
    if (carrier === "point" || carrier === "line" || carrier === "circle") return figure(carrier, value);
    if (carrier === "tool-card") return toolSaid(String(value));
    if (carrier === "relation-chip") return RELATIONS[String(value)]?.words;
    if (typeof value === "string" && /^(join|produce|circle):/.test(value)) return toolSaid(value);
    if (isPlace(value)) return "the place shown on the figure";
    if (carrier === "option-chip") {
      const v = String(value);
      return METHODS[v] ?? OPTION[v] ?? (CARDS[v] ? `by ${CARDS[v].split(":")[0]}` : undefined);
    }
    if (carrier === "fact-card") {
      if (isFact(value)) return sentence(value);
      if (Array.isArray(value) && value.every(isFact)) return value.map(sentence).join("; and ");
      if (isObj(value) && Array.isArray(value.facts)) return (value.facts as unknown[]).map(sentence).join("; and ");
    }
    return undefined;
  },
  productCarrier(template: string, step: CompiledStep): string {
    return PRODUCT[template] ?? carrierOf(JSON.parse(step.result));
  },
};
