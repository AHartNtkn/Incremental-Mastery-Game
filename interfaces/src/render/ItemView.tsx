// The renderer of compiled items: every published template drawn from the subject's record, the same
// for the dev viewer and the game. Nothing here is subject content. What it draws comes from three
// stored sources:
//   - the item's display (Item.display): every visible carrier, with its published carrier template;
//   - the record's pick and drop laws (translation.json conventions.laws, copied into items.json by
//     the interfaces stage): what a commit picks and where it drops, per template (note 69 §5);
//   - the session's acts: what the item takes (accepts) and, for a law that binds one carrier, the
//     offers that say which places a step can fill now.
// A drag picks carriers (a selected group, for a law that binds ports; one card for a law that binds
// one) and drops them on a target the law names: an option chip, a detent of the number board, an
// empty product place. A field template has no drop: the pick binds its ports, and the response is
// constructed in the field. For a law that binds ports, the commit is the act of the target's step type on the picked
// group with the target's response, whatever the group (theory/69 §4 rule 1): the item takes every
// legal group, right or wrong, and the verdict is its own. Each such target names one step type: a
// type's own row of chips, its own board, and its own field where two or more step types of the item
// share a field template (each captioned with the type's words, instrument.names). For a law that binds
// one carrier, the commit is the offer whose drop target is the place a step fills. The renderer never
// colours or filters targets by correctness, and it shows a product only once committed (§7.18 rule 7(c)).
//
// Where the record has a law that drops among the operands (Book I's cite, TRANSLATE.md §1 "Selecting
// an operand group"), or a law whose pick is ordered (pick.order "ordered": grade 4's `ports` law, note
// 104, decision 2026-11-30 "Grade 4's ports pick is ordered"), the pick is an ordered group: a click appends a carrier, a carrier may be in it
// twice, and the group is shown as a strip whose entries a click removes. A card of the palette is
// dropped on the strip (or clicked) to cite it on the group; a tool-card of the tool tray likewise
// applies its gesture to the group's points (the response "<tool>:A>B", TRANSLATE.md §5); the group is
// dragged onto an option chip. The point-maker of a place-on law is dropped on the figure and snaps to
// the nearest place the step offers within the hit target, a crossing of two drawn objects first.
// The figure's points, lines and circles are drawn from their values (TRANSLATE.md §5): a point at
// `at` (y up, in the frame of the points visible now, TRANSLATE.md §1), a segment between its named
// points, a ray from its first point through its second to the frame's edge, a circle by centre and
// a point on it. A carrier shows the subject's words for its value where the kit gives them (face).
//
// A supposition (note 51; Book I's TRANSLATE.md §1 "The supposition") is argued in a figure of its own: while
// its argument runs (Item.supposing), the display is that figure and what the argument carries in, so the
// figure is drawn from it as any figure is, framed apart from the problem's (dashed, on a tinted ground,
// captioned "As supposed"), and the fact supposed stands above the cards under "Suppose", where it is picked
// like any card. When the argument reaches its contradiction the problem's figure returns, and each
// supposition argued out (Item.concluded) shows its negation with that contradiction beneath it as its reason.
import "./ItemView.css";
import { useEffect, useMemo, useRef, useState, type PointerEvent as RPointerEvent, type ReactElement } from "react";
import { bindingKey } from "../engine/bindings";
import type { Session } from "../engine/session";
import { givenRows, type Carrier, type ChartCell, type ChartLayout, type Move } from "../engine/types";

export type Law = { pick: { binds: "ports" | "one"; order?: "ordered"; state: string }; drop: null | { on: string; among: string } };
/** `fields`: each field template's parse, from the record's conventions.field_templates. */
/** `boards`: each number-board type's detents, its certified results R_T (note 78 rule 5); `fields`:
 *  each field template's parse; `places`: the chart's place labels, lowest place first (note 79 §3),
 *  all from the record's conventions. */
export type Instrument = { laws: Record<string, Law>; boards: Record<string, number[]>; fields?: Record<string, { parse: string; tiles?: string[]; signs?: string[] }>; places?: string[]; names?: Record<string, string> };

const canon = (v: unknown) => JSON.stringify(v);
/** A carrier's value as the move language writes it: canonical JSON. A whole given's display value
 *  is already canonical JSON (compile.ts); every other value is plain. */
function canonOf(c: Carrier): string {
  if (c.origin.startsWith("given:") && !c.origin.includes("#") && typeof c.value === "string") return c.value;
  return canon(c.value);
}
/** How a value is shown on its carrier or a target. */
function label(v: unknown): string {
  if (typeof v === "string") { try { return label(JSON.parse(v)); } catch { return v; } }
  if (typeof v === "boolean") return v ? "yes" : "no";
  if (Array.isArray(v)) return v.map(label).join(", ");
  if (v && typeof v === "object") return "text" in (v as object) ? String((v as { text: unknown }).text) : "figure";
  return String(v ?? "");
}
/** A carrier's words as the page writes them: one line of text as it is; several lines (a list, such as a price
 *  list or a chart of votes) one under another, the first its title, and a line whose cells are separated by
 *  tabs a row of a table, its cells in aligned columns. */
function lined(text: string): ReactElement | string {
  const lines = text.split("\n");
  if (lines.length < 2) return text;
  const [title, ...rows] = lines;
  return <span className="lines"><span className="title">{title}</span>
    <span className="table">{rows.flatMap((r, i) => r.split("\t").map((cell, j) => <span key={`${i}.${j}`} className={j ? "cell num" : "cell"}>{cell}</span>))}</span></span>;
}
/** Is the pick an ordered group: a law drops among the operands, or a law's pick is ordered (note 104)? */
export const orderedPick = (laws: Record<string, Law>) => Object.values(laws).some((l) => l.drop?.among === "operands" || l.pick.order === "ordered");
const sameSet = (a: string[], b: string[]) => a.length === b.length && [...a].sort().join("\n") === [...b].sort().join("\n");
const sameSeq = (a: string[], b: string[]) => a.length === b.length && a.every((x, i) => x === b[i]);
const parsed = (v: unknown): unknown => { if (typeof v !== "string") return v; try { return JSON.parse(v); } catch { return v; } };
/** A carrier the figure draws, by its published template (TRANSLATE.md §5). */
const FIGURE = new Set(["point", "line", "circle"]);
type Xy = [number, number];
const isPt = (v: unknown): v is { pt: string; at: Xy } => !!v && typeof v === "object" && "pt" in v && "at" in v;
/** A carrier dragged alone, whatever the group holds: a digit tile, a palette card. */
const solo = (id: string) => id.startsWith("tile:") || id.startsWith("card:") || id.startsWith("maker:");
/** A palette or tool card's id: its template and its value. */
const cardId = (t: string, r: string) => `card:${t}|${r}`;
const cardOf = (id: string) => { const k = id.indexOf("|"); return { t: id.slice(5, k), r: id.slice(k + 1) }; };
/** The figure's drawn objects in figure pixels, for drawing and for the place-on snap. */
type Shape = { c: Carrier; seg?: [Xy, Xy]; ray?: [Xy, Xy, Xy]; circle?: [Xy, number] };
function shapesOf(figure: Carrier[], at: (p: Xy) => Xy, height: number): { pts: Map<string, Xy>; shapes: Shape[] } {
  const pts = new Map<string, Xy>();
  for (const c of figure) { const v = parsed(c.value); if (isPt(v)) pts.set(v.pt, at(v.at)); }
  const shapes: Shape[] = [];
  for (const c of figure) {
    const v = parsed(c.value) as Record<string, unknown>;
    if (typeof v?.seg === "string") {
      const [a, b] = [pts.get(v.seg[0]), pts.get(v.seg.slice(1))];
      if (a && b) shapes.push({ c, seg: [a, b] });
    } else if (Array.isArray(v?.ray)) { // the first point through the second, produced to the frame's edge
      const [a, b] = [pts.get(String(v.ray[0])), pts.get(String(v.ray[1]))];
      if (!a || !b) continue;
      const [dx, dy] = [b[0] - a[0], b[1] - a[1]];
      const ts = [dx > 0 ? (FRAME - b[0]) / dx : dx < 0 ? -b[0] / dx : Infinity, dy > 0 ? (height - b[1]) / dy : dy < 0 ? -b[1] / dy : Infinity];
      const t = Math.max(0, Math.min(...ts));
      shapes.push({ c, ray: [a, b, [b[0] + t * dx, b[1] + t * dy]] });
    } else if (Array.isArray(v?.circle)) {
      const [o, q] = [pts.get(String(v.circle[0])), pts.get(String(v.circle[1]))];
      if (o && q) shapes.push({ c, circle: [o, Math.hypot(q[0] - o[0], q[1] - o[1])] });
    }
  }
  return { pts, shapes };
}
/** A point's distance from a drawn object, in figure pixels. */
function distTo(p: Xy, s: Shape): number {
  if (s.circle) return Math.abs(Math.hypot(p[0] - s.circle[0][0], p[1] - s.circle[0][1]) - s.circle[1]);
  const [a, b] = s.seg ?? [s.ray![0], s.ray![2]];
  const [dx, dy] = [b[0] - a[0], b[1] - a[1]], l2 = dx * dx + dy * dy || 1;
  const t = Math.max(0, Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l2));
  return Math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy);
}
const FRAME = 640, MARGIN = 44; // the figure region and the minimum hit target (the record's canvas)

type Props<S> = {
  session: Session<S>;
  instrument: Instrument;
  commit: (m: Move) => void;
  disabled?: boolean;
};

export function ItemView<S>({ session, instrument, commit, disabled }: Props<S>) {
  const cat = session.catalog, s = session.state;
  const display = session.item.display?.(s) ?? [];
  const offers = disabled || session.submitted ? [] : session.offers();
  const [picked, setPicked] = useState<string[]>([]);
  // the record's operand group is ordered and may repeat a carrier where a law drops among it, or where
  // a law's pick is ordered (the commit then matches the step's inputs in port order)
  const ordered = orderedPick(instrument.laws);
  const face = (template: string, v: unknown) => session.item.face?.(template, parsed(v)) ?? label(v);
  const [note, setNote] = useState<string>();
  const [drag, setDrag] = useState<{ x: number; y: number; ids: string[] }>();
  const [boxText, setBoxes] = useState<Record<string, string>>({});
  const press = useRef<{ x: number; y: number; id: string; moved: boolean } | undefined>(undefined);
  useEffect(() => { setPicked([]); setNote(undefined); setBoxes({}); }, [s]);

  // what the offers need drawn: per template, its law and the offers made with it
  const byTemplate = useMemo(() => {
    const m = new Map<string, Move[]>();
    for (const o of offers) { const t = cat.spec(o.kind).template ?? ""; m.set(t, [...(m.get(t) ?? []), o]); }
    return m;
  }, [offers, cat]);
  const lawOf = (t: string): Law | undefined => instrument.laws[t];
  // The instrument is drawn whole for the whole item: every template its step types use, whether or
  // not a step of it can be taken now, so the targets on screen never say what comes next. A
  // vocabulary's options are the step types' options, read once from the worked example's states.
  // A step type whose steps all offer the same options has a vocabulary of its own (grade 4's signs,
  // "the type's vocabulary"), drawn from the start; one whose steps offer different options poses
  // each step's own (Book I's figure cases, "the option-chips of the step"), drawn only while that
  // step is offered, since its options may name points the worked solution has not yet made.
  const item = session.item;
  const { templates, vocab, perStep } = useMemo(() => {
    // every component of the item is drawn from the start, whatever step comes next; a choice's chips are its
    // step type's options (MoveSpec.vocabulary), the same on every problem of the skill
    const specs = cat.visible(item.palette);
    const v = new Map<string, Set<string>>();
    for (const sp of specs) if (sp.template && sp.vocabulary?.length) {
      const k = lawOf(sp.template)?.drop?.among === "vocabulary" ? `${sp.template} ${sp.kind}` : sp.template;
      v.set(k, new Set([...(v.get(k) ?? []), ...sp.vocabulary]));
    }
    return { templates: [...new Set(specs.map((sp) => sp.template).filter((t): t is string => !!t))].sort(), vocab: v, perStep: new Set<string>() };
  }, [item, cat]);
  const operands = (m: Move) => cat.spec(m.kind).operands?.(s, m) ?? [];

  /** The move a pick and a response make with a template, if the item takes it. */
  function act(template: string, pick: string[], response: string, place?: string, kind?: string): Move | undefined {
    const law = lawOf(template);
    if (law?.pick.binds === "ports" && place === undefined) {
      // the act of the target's step type on the picked group (theory/69 §4 rule 1)
      if (disabled || session.submitted || session.closed || !pick.length) return undefined;
      const kinds = kind !== undefined ? [kind] : cat.visible(item.palette).filter((sp) => sp.template === template).map((sp) => sp.kind);
      if (kinds.length !== 1) return undefined; // a target that names no one step type is drawn per type (fieldKinds)
      const m: Move = { kind: kinds[0], args: [bindingKey(pick, law.pick.order === "ordered"), response] };
      return cat.spec(m.kind).accepts(s, m) ? m : undefined;
    }
    const same = (byTemplate.get(template) ?? []).filter((o) => (kind === undefined || o.kind === kind) && (place !== undefined ? String(o.args[0]) === place : law?.pick.binds === "one" && law.drop?.among !== "operands" ? true : (ordered ? sameSeq : sameSet)(operands(o), pick)));
    const exact = same.find((o) => o.args[1] === response);
    if (exact) return exact;
    // a response of the template's language the offers do not list (a detent, a value built in a field)
    const any = same[0];
    if (any && cat.spec(any.kind).accepts(s, { kind: any.kind, args: [any.args[0], response] })) return { kind: any.kind, args: [any.args[0], response] };
    return undefined;
  }
  function tryCommit(m: Move | undefined, why: string) {
    if (!m) { setNote(why); return; }
    setNote(undefined); setPicked([]); commit(m);
  }
  function drop(target: HTMLElement | SVGElement, ids: string[], pressed?: string, xy?: Xy) {
    const cell = target.dataset.cell;
    if (cell !== undefined) {
      // a chart cell is the reserved place of one product (theory/79 §2): the offer whose step goes
      // there, with the response the pick gives (a tile's value, or the one card dragged in)
      if (ids.length !== 1) return setNote("Drag one tile or card into a cell.");
      const tile = ids[0].startsWith("tile:") ? ids[0].slice(5) : undefined;
      const card = display.find((c) => c.id === ids[0]);
      for (const [t, os] of byTemplate) {
        const law = lawOf(t);
        if (!law?.drop || (tile !== undefined) !== (law.drop.on === "chart-cell")) continue;
        const o = os.find((x) => item.cellOf?.(String(x.args[0])) === cell);
        if (o) return tryCommit(act(t, ids, tile ?? (card ? canonOf(card) : ""), String(o.args[0])), "That does not go there.");
      }
      // a tile dropped on a cell no step reserves, with the carriers it is made from picked first: the act on
      // them (compile.ts freeOne), its product kept off the chart; the step types of tiles in turn
      if (tile !== undefined && picked.length && !disabled && !session.submitted && !session.closed) {
        // the step type the cell's row holds where the stored solution writes that row; any other next
        const rowOf = (c?: string) => item.layout?.chart?.cells.find((x) => x.id === c)?.row;
        const here = new Set(item.script.filter((st) => rowOf(item.cellOf?.(String(st.move.args[0]))) === rowOf(cell)).map((st) => st.move.kind));
        const specs = cat.visible(item.palette).sort((a, b) => Number(here.has(b.kind)) - Number(here.has(a.kind)));
        for (const sp of specs) {
          if (lawOf(sp.template ?? "")?.drop?.on !== "chart-cell") continue;
          const m: Move = { kind: sp.kind, args: [bindingKey(picked, true), tile] };
          if (sp.accepts(s, m)) return tryCommit(m, "That does not go there.");
        }
      }
      return setNote(picked.length ? "Nothing happened: no step takes those pieces and that tile." : "Nothing happened: no step writes that cell now. Pick the pieces it is made from first.");
    }
    const t = target.dataset.template!, r = target.dataset.response, place = target.dataset.place, kind = target.dataset.kind;
    if (target.dataset.strip !== undefined) {
      // a card dropped on the operand group: a palette card cites itself on the group, in the group's
      // order; a tool-card's response is the tool and the group's points, in order
      if (ids.length !== 1 || !ids[0].startsWith("card:")) return setNote("Drop one card on the group.");
      const { t: ct, r: cr } = cardOf(ids[0]);
      const tool = lawOf(ct)?.pick.state === "tools";
      const names = picked.map((id) => { const c = display.find((x) => x.id === id); return c ? figureName(c) ?? "" : ""; });
      return tryCommit(act(ct, picked, tool ? `${cr}:${names.join(">")}` : cr), tool ? "Nothing happened: that tool does nothing to that group." : "Nothing happened: that card does not apply to that group.");
    }
    if (target.dataset.places !== undefined) {
      // the point-maker dropped on the figure: the nearest place an offer of the template names within
      // the hit target, a crossing of two drawn objects before any other
      if (ids.length !== 1 || !ids[0].startsWith("maker:") || !xy || !frame) return setNote("Drop the point-maker on the figure.");
      const pt = ids[0].slice(6);
      const box = target.getBoundingClientRect(), scale = FRAME / box.width;
      const p: Xy = [(xy[0] - box.left) * scale, (xy[1] - box.top) * scale];
      const { shapes } = shapesOf(figure, frame.at, frame.h);
      const near = [...new Set((byTemplate.get(pt) ?? []).map((o) => String(o.args[1])))].map((r) => {
        const v = parsed(r);
        const q = Array.isArray(v) && v.length === 2 ? frame.at(v as Xy) : undefined;
        return q && { r, d: Math.hypot(q[0] - p[0], q[1] - p[1]), crossing: shapes.filter((sh) => distTo(q, sh) < 1).length >= 2 };
      }).filter((x): x is { r: string; d: number; crossing: boolean } => !!x && x.d <= MARGIN / 2)
        .sort((a, b) => Number(b.crossing) - Number(a.crossing) || a.d - b.d);
      if (!near.length) return setNote("Nothing happened: no point can be put there.");
      return tryCommit(act(pt, [], near[0].r), "Nothing happened: no point can be put there.");
    }
    if (place !== undefined) {
      const card = display.find((c) => c.id === ids[0]);
      if (!card || ids.length !== 1) return setNote("Drag one card into a place.");
      return tryCommit(act(t, ids, canonOf(card), place), "That card does not go there.");
    }
    tryCommit(act(t, ids, r!, undefined, kind), ids.length ? "Nothing happened: no step takes those cards there." : "Pick the cards first.");
  }

  /** What a drag carries: a tile or card alone; the group, dragged by its strip or by a member; else
   *  the group with the pressed carrier added (a law that binds one carrier reads only the pressed). */
  const carried = (id: string) => (id === "group:" ? picked : solo(id) ? [id] : picked.includes(id) ? picked : [...picked, id]);
  const pressOn = (id: string) => (e: RPointerEvent) => { if (!disabled) { e.preventDefault(); press.current = { x: e.clientX, y: e.clientY, id, moved: false }; } };
  // pointer handling: a press without movement toggles a carrier in the pick; a press that moves drags
  // the pick (with the pressed carrier) and drops it on the target under the pointer at release
  useEffect(() => {
    const move = (e: PointerEvent) => {
      const p = press.current;
      if (!p) return;
      if (!p.moved && Math.hypot(e.clientX - p.x, e.clientY - p.y) > 6) {
        p.moved = true;
        setDrag({ x: e.clientX, y: e.clientY, ids: carried(p.id) });
      } else if (p.moved) setDrag((d) => d && { ...d, x: e.clientX, y: e.clientY });
    };
    const up = (e: PointerEvent) => {
      const p = press.current;
      press.current = undefined;
      if (!p) return;
      if (!p.moved) {
        if (p.id === "group:") return;
        if (ordered && p.id.startsWith("card:")) { const strip = document.querySelector<HTMLElement>("[data-strip]"); if (strip) drop(strip, [p.id]); return; }
        if (p.id.startsWith("maker:")) return;
        if (ordered && !solo(p.id)) { setPicked((xs) => [...xs, p.id]); return; }
        setPicked((xs) => (xs.includes(p.id) ? xs.filter((x) => x !== p.id) : [...xs, p.id]));
        return;
      }
      const ids = carried(p.id);
      setDrag(undefined);
      const el = (document.elementFromPoint(e.clientX, e.clientY) as Element | null)?.closest("[data-template],[data-cell],[data-strip],[data-places]") as HTMLElement | SVGElement | null;
      if (el) drop(el, ids, p.id, [e.clientX, e.clientY]); else if (!ordered) setPicked(ids);
    };
    window.addEventListener("pointermove", move);
    window.addEventListener("pointerup", up);
    return () => { window.removeEventListener("pointermove", move); window.removeEventListener("pointerup", up); };
  });

  const carrier = (c: Carrier, text?: string) => (
    <button key={c.id} type="button" className={`carrier c-${c.template}${picked.includes(c.id) ? " on" : ""}`} onPointerDown={pressOn(c.id)}>
      {lined(text ?? face(c.template, c.value))}
    </button>
  );
  const isPart = (c: Carrier) => /#\d+$/.test(c.id);
  const givens = display.filter((c) => c.origin.startsWith("given:") && !isPart(c) && !FIGURE.has(c.template));
  // the signs of the relation vocabulary, by which a product is known to be a relation
  const relSigns = new Set(Object.values(instrument.fields ?? {}).flatMap((f) => f.signs ?? []));
  /** A given or product laid out with its parts: each member a step reads is its own carrier, in place. */
  const laidOut = (g: Carrier) => {
    const parts = display.filter((c) => c.id.startsWith(`${g.id}#`));
    if (!parts.length) return carrier(g);
    let whole: unknown;
    try { whole = JSON.parse(String(g.value)); } catch { whole = g.value; }
    const members: unknown[] = Array.isArray(whole) ? whole : String(whole).split("");
    // a relation (a sign of the relation vocabulary, then its quantities) is written as it reads: the unknown is
    // the sign applied to the quantities, each quantity its own carrier
    if (Array.isArray(whole) && relSigns.has(members[0] as string)) {
      const sign = String(members[0]);
      // each quantity is written as the editor wrote it while it was built, a whole number with its thousands
      // separated by commas as the page writes them (RelationEditor)
      const written = (v: unknown) => (typeof v === "number" && Number.isInteger(v) ? v.toLocaleString("en-US") : undefined);
      const qs = members.slice(1).map((v, i) => { const c = parts.find((x) => x.id === `${g.id}#${i + 1}`); return c ? carrier(c, written(v)) : <span key={i} className="static">{written(v) ?? face(g.template, v)}</span>; });
      // where the page has more than one clause, the relation is written beside the clause it was read from,
      // so each unknown is known by the sentence that asks it
      const from = g.reads?.length ? display.find((c) => c.id === g.reads![0] && c.template === "phrase-card") : undefined;
      const source = from && givens.filter((c) => c.template === "phrase-card").length > 1 ? from : undefined;
      return <div key={g.id} className={`parts relation${source ? " sourced" : ""}`} aria-label="relation">
        {source && <span className="source">{face(source.template, source.value)}</span>}<span className="unknown">? =</span>
        {sign === ROOT_SIGN ? <><span className="sign">{sign}</span>{qs}</> : qs.flatMap((q, i) => (i ? [<span key={`s${i}`} className="sign">{sign}</span>, q] : [q]))}</div>;
    }
    return <div key={g.id} className="parts">{members.map((v, i) => {
      const c = parts.find((x) => x.id === `${g.id}#${i}`);
      return c ? carrier(c) : <span key={i} className="static">{face(g.template, v)}</span>;
    })}</div>;
  };
  // a supposition being argued, and those argued out here (each its negation with the contradiction reached)
  const supposing = item.supposing?.(s);
  const concluded = item.concluded?.(s) ?? [];
  const apart = new Set([...(supposing ? [supposing.carrier] : []), ...concluded.flatMap((x) => [x.carrier, x.by])]);
  const products = display.filter((c) => c.origin.startsWith("product:") && !c.at && !isPart(c) && !FIGURE.has(c.template) && !apart.has(c.id));
  const figure = display.filter((c) => FIGURE.has(c.template));
  // the frame (TRANSLATE.md §1 "The frame", tool review 2 R2-1): the box of the points visible now,
  // widened on each side by a quarter of its larger extent and fitted to the square figure region,
  // so it never reads a point the worked solutions draw later; with no point, the unit square about
  // the origin; with every point at one spot, the unit square about it
  const frame = useMemo(() => {
    if (!figure.length) return undefined;
    const pts = figure.map((c) => parsed(c.value)).filter(isPt).map((v) => v.at);
    const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
    let [x0, x1, y0, y1] = pts.length ? [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)] : [-0.5, 0.5, -0.5, 0.5];
    const ext = Math.max(x1 - x0, y1 - y0);
    if (ext > 0) { x0 -= ext / 4; x1 += ext / 4; y0 -= ext / 4; y1 += ext / 4; }
    else if (pts.length) { [x0, x1, y0, y1] = [x0 - 0.5, x1 + 0.5, y0 - 0.5, y1 + 0.5]; }
    const side = Math.max(x1 - x0, y1 - y0), k = FRAME / side;
    const [cx, cy] = [(x0 + x1) / 2, (y0 + y1) / 2];
    return { h: FRAME, at: (p: Xy): Xy => [FRAME / 2 + (p[0] - cx) * k, FRAME / 2 - (p[1] - cy) * k] };
  }, [figure.map((c) => c.id).join("\n")]); // eslint-disable-line react-hooks/exhaustive-deps -- the visible points
  const chart = item.layout?.chart;
  // a field that writes a number into the chart, digit by place, is built in the chart's next free row
  const rowField = chart ? templates.find((t) => !lawOf(t)?.drop && instrument.fields?.[t]?.parse === CHART_PARSE) : undefined;

  const targets = templates.map((t): [string, ReactElement | ReactElement[] | null] => [t, target(t)]);
  function target(t: string): ReactElement | ReactElement[] | null {
    const law = lawOf(t);
    if (!law) return <p key={t} className="msg bad">No pick and drop law for template {t} in the record.</p>;
    if (!law.drop && chart && instrument.fields?.[t]?.parse === CHART_PARSE) return null; // built in the chart's own row
    if (!law.drop) {
      const parse = instrument.fields?.[t]?.parse ?? "string";
      const boxes = boxesOf(parse);
      // one field per step type where the item's step types share the template, so the act names its
      // type (theory/69 §4; §7.18 rule 7(a)); one field otherwise
      const kinds = cat.visible(item.palette).filter((sp) => sp.template === t).map((sp) => sp.kind).sort();
      const per = law.pick.binds === "ports" && kinds.length > 1 ? kinds : [undefined];
      return per.map((k) => {
        const at = k === undefined ? t : `${t}:${k}`;
        const name = k === undefined ? undefined : instrument.names?.[k];
        if (parse === ROLE_LIST) {
          // a relation: its sign chosen from the relation vocabulary, its quantities in boxes built from digits
          const built = parseRelation(boxText[at]);
          const go = () => {
            if (built.qs.some((q) => q === "")) return setNote("Fill every box, or take the empty one away.");
            tryCommit(act(t, picked, relationResponse(built), undefined, k), picked.length ? "Nothing happened: no step takes those cards with that." : "Pick the cards first.");
          };
          return (
            <div key={at} className={`field f-${t}`} data-template={t} data-kind={k} role="group" aria-label={name ?? "relation"}>
              {name && <div className="caption">{name}</div>}
              <RelationEditor signs={instrument.fields?.[t]?.signs ?? []} value={built} disabled={disabled}
                onChange={(v) => setBoxes({ ...boxText, [at]: JSON.stringify(v) })}
                enter={<button type="button" className="enter" onClick={go} disabled={disabled}>Enter</button>} />
            </div>
          );
        }
        const val = (i: number) => boxText[`${at}#${i}`] ?? "";
        const go = () => tryCommit(act(t, picked, fieldResponse(parse, boxes.map((_, i) => val(i))), undefined, k), picked.length ? "Nothing happened: no step takes those cards with that." : "Pick the cards first.");
        return (
          <div key={at} className={`field f-${t}`} data-template={t} data-kind={k} role="group" aria-label={name}>
            {name && <div className="caption">{name}</div>}
            {boxes.map((b, i) => b.keys
              ? <span key={i} className="seg">{b.keys.map((w) => <button key={w} type="button" className={val(i) === w ? "on" : ""} onClick={() => setBoxes({ ...boxText, [`${at}#${i}`]: w })} disabled={disabled}>{w}</button>)}</span>
              : <TileBox key={i} label={`${name ?? t} ${b.label}`} tiles={tilesOf(parse, b, instrument.fields?.[t]?.tiles)} value={val(i)}
                  onChange={(v) => setBoxes({ ...boxText, [`${at}#${i}`]: v })} disabled={disabled} />)}
            <button type="button" onClick={go} disabled={disabled}>Enter</button>
          </div>
        );
      });
    }
    if (law.drop.among === "board") {
      // one board per step type, its detents the type's results at hundred-chart places (note 78 rule 5):
      // chart by hundreds, row by tens, column by ones; a place outside the results is left empty
      const kinds = cat.visible(item.palette).filter((sp) => sp.template === t).map((sp) => sp.kind).sort();
      return kinds.map((k) => {
        const vals = new Set(instrument.boards[k] ?? []);
        const charts = [...new Set([...vals].map((v) => Math.floor(v / 100)))].sort((a, b) => a - b);
        return (
          <div key={`${t}:${k}`} className="board" role="group" aria-label={instrument.names?.[k] ?? "number board"}>
            {instrument.names?.[k] && <div className="caption">{instrument.names[k]}</div>}
            {charts.map((c) => {
              const rows = [...vals].filter((v) => Math.floor(v / 100) === c).map((v) => Math.floor((v % 100) / 10));
              const [lo, hi] = [Math.min(...rows), Math.max(...rows)];
              return (
                <div key={c} className="hundred">
                  {Array.from({ length: (hi - lo + 1) * 10 }, (_, i) => {
                    const n = c * 100 + (lo + Math.floor(i / 10)) * 10 + (i % 10);
                    return vals.has(n)
                      ? <div key={n} className="detent" data-template={t} data-kind={k} data-response={canon(n)} onClick={(e) => picked.length && drop(e.currentTarget, picked)}>{n}</div>
                      : <div key={n} className="detent empty" />;
                  })}
                </div>
              );
            })}
          </div>
        );
      });
    }
    if (law.drop.among === "vocabulary") {
      // the options of the step types this template poses now: public, the same whichever is right
      // one row of chips per step type, so that a decision's options are never mixed with another's
      const kinds = cat.visible(item.palette).filter((sp) => sp.template === t).map((sp) => sp.kind).sort();
      return kinds.map((k) => {
        const rs = [...(perStep.has(`${t} ${k}`) ? new Set((byTemplate.get(t) ?? []).filter((o) => o.kind === k).map((o) => String(o.args[1]))) : vocab.get(`${t} ${k}`) ?? [])].sort();
        return rs.length ? (
          <div key={`${t}:${k}`} className="chips" role="group" aria-label={instrument.names?.[k]}>
            {instrument.names?.[k] && <div className="caption">{instrument.names[k]}</div>}
            {rs.map((r) => <div key={r} className="chip" data-template={t} data-kind={k} data-response={r} onClick={(e) => (ordered || picked.length) && drop(e.currentTarget, picked)}>{face("option-chip", r)}</div>)}
          </div>
        ) : null;
      }).filter((e): e is ReactElement => !!e);
    }
    if (law.drop.among === "operands") {
      // the palette, or the tool tray: the template's cards in the record's listed order, the same at
      // every step (the step types' listed responses; a tool's are "<tool>:A>B", one card per tool)
      const tool = law.pick.state === "tools";
      const cards = [...new Set([...(vocab.get(t) ?? [])].map((r) => (tool ? r.slice(0, r.indexOf(":")) : r)))];
      const kind = tool ? "tool-card" : "proposition-card";
      return (
        <div key={t} className={tool ? "palette tools" : "palette"} role="group" aria-label={tool ? "tools" : "palette"}>
          {cards.map((r) => <button key={r} type="button" data-card={r} className={`carrier c-${kind}`} onPointerDown={pressOn(cardId(t, r))}>{face(kind, r)}</button>)}
        </div>
      );
    }
    if (law.drop.among === "places") {
      // the tray's point-maker, never used up; its targets are the figure's places
      return (
        <div key={t} className="tray" role="group" aria-label="point tray">
          <button type="button" className="carrier c-point-maker" onPointerDown={pressOn(`maker:${t}`)}>● point</button>
        </div>
      );
    }
    if (law.drop.among === "take") {
      // one zone per step type: the picked carrier's value is taken as it is (its product is that value)
      const kinds = cat.visible(item.palette).filter((sp) => sp.template === t).map((sp) => sp.kind).sort();
      return kinds.map((k) => (
        <div key={`${t}:${k}`} className="take" data-template={t} data-kind={k} role="button" aria-label={instrument.names?.[k] ?? "take"}
          onClick={() => tryCommit(picked.length === 1 && item.valueOf ? act(t, picked, canon(item.valueOf(s, picked[0])), undefined, k) : undefined, "Pick one card to take.")}>
          {instrument.names?.[k] ?? "take"}
        </div>
      ));
    }
    if (chart && (law.drop.among === "empty-product" || law.drop.on === "chart-cell")) return null; // the chart's cells
    if (law.drop.among === "empty-product") {
      const places = [...new Set((byTemplate.get(t) ?? []).map((o) => String(o.args[0])))]; // an empty place shows only while it is empty
      return (
        <div key={t} className="places">
          {places.map((k) => <div key={k} className="place" data-template={t} data-place={k} onClick={(e) => picked.length && drop(e.currentTarget, picked)} />)}
        </div>
      );
    }
    return <p key={t} className="msg bad">Template {t}: drop among {law.drop.among} has no renderer yet.</p>;
  }
  // with a figure, the canvas is the record's: the figure, the group and the trays on the left, the
  // cards on the right (TRANSLATE.md §1 "the rest for cards and the palette")
  const onLeft = (t: string) => lawOf(t)?.pick.state === "tools" || lawOf(t)?.drop?.among === "places";
  // a point made with facts shows them as a fact-card too: the same carrier, picked from either place
  const pointFacts = figure.filter((c) => { const v = parsed(c.value) as { facts?: unknown }; return isPt(v) && Array.isArray(v.facts) && v.facts.length > 0; })
    .map((c) => ({ ...c, template: "fact-card" }));

  const placeT = templates.find((t) => lawOf(t)?.drop?.among === "places");
  const hasFigure = !!frame && !!figure.length;
  const strip = ordered && (
    <div className="strip" data-strip="" role="group" aria-label="operand group" onPointerDown={(e) => { if (e.target === e.currentTarget) pressOn("group:")(e); }}>
      {picked.length ? picked.map((id, i) => {
        const c = display.find((x) => x.id === id);
        return <button key={i} type="button" className="entry" title="remove" onClick={() => setPicked((xs) => xs.filter((_, j) => j !== i))}>{c ? face(c.template, figureName(c) ?? c.value) : id}</button>;
      }) : <span className="hint">Click the cards you use, in the order you use them; they gather here.</span>}
    </div>
  );
  // the digits a chart's number row is built from, kept under `key` (one row writer per chart), and the act
  // its Enter commits: the picked number with those digits
  const rowWriter = (key: string): RowWriter => ({
    value: (col) => boxText[`${key}#${col}`] ?? "",
    set: (col, v) => setBoxes((cur) => ({ ...cur, [`${key}#${col}`]: v })),
    enter: () => tryCommit(act(rowField!, picked, fieldResponse(CHART_PARSE, Array.from({ length: PLACES }, (_, k) => boxText[`${key}#${PLACES - 1 - k}`] ?? ""))),
      picked.length ? "Nothing happened: no step writes those cards with that." : "Pick the number first."),
  });
  // problems posed together (compile.ts together): each member's givens, chart and products in a panel
  // of their own, so which number belongs to which problem is never in doubt (ids end ~k, k from 1)
  const memberOfOrigin = (c: Carrier): number | undefined => { const m = /~(\d+)(?:[#@][^~]*)?$/.exec(c.origin); return m ? Number(m[1]) - 1 : undefined; };
  const grouped = givens.some((g) => memberOfOrigin(g) !== undefined);
  const members = grouped ? [...new Set([...givens, ...products].map(memberOfOrigin).filter((k): k is number => k !== undefined))].sort((a, b) => a - b) : [];
  const shared = grouped ? products.filter((c) => memberOfOrigin(c) === undefined) : products;
  const byId = (id: string) => display.find((c) => c.id === id);
  const supposed = supposing && byId(supposing.carrier);
  const cards = (
    <>
      {supposed && (
        <div className="supposition" role="group" aria-label="suppose">
          <div className="caption">Suppose{supposing!.depth > 1 ? ` (within ${supposing!.depth - 1} other${supposing!.depth > 2 ? "s" : ""})` : ""}</div>
          {carrier(supposed)}
        </div>
      )}
      {concluded.map(({ carrier: id, by }) => { const c = byId(id), b = byId(by); return c ? (
        <div key={id} className="concluded" role="group" aria-label="argued out">
          {carrier(c)}
          {b && <div className="reason">{carrier(b)}</div>}
        </div>
      ) : null; })}
      {!grouped && !!givens.length && <div className={givens.filter((g) => typeof g.value === "string" && /\s/.test(g.value)).length >= 2 ? "rack story" : "rack"}>
        {givens.map((g) => (
          <div key={g.id} className="given">
            {laidOut(g)}
          </div>
        ))}
      </div>}
      {grouped && (
        <div className="problems">
          {members.map((k) => {
            const own = chart?.cells.filter((c) => (c.member ?? 0) === k);
            const mine = products.filter((c) => memberOfOrigin(c) === k);
            return (
              <section key={k} className="problem" aria-label={`problem ${k + 1}`}>
                <div className="problem-no">{k + 1}</div>
                <div className="rack">{givens.filter((g) => memberOfOrigin(g) === k).map((g) => <div key={g.id} className="given">{laidOut(g)}</div>)}</div>
                {chart && own && own.length > 0 && <Chart chart={{ ...chart, cells: own }} member={`~${k + 1}`} places={instrument.places} display={display} carrier={carrier} onCell={(el) => picked.length && drop(el, picked)}
                  write={rowField && !disabled ? rowWriter(`${rowField}~${k + 1}`) : undefined} />}
                {!!mine.length && <div className="rack products">{mine.map(laidOut)}</div>}
              </section>
            );
          })}
        </div>
      )}
      {chart && !chart.cells.some((c) => c.member !== undefined) && <Chart chart={chart} places={instrument.places} write={rowField && !disabled ? rowWriter(rowField) : undefined}
        display={display} carrier={carrier} onCell={(el) => picked.length && drop(el, picked)} />}
      {chart && item.layout?.tray && templates.some((t) => lawOf(t)?.drop?.on === "chart-cell") && (
        <div className="tray" role="group" aria-label="digit tray">
          {item.layout.tray.map((v) => (
            <button key={v} type="button" className={`tile${picked.includes(`tile:${v}`) ? " on" : ""}`}
              onPointerDown={(e) => { if (!disabled) { e.preventDefault(); press.current = { x: e.clientX, y: e.clientY, id: `tile:${v}`, moved: false }; } }}>{label(v)}</button>
          ))}
        </div>
      )}
      {!!(shared.length + pointFacts.length) && <div className="rack products">{pointFacts.map((c) => carrier(c))}{shared.map(laidOut)}</div>}
      <div className="targets">{targets.filter(([t]) => !hasFigure || !onLeft(t)).map(([, e]) => e)}</div>
    </>
  );
  return (
    <div className={`item-view${hasFigure ? " canvas" : ""}`}>
      {hasFigure ? <>
        <div className="side">
          {supposing ? (
            <div className="supposed-figure">
              <Figure figure={figure} at={frame!.at} height={frame!.h} picked={picked} pressOn={pressOn} places={!!placeT} />
              <div className="caption">As supposed</div>
            </div>
          ) : <Figure figure={figure} at={frame!.at} height={frame!.h} picked={picked} pressOn={pressOn} places={!!placeT} />}
          {strip}
          <div className="targets">{targets.filter(([t]) => onLeft(t)).map(([, e]) => e)}</div>
          {note && <p className="msg bad">{note}</p>}
        </div>
        <div className="cards">{cards}</div>
      </> : <>
        {strip}
        {cards}
        {note && <p className="msg bad">{note}</p>}
      </>}
      {drag && <div className="drag-ghost" style={{ left: drag.x + 8, top: drag.y + 8 }}>{drag.ids.map((id) => {
        if (id.startsWith("tile:")) return label(id.slice(5));
        if (id.startsWith("card:")) { const { t, r } = cardOf(id); return face(lawOf(t)?.pick.state === "tools" ? "tool-card" : "proposition-card", r); }
        if (id.startsWith("maker:")) return "● point";
        const c = display.find((x) => x.id === id);
        return c ? face(c.template, figureName(c) ?? c.value) : "";
      }).join(" · ")}</div>}
    </div>
  );
}

/** A figure carrier's name as the strip shows it: a point's letter, a line's points, a circle's
 *  centre and point; undefined for any other carrier. */
function figureName(c: Carrier): string | undefined {
  const v = parsed(c.value) as Record<string, unknown> | undefined;
  if (!FIGURE.has(c.template) || !v || typeof v !== "object") return undefined;
  if (isPt(v)) return v.pt;
  if (typeof v.seg === "string") return v.seg;
  if (Array.isArray(v.ray)) return (v.ray as string[]).join("");
  if (Array.isArray(v.circle)) return `○${(v.circle as string[]).join("")}`;
  return undefined;
}

/** The figure (TRANSLATE.md §5), drawn from its carriers' values: lines and circles under the points,
 *  each a carrier a click appends to the group; with a point-to-point law, each point is a target. */
function Figure({ figure, at, height, picked, pressOn, places }: {
  figure: Carrier[]; at: (p: Xy) => Xy; height: number; picked: string[];
  pressOn: (id: string) => (e: RPointerEvent) => void; places: boolean;
}) {
  const { pts, shapes } = shapesOf(figure, at, height);
  const on = (c: Carrier) => (picked.includes(c.id) ? " on" : "");
  const draw = (s: Shape) => s.seg ? <line x1={s.seg[0][0]} y1={s.seg[0][1]} x2={s.seg[1][0]} y2={s.seg[1][1]} />
    : s.ray ? <line x1={s.ray[0][0]} y1={s.ray[0][1]} x2={s.ray[2][0]} y2={s.ray[2][1]} />
    : <circle cx={s.circle![0][0]} cy={s.circle![0][1]} r={s.circle![1]} fill="none" />;
  // a point's label goes in the direction of eight that is farthest from every drawn line at the point
  const segs: [Xy, Xy][] = shapes.flatMap((s) => (s.seg ? [s.seg] : s.ray ? [[s.ray[0], s.ray[2]] as [Xy, Xy]] : []));
  const awayFrom = (p: Xy, q: Xy): Xy => { const d = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1; return [(q[0] - p[0]) / d, (q[1] - p[1]) / d]; };
  const labelAt = (p: Xy): Xy => {
    const dirs: Xy[] = [];
    for (const [a, b] of segs) {
      const near = (q: Xy) => Math.hypot(q[0] - p[0], q[1] - p[1]) < 1;
      if (near(a)) dirs.push(awayFrom(p, b)); else if (near(b)) dirs.push(awayFrom(p, a));
      else { // through the point: both ways along it
        const [dx, dy] = [b[0] - a[0], b[1] - a[1]], l = Math.hypot(dx, dy) || 1;
        if (Math.abs((p[0] - a[0]) * dy - (p[1] - a[1]) * dx) / l < 1) dirs.push([dx / l, dy / l], [-dx / l, -dy / l]);
      }
    }
    for (const q of pts.values()) { const d = Math.hypot(q[0] - p[0], q[1] - p[1]); if (d >= 1 && d < 40) dirs.push(awayFrom(p, q)); } // a near point and its label
    let best: Xy = [0, -1], score = -Infinity;
    for (let i = 0; i < 8; i++) {
      const u: Xy = [Math.cos((i * Math.PI) / 4 - Math.PI / 2), Math.sin((i * Math.PI) / 4 - Math.PI / 2)];
      const sc = Math.min(Infinity, ...dirs.map((d) => -(u[0] * d[0] + u[1] * d[1])));
      if (sc > score + 1e-9) { score = sc; best = u; }
    }
    return [p[0] + 18 * best[0], p[1] + 18 * best[1]];
  };
  return (
    <svg className="figure" viewBox={`0 0 ${FRAME} ${height}`} width={FRAME} height={height} role="group" aria-label="figure" {...(places ? { "data-places": "" } : {})}>
      {shapes.map((s) => <g key={s.c.id} className={`fig-${s.c.template}${on(s.c)}`} onPointerDown={pressOn(s.c.id)}>{draw(s)}<g className="hit">{draw(s)}</g></g>)}
      {figure.filter((c) => c.template === "point").map((c) => {
        const v = parsed(c.value);
        if (!isPt(v)) return null;
        const [x, y] = pts.get(v.pt)!;
        const [lx, ly] = labelAt([x, y]);
        return (
          <g key={c.id} className={`fig-point${on(c)}`} onPointerDown={pressOn(c.id)}>
            <circle className="hit" cx={x} cy={y} r={MARGIN / 2} />
            <circle className="dot" cx={x} cy={y} r={4} />
            <text x={lx} y={ly} dominantBaseline="middle" textAnchor="middle">{v.pt}</text>
          </g>
        );
      })}
    </svg>
  );
}

/** The chart (theory/79 §2), drawn in full from the start: one column per place, highest on the left;
 *  the carry and regroup rows above the numbers written in, the working and answer rows below. Every
 *  cell is a drop target, and none is marked by whether a step can write it now (§7.18 rule 7c). */
type RowWriter = { value: (col: number) => string; set: (col: number, v: string) => void; enter: () => void };
function Chart({ chart, display, carrier, onCell, places, write, member = "" }: { places?: string[]; write?: RowWriter; member?: string; chart: ChartLayout; display: Carrier[]; carrier: (c: Carrier) => ReactElement; onCell: (el: HTMLElement) => void }) {
  const cols = Array.from({ length: chart.columns }, (_, k) => chart.columns - 1 - k);
  const rowsOf = (row: Exclude<ChartCell["row"], "given">) => Math.max(0, ...chart.cells.filter((c) => c.row === row).map((c) => c.index + 1));
  const at = (id: string) => display.find((c) => c.at === id);
  const cellRow = (row: Exclude<ChartCell["row"], "given">, index: number) => (
    <tr key={`${row}${index}`} className={`r-${row}`}>
      {cols.map((col) => {
        const c = chart.cells.find((x) => x.column === col && x.row === row && x.index === index);
        if (!c) return <td key={col} />;
        const here = at(c.id);
        return <td key={col} className="cell" data-cell={c.id} onClick={(e) => { if (e.target === e.currentTarget) onCell(e.currentTarget); }}>{here ? carrier(here) : null}</td>;
      })}
    </tr>
  );
  // a group's member's numbers written in are on its own rows (compile.ts atOf: row:<k>~<member>)
  const free = Array.from({ length: givenRows(chart) }, (_, k) => k).find((k) => !at(`row:${k}${member}`));
  const numberRow = (k: number) => {
    const here = at(`row:${k}${member}`);
    if (!here && write && k === free) {
      // the number is built from digit tiles, never typed (the project lead 2026-12-01: no text input): each tile is
      // the next lower place, so the number fills the row from the highest place the player starts at
      const shown = cols.map((col) => write.value(col));
      const top = shown.findIndex((d) => d !== "");
      const digits = top < 0 ? "" : shown.slice(top).join("");
      const setDigits = (ds: string) => { for (let col = 0; col < chart.columns; col++) write.set(col, ds[ds.length - 1 - col] ?? ""); };
      return (
        <tr key={`n${k}`} className="r-number r-write">
          {cols.map((col) => <td key={col} className="digit">{write.value(col)}</td>)}
          <td><TileBox label="number" tiles={DIGITS} value={digits} max={chart.columns} onChange={setDigits} hideValue />
            <button type="button" onClick={write.enter}>Enter</button></td>
        </tr>
      );
    }
    let digits: unknown[] = [];
    try { digits = here ? (JSON.parse(String(here.value)) as unknown[]) : []; } catch { digits = []; }
    const part = (col: number) => here && display.find((c) => c.id === `${here.id}#${col}`);
    return <tr key={`n${k}`} className="r-number">{cols.map((col) => { const c = part(col); return <td key={col} className="digit">{c ? carrier(c) : digits[col] === undefined ? "" : label(digits[col])}</td>; })}</tr>;
  };
  return (
    <table className="chart" aria-label="place-value chart">
      {places && <thead><tr>{cols.map((col) => <th key={col} scope="col">{places[col] ?? ""}</th>)}</tr></thead>}
      <tbody>
      {(["carry", "regroup"] as const).flatMap((r) => Array.from({ length: rowsOf(r) }, (_, i) => cellRow(r, i)))}
      {Array.from({ length: givenRows(chart) }, (_, k) => numberRow(k))}
      {(["working", "answer"] as const).flatMap((r) => Array.from({ length: rowsOf(r) }, (_, i) => cellRow(r, i)))}
    </tbody></table>
  );
}

const DIGITS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"];
/** The tiles a box is built from (the project lead 2026-12-01: no text input; every answer is placed, not typed):
 *  digits for a number, a point for a decimal, and for an equation or a list the signs and words the
 *  record's field language uses (compile_items.ts collects them from the subject's stored results). */
function tilesOf(parse: string, b: Box, extra?: string[]): string[] {
  if (parse === "decimal string") return [...DIGITS, "."];
  if (b.numeric) return DIGITS;
  return [...DIGITS, ...(extra ?? [])];
}
/** A box built by placing tiles: click a tile to put it at the end, click the box's last tile to take it back. */
function TileBox({ label: name, tiles, value, onChange, disabled, max, hideValue }: { label: string; tiles: string[]; value: string; onChange: (v: string) => void; disabled?: boolean; max?: number; hideValue?: boolean }) {
  const placed = splitTiles(value, tiles);
  return (
    <span className="tilebox" role="group" aria-label={name}>
      {!hideValue && <span className="built" aria-label={`${name}: ${value || "empty"}`}>
        {placed.length ? placed.map((x, i) => <button key={i} type="button" className="tile placed" disabled={disabled || i !== placed.length - 1} onClick={() => onChange(placed.slice(0, -1).join(""))}>{x === " " ? "␣" : x}</button>) : <span className="empty">{name}</span>}
      </span>}
      {hideValue && placed.length > 0 && <button type="button" className="tile placed" disabled={disabled} onClick={() => onChange(placed.slice(0, -1).join(""))} aria-label="take back the last digit">⌫</button>}
      <span className="tiles">{tiles.map((x) => <button key={x} type="button" className="tile" disabled={disabled || (max !== undefined && placed.length >= max)} onClick={() => onChange(value + x)}>{x === " " ? "␣" : x.trim() || x}</button>)}</span>
    </span>
  );
}
/** A built value back into its tiles, longest tile first (a sign tile carries its spaces). */
function splitTiles(v: string, tiles: string[]): string[] {
  const by = [...tiles].sort((a, b) => b.length - a.length), out: string[] = [];
  for (let i = 0; i < v.length;) { const t = by.find((x) => x && v.startsWith(x, i)) ?? v[i]; out.push(t); i += t.length; }
  return out;
}

const CHART_PARSE = "digits, lowest place first";
type Box = { label: string; numeric?: boolean; cell?: boolean; keys?: string[] };
const PLACES = 7; // the chart's places: a number field's longest numeral (the record's field languages)
/** The boxes a field's editor shows, by the record's parse of the field template. */
export function boxesOf(parse: string): Box[] {
  switch (parse) {
    case "integer": return [{ label: "number", numeric: true }];
    case "digits, lowest place first": return Array.from({ length: PLACES }, (_, k) => ({ label: `place ${PLACES - k}`, numeric: true, cell: true }));
    case "[n, d]": return [{ label: "numerator", numeric: true }, { label: "denominator", numeric: true }];
    case "[a, b]": return [{ label: "first", numeric: true }, { label: "second", numeric: true }];
    case "[n, unit]": return [{ label: "count", numeric: true }, { label: "unit", keys: ["tenths", "hundredths"] }];
    case "decimal string": return [{ label: "decimal", numeric: true }];
    default: return [{ label: parse }];
  }
}
/** What a field's boxes say, in the move language, by the field's parse. */
export function fieldResponse(parse: string, v: string[]): string {
  const int = (x: string) => (/^\d+$/.test(x.trim()) ? Number(x.trim()) : x.trim());
  switch (parse) {
    case "integer": return fieldValue(v[0]);
    case "digits, lowest place first": { // boxes are highest place first; empty high places are not written
      const ds = v.map((x) => x.trim());
      const first = ds.findIndex((x) => x !== "");
      return canon(first < 0 ? [] : ds.slice(first).reverse().map(int));
    }
    case "[n, d]": case "[a, b]": case "[n, unit]": return canon(v.map(int));
    case "decimal string": case "equation string": case "string": return canon(v[0].trim());
    default: return fieldValue(v[0]); // the role list, the list of parts: written as JSON
  }
}

/** A field's string as the move language writes it: a number as a number, anything else as JSON text. */
export function fieldValue(text: string): string {
  const t = text.trim();
  if (/^-?\d+$/.test(t)) return canon(Number(t));
  try { return canon(JSON.parse(t)); } catch { return canon(t); }
}

const ROLE_LIST = "the role list";
const ROOT_SIGN = "√";
/** A relation as its editor holds it: the sign chosen (none yet: ""), each quantity's digits, the box being built. */
export type Relation = { sign: string; qs: string[]; at: number };
const NEW_RELATION: Relation = { sign: "", qs: ["", ""], at: 0 };
function parseRelation(v: string | undefined): Relation {
  if (!v) return NEW_RELATION;
  try { return JSON.parse(v) as Relation; } catch { return NEW_RELATION; }
}
/** A relation in the move language: its sign, if one is chosen, then its quantities as numbers. */
export function relationResponse(r: Pick<Relation, "sign" | "qs">): string {
  return canon([...(r.sign ? [r.sign] : []), ...r.qs.map((q) => Number(q))]);
}
const MAX_QUANTITIES = 8;
/** The relation editor (the relation-field's language: one relation word and its quantities in role boxes):
 *  the signs of the relation vocabulary, every one offered whatever the problem; the relation as it reads,
 *  "? =" then the quantities with the sign between them (before the one quantity for a root); a box is
 *  chosen by clicking it and built from the digit keys below; a box can be added or taken away. */
function RelationEditor({ signs, value, onChange, disabled, enter }: { signs: string[]; value: Relation; onChange: (v: Relation) => void; disabled?: boolean; enter: ReactElement }) {
  const { sign, qs, at } = value;
  const set = (p: Partial<Relation>) => onChange({ ...value, ...p });
  const edit = (f: (q: string) => string) => set({ qs: qs.map((q, i) => (i === at ? f(q) : q)) });
  const box = (q: string, i: number) => (
    <button key={`q${i}`} type="button" className={`qbox${i === at ? " on" : ""}${q ? "" : " empty"}`} aria-label={`quantity ${i + 1}: ${q || "empty"}`}
      onClick={() => set({ at: i })} disabled={disabled}>{q ? Number(q).toLocaleString("en-US") : ""}</button>
  );
  // between two boxes: the sign chosen, or before a sign is chosen an empty place for it
  const between = (i: number) => (sign === ROOT_SIGN ? <span key={`s${i}`} className="comma">,</span>
    : sign ? <span key={`s${i}`} className="sign">{sign}</span> : <span key={`s${i}`} className="sign-slot" aria-label="no sign yet" />);
  return (
    <div className="relation-editor">
      <div className="signs" role="group" aria-label="operation">
        {signs.map((x) => <button key={x} type="button" className={`sign-key${sign === x ? " on" : ""}`} aria-pressed={sign === x}
          onClick={() => set({ sign: sign === x ? "" : x })} disabled={disabled}>{x}</button>)}
      </div>
      <div className="expr" aria-label="relation">
        <span className="unknown">? =</span>
        {sign === ROOT_SIGN && <span className="sign">{sign}</span>}
        {qs.flatMap((q, i) => (i ? [between(i), box(q, i)] : [box(q, i)]))}
        <span className="count">
          <button type="button" aria-label="add a box" onClick={() => set({ qs: [...qs, ""], at: qs.length })} disabled={disabled || qs.length >= MAX_QUANTITIES}>+ box</button>
          <button type="button" aria-label="take this box away" onClick={() => set({ qs: qs.filter((_, i) => i !== at), at: Math.max(0, Math.min(at, qs.length - 2)) })} disabled={disabled || qs.length <= 1}>− box</button>
        </span>
      </div>
      <div className="pad" role="group" aria-label="digits">
        {DIGITS.map((d) => <button key={d} type="button" className="tile" onClick={() => edit((q) => (q.length < PLACES ? (q === "0" ? d : q + d) : q))} disabled={disabled}>{d}</button>)}
        <button type="button" className="tile" aria-label="take back the last digit" onClick={() => edit((q) => q.slice(0, -1))} disabled={disabled}>⌫</button>
        {enter}
      </div>
    </div>
  );
}
