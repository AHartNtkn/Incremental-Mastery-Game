// The renderer of compiled items: every published template drawn from the subject's record, the same
// for the dev viewer and the game. Nothing here is subject content. What it draws comes from three
// stored sources:
//   - the item's display (Item.display): every visible carrier, with its published carrier template;
//   - the record's pick and drop laws (translation.json conventions.laws, copied into items.json by
//     the interfaces stage): what a commit picks and where it drops, per template (note 69 §5);
//   - the session's offers, which say only which (step, response) pairs the item can take.
// A drag picks carriers (a selected group, for a law that binds ports; one card for a law that binds
// one) and drops them on a target the law names: an option chip, a detent of the number board, an
// empty product place. A field template has no drop: the pick binds its ports, and the response is
// typed. The commit is the offer whose step's operands are exactly the picked carriers, with the
// response the target gives. The renderer never colours or filters targets by correctness, and it
// shows a product only once committed (§7.18 rule 7(c)).
//
// Where the record has a law that drops among the operands (Book I's cite, TRANSLATE.md §1 "Selecting
// an operand group"), the pick is an ordered group: a click appends a carrier, a carrier may be in it
// twice, and the group is shown as a strip whose entries a click removes. A card of the palette is
// dropped on the strip (or clicked) to cite it on the group; the group is dragged onto an option chip.
// The figure's points, lines and circles are drawn from their values (TRANSLATE.md §5): a point at
// `at` (y up, the frame fitted to every point the worked solution draws), a segment between its named
// points, a ray from its first point through its second to the frame's edge, a circle by centre and
// a point on it. A carrier shows the subject's words for its value where the kit gives them (face).
import { useEffect, useMemo, useRef, useState, type PointerEvent as RPointerEvent, type ReactElement } from "react";
import type { Session } from "../engine/session";
import { givenRows, type Carrier, type ChartCell, type ChartLayout, type Move } from "../engine/types";

export type Law = { pick: { binds: "ports" | "one"; state: "any" | "unplaced" }; drop: null | { on: string; among: string } };
/** `fields`: each field template's parse, from the record's conventions.field_templates. */
/** `boards`: each number-board type's detents, its certified results R_T (note 78 rule 5); `fields`:
 *  each field template's parse; `places`: the chart's place labels, lowest place first (note 79 §3),
 *  all from the record's conventions. */
export type Instrument = { laws: Record<string, Law>; boards: Record<string, number[]>; fields?: Record<string, { parse: string }>; places?: string[] };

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
const sameSet = (a: string[], b: string[]) => a.length === b.length && [...a].sort().join("\n") === [...b].sort().join("\n");
const sameSeq = (a: string[], b: string[]) => a.length === b.length && a.every((x, i) => x === b[i]);
const parsed = (v: unknown): unknown => { if (typeof v !== "string") return v; try { return JSON.parse(v); } catch { return v; } };
/** A carrier the figure draws, by its published template (TRANSLATE.md §5). */
const FIGURE = new Set(["point", "line", "circle"]);
type Xy = [number, number];
const isPt = (v: unknown): v is { pt: string; at: Xy } => !!v && typeof v === "object" && "pt" in v && "at" in v;
/** A carrier dragged alone, whatever the group holds: a digit tile, a palette card. */
const solo = (id: string) => id.startsWith("tile:") || id.startsWith("card:");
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
  // the record's operand group is ordered and may repeat a carrier where a law drops among it
  const ordered = Object.values(instrument.laws).some((l) => l.drop?.among === "operands");
  const face = (template: string, v: unknown) => session.item.face?.(template, parsed(v)) ?? label(v);
  const [note, setNote] = useState<string>();
  const [drag, setDrag] = useState<{ x: number; y: number; ids: string[] }>();
  const [typed, setTyped] = useState<Record<string, string>>({});
  const press = useRef<{ x: number; y: number; id: string; moved: boolean } | undefined>(undefined);
  useEffect(() => { setPicked([]); setNote(undefined); setTyped({}); }, [s]);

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
  const item = session.item;
  const { templates, vocab, final } = useMemo(() => {
    const ts = [...new Set(cat.visible(item.palette).map((sp) => sp.template ?? ""))].filter(Boolean).sort();
    const v = new Map<string, Set<string>>();
    let st = item.givens(0);
    for (const step of item.script) {
      for (const o of cat.visible(item.palette).flatMap((sp) => (["vocabulary", "operands"].includes(lawOf(sp.template ?? "")?.drop?.among ?? "") ? sp.offers(st) : [])))
        { // a vocabulary per step type (its decision's options); one palette per template
          const t = cat.spec(o.kind).template!, k = lawOf(t)?.drop?.among === "vocabulary" ? `${t} ${o.kind}` : t;
          v.set(k, (v.get(k) ?? new Set()).add(String(o.args[1])));
        }
      st = cat.spec(step.move.kind).apply(st, step.move).state;
    }
    return { templates: ts, vocab: v, final: st };
  }, [item, cat]);
  const operands = (m: Move) => cat.spec(m.kind).operands?.(s, m) ?? [];

  /** The move a pick and a response make with a template, if the item has that step. */
  function act(template: string, pick: string[], response: string, place?: string, kind?: string): Move | undefined {
    const law = lawOf(template);
    const same = (byTemplate.get(template) ?? []).filter((o) => (kind === undefined || o.kind === kind) && (place !== undefined ? String(o.args[0]) === place : law?.pick.binds === "one" && law.drop?.among !== "operands" ? true : (ordered ? sameSeq : sameSet)(operands(o), pick)));
    const exact = same.find((o) => o.args[1] === response);
    if (exact) return exact;
    // a response of the template's language the offers do not list (a detent, a typed value)
    const any = same[0];
    if (any && cat.spec(any.kind).accepts(s, { kind: any.kind, args: [any.args[0], response] })) return { kind: any.kind, args: [any.args[0], response] };
    return undefined;
  }
  function tryCommit(m: Move | undefined, why: string) {
    if (!m) { setNote(why); return; }
    setNote(undefined); setPicked([]); commit(m);
  }
  function drop(target: HTMLElement | SVGElement, ids: string[], pressed?: string) {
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
      return setNote("Nothing happened: no step writes that cell now.");
    }
    const t = target.dataset.template!, r = target.dataset.response, place = target.dataset.place, kind = target.dataset.kind;
    if (target.dataset.strip !== undefined) {
      // a palette card dropped on the operand group cites it on the group, in the group's order
      if (ids.length !== 1 || !ids[0].startsWith("card:")) return setNote("Drop one card of the palette on the group.");
      return tryCommit(act(t, picked, ids[0].slice(5)), "Nothing happened: that card does not apply to that group.");
    }
    if (target.dataset.point !== undefined) {
      // point to point: the pressed point, dropped on another (the response names the pair, pick first)
      const from = parsed(display.find((c) => c.id === pressed)?.value);
      if (!isPt(from)) return setNote("Drag a point onto another point.");
      if (from.pt === target.dataset.point) return setNote("Drop it on a different point.");
      return tryCommit(act(t, [pressed!], canon(`${from.pt}>${target.dataset.point}`), undefined, kind), "Nothing happened: no step joins those points that way.");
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
        if (ordered && !solo(p.id)) { setPicked((xs) => [...xs, p.id]); return; }
        setPicked((xs) => (xs.includes(p.id) ? xs.filter((x) => x !== p.id) : [...xs, p.id]));
        return;
      }
      const ids = carried(p.id);
      setDrag(undefined);
      const el = (document.elementFromPoint(e.clientX, e.clientY) as Element | null)?.closest("[data-template],[data-cell]") as HTMLElement | SVGElement | null;
      if (el) drop(el, ids, p.id); else if (!ordered) setPicked(ids);
    };
    window.addEventListener("pointermove", move);
    window.addEventListener("pointerup", up);
    return () => { window.removeEventListener("pointermove", move); window.removeEventListener("pointerup", up); };
  });

  const carrier = (c: Carrier) => (
    <button key={c.id} type="button" className={`carrier c-${c.template}${picked.includes(c.id) ? " on" : ""}`} onPointerDown={pressOn(c.id)}>
      {face(c.template, c.value)}
    </button>
  );
  const isPart = (c: Carrier) => /#\d+$/.test(c.id);
  const givens = display.filter((c) => c.origin.startsWith("given:") && !isPart(c) && !FIGURE.has(c.template));
  /** A given or product laid out with its parts: each member a step reads is its own carrier, in place. */
  const laidOut = (g: Carrier) => {
    const parts = display.filter((c) => c.id.startsWith(`${g.id}#`));
    if (!parts.length) return carrier(g);
    let whole: unknown;
    try { whole = JSON.parse(String(g.value)); } catch { whole = g.value; }
    const members: unknown[] = Array.isArray(whole) ? whole : String(whole).split("");
    return <div key={g.id} className="parts">{members.map((v, i) => {
      const c = parts.find((x) => x.id === `${g.id}#${i}`);
      return c ? carrier(c) : <span key={i} className="static">{label(v)}</span>;
    })}</div>;
  };
  const products = display.filter((c) => c.origin.startsWith("product:") && !c.at && !isPart(c) && !FIGURE.has(c.template));
  const figure = display.filter((c) => FIGURE.has(c.template));
  // the frame: every point the worked solution draws, fitted to the figure region, y up
  const frame = useMemo(() => {
    const pts = (item.display?.(final) ?? []).map((c) => parsed(c.value)).filter(isPt).map((v) => v.at);
    if (!pts.length) return undefined;
    const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
    const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
    const k = (FRAME - 2 * MARGIN) / Math.max(x1 - x0, y1 - y0, 1e-9);
    const h = (y1 - y0) * k + 2 * MARGIN; // the figure's own height, no taller than the region
    const ox = (FRAME - (x1 - x0) * k) / 2;
    return { h, at: (p: Xy): Xy => [ox + (p[0] - x0) * k, h - MARGIN - (p[1] - y0) * k] };
  }, [item, final]);
  const chart = item.layout?.chart;
  // a field that writes a number into the chart, digit by place, is typed into the chart's next free row
  const rowField = chart ? templates.find((t) => !lawOf(t)?.drop && instrument.fields?.[t]?.parse === CHART_PARSE) : undefined;

  const targets = templates.map((t) => {
    const law = lawOf(t);
    if (!law) return <p key={t} className="msg bad">No pick and drop law for template {t} in the record.</p>;
    if (!law.drop && chart && instrument.fields?.[t]?.parse === CHART_PARSE) return null; // typed into the chart's own row
    if (!law.drop) {
      const parse = instrument.fields?.[t]?.parse ?? "string";
      const boxes = boxesOf(parse);
      const val = (k: number) => typed[`${t}#${k}`] ?? "";
      const go = () => tryCommit(act(t, picked, fieldResponse(parse, boxes.map((_, k) => val(k)))), picked.length ? "Nothing happened: no step takes those cards with that." : "Pick the cards first.");
      return (
        <div key={t} className={`field f-${t}`} data-template={t}>
          {boxes.map((b, k) => b.keys
            ? <span key={k} className="seg">{b.keys.map((w) => <button key={w} type="button" className={val(k) === w ? "on" : ""} onClick={() => setTyped({ ...typed, [`${t}#${k}`]: w })} disabled={disabled}>{w}</button>)}</span>
            : <input key={k} aria-label={`${t} ${b.label}`} placeholder={b.cell ? "" : b.label} className={b.cell ? "cell" : ""} inputMode={b.numeric ? "numeric" : "text"} maxLength={b.cell ? 1 : undefined}
                value={val(k)} onChange={(e) => setTyped({ ...typed, [`${t}#${k}`]: e.target.value })} onKeyDown={(e) => { if (e.key === "Enter") go(); }} disabled={disabled} />)}
          <button type="button" onClick={go} disabled={disabled}>Enter</button>
        </div>
      );
    }
    if (law.drop.among === "board") {
      // one board per step type, its detents the type's results at hundred-chart places (note 78 rule 5):
      // chart by hundreds, row by tens, column by ones; a place outside the results is left empty
      const kinds = cat.visible(item.palette).filter((sp) => sp.template === t).map((sp) => sp.kind).sort();
      return kinds.map((k) => {
        const vals = new Set(instrument.boards[k] ?? []);
        const charts = [...new Set([...vals].map((v) => Math.floor(v / 100)))].sort((a, b) => a - b);
        return (
          <div key={`${t}:${k}`} className="board" role="group" aria-label="number board">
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
      return kinds.map((k) => (
        <div key={`${t}:${k}`} className="chips">
          {[...(vocab.get(`${t} ${k}`) ?? [])].sort().map((r) => <div key={r} className="chip" data-template={t} data-kind={k} data-response={r} onClick={(e) => (ordered || picked.length) && drop(e.currentTarget, picked)}>{face("option-chip", r)}</div>)}
        </div>
      ));
    }
    if (law.drop.among === "operands") {
      // the palette: the template's cards, the same at every step (the step types' listed responses)
      const cards = [...(vocab.get(t) ?? [])].sort();
      return (
        <div key={t} className="palette" role="group" aria-label="palette">
          {cards.map((r) => <button key={r} type="button" className={`carrier c-proposition-card${picked.includes(`card:${r}`) ? " on" : ""}`} onPointerDown={pressOn(`card:${r}`)}>{face("proposition-card", r)}</button>)}
        </div>
      );
    }
    if (law.drop.among === "points") {
      // drawn on the figure: each point is a target. The drop names the pair; the step type is the
      // one that uses the template, so a template several step types use cannot be told apart here
      const kinds = cat.visible(item.palette).filter((sp) => sp.template === t).map((sp) => sp.kind);
      return kinds.length > 1 ? <p key={t} className="msg bad">Template {t} is used by {kinds.length} step types ({kinds.sort().join(", ")}), and the record gives no way to choose between them.</p> : null;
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
  });

  const p2p = templates.find((t) => lawOf(t)?.drop?.among === "points");
  const p2pKinds = p2p ? cat.visible(item.palette).filter((sp) => sp.template === p2p).map((sp) => sp.kind) : [];
  const stripT = templates.filter((t) => lawOf(t)?.drop?.among === "operands");
  return (
    <div className="item-view">
      {frame && !!figure.length && <Figure figure={figure} at={frame.at} height={frame.h} picked={picked} pressOn={pressOn}
        target={p2p && p2pKinds.length === 1 ? { template: p2p, kind: p2pKinds[0] } : undefined} />}
      {ordered && (
        <div className="strip" data-strip="" data-template={stripT.length === 1 ? stripT[0] : undefined} role="group" aria-label="operand group" onPointerDown={(e) => { if (e.target === e.currentTarget) pressOn("group:")(e); }}>
          {stripT.length > 1 && <span className="msg bad">Several templates drop among the operands: {stripT.join(", ")}.</span>}
          {picked.length ? picked.map((id, i) => {
            const c = display.find((x) => x.id === id);
            return <button key={i} type="button" className="entry" title="remove" onClick={() => setPicked((xs) => xs.filter((_, j) => j !== i))}>{c ? face(c.template, figureName(c) ?? c.value) : id}</button>;
          }) : <span className="hint">Click points, lines and cards to put them here, in order.</span>}
        </div>
      )}
      <div className="rack">
        {givens.map((g) => (
          <div key={g.id} className="given">
            {laidOut(g)}
          </div>
        ))}
      </div>
      {chart && <Chart chart={chart} places={instrument.places} write={rowField && !disabled ? {
        value: (col) => typed[`${rowField}#${col}`] ?? "",
        set: (col, v) => setTyped({ ...typed, [`${rowField}#${col}`]: v }),
        enter: () => tryCommit(act(rowField, picked, fieldResponse(CHART_PARSE, Array.from({ length: PLACES }, (_, k) => typed[`${rowField}#${PLACES - 1 - k}`] ?? ""))),
          picked.length ? "Nothing happened: no step writes those cards with that." : "Pick the number first."),
      } : undefined} display={display} carrier={carrier} onCell={(el) => picked.length && drop(el, picked)} />}
      {chart && item.layout?.tray && templates.some((t) => lawOf(t)?.drop?.on === "chart-cell") && (
        <div className="tray" role="group" aria-label="digit tray">
          {item.layout.tray.map((v) => (
            <button key={v} type="button" className={`tile${picked.includes(`tile:${v}`) ? " on" : ""}`}
              onPointerDown={(e) => { if (!disabled) { e.preventDefault(); press.current = { x: e.clientX, y: e.clientY, id: `tile:${v}`, moved: false }; } }}>{label(v)}</button>
          ))}
        </div>
      )}
      {!!products.length && <div className="rack products">{products.map(laidOut)}</div>}
      <div className="targets">{targets}</div>
      {note && <p className="msg bad">{note}</p>}
      {drag && <div className="ghost" style={{ left: drag.x + 8, top: drag.y + 8 }}>{drag.ids.map((id) => {
        if (id.startsWith("tile:")) return label(id.slice(5));
        if (id.startsWith("card:")) return face("proposition-card", id.slice(5));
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
function Figure({ figure, at, height, picked, pressOn, target }: {
  figure: Carrier[]; at: (p: Xy) => Xy; height: number; picked: string[];
  pressOn: (id: string) => (e: RPointerEvent) => void; target?: { template: string; kind: string };
}) {
  const pts = new Map<string, Xy>();
  for (const c of figure) { const v = parsed(c.value); if (isPt(v)) pts.set(v.pt, at(v.at)); }
  const on = (c: Carrier) => (picked.includes(c.id) ? " on" : "");
  const shape = (c: Carrier) => {
    const v = parsed(c.value) as Record<string, unknown>;
    if (typeof v?.seg === "string") {
      const [a, b] = [pts.get(v.seg[0]), pts.get(v.seg.slice(1))];
      return a && b ? <line x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} /> : undefined;
    }
    if (Array.isArray(v?.ray)) { // the first point through the second, produced to the frame's edge
      const [a, b] = [pts.get(String(v.ray[0])), pts.get(String(v.ray[1]))];
      if (!a || !b) return undefined;
      const [dx, dy] = [b[0] - a[0], b[1] - a[1]];
      const ts = [dx > 0 ? (FRAME - b[0]) / dx : dx < 0 ? -b[0] / dx : Infinity, dy > 0 ? (FRAME - b[1]) / dy : dy < 0 ? -b[1] / dy : Infinity];
      const t = Math.max(0, Math.min(...ts));
      return <line x1={a[0]} y1={a[1]} x2={b[0] + t * dx} y2={b[1] + t * dy} />;
    }
    if (Array.isArray(v?.circle)) {
      const [o, p] = [pts.get(String(v.circle[0])), pts.get(String(v.circle[1]))];
      return o && p ? <circle cx={o[0]} cy={o[1]} r={Math.hypot(p[0] - o[0], p[1] - o[1])} fill="none" /> : undefined;
    }
    return undefined;
  };
  // a point's label goes in the direction of eight that is farthest from every drawn line at the point
  const segs: [Xy, Xy][] = [];
  for (const c of figure) {
    const v = parsed(c.value) as Record<string, unknown>;
    const ends = typeof v?.seg === "string" ? [v.seg[0], v.seg.slice(1)] : Array.isArray(v?.ray) ? v.ray.map(String) : undefined;
    const [a, b] = ends ? [pts.get(ends[0]), pts.get(ends[1])] : [];
    if (a && b) segs.push([a, b]);
  }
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
    let best: Xy = [0, -1], score = -Infinity;
    for (let i = 0; i < 8; i++) {
      const u: Xy = [Math.cos((i * Math.PI) / 4 - Math.PI / 2), Math.sin((i * Math.PI) / 4 - Math.PI / 2)];
      const sc = Math.min(Infinity, ...dirs.map((d) => -(u[0] * d[0] + u[1] * d[1])));
      if (sc > score + 1e-9) { score = sc; best = u; }
    }
    return [p[0] + 18 * best[0], p[1] + 18 * best[1]];
  };
  return (
    <svg className="figure" viewBox={`0 0 ${FRAME} ${height}`} width={FRAME} height={height} role="group" aria-label="figure">
      {figure.filter((c) => c.template !== "point").map((c) => {
        const s = shape(c);
        return s && <g key={c.id} className={`fig-${c.template}${on(c)}`} onPointerDown={pressOn(c.id)}>{s}<g className="hit">{s}</g></g>;
      })}
      {figure.filter((c) => c.template === "point").map((c) => {
        const v = parsed(c.value);
        if (!isPt(v)) return null;
        const [x, y] = pts.get(v.pt)!;
        const [lx, ly] = labelAt([x, y]);
        return (
          <g key={c.id} className={`fig-point${on(c)}`} onPointerDown={pressOn(c.id)}
            {...(target ? { "data-template": target.template, "data-kind": target.kind, "data-point": v.pt } : {})}>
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
function Chart({ chart, display, carrier, onCell, places, write }: { places?: string[]; write?: RowWriter; chart: ChartLayout; display: Carrier[]; carrier: (c: Carrier) => ReactElement; onCell: (el: HTMLElement) => void }) {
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
  const free = Array.from({ length: givenRows(chart) }, (_, k) => k).find((k) => !at(`row:${k}`));
  const numberRow = (k: number) => {
    const here = at(`row:${k}`);
    if (!here && write && k === free) return (
      <tr key={`n${k}`} className="r-number r-write">
        {cols.map((col) => <td key={col} className="digit"><input aria-label={`${places?.[col] ?? `place ${col + 1}`} digit`} className="cell" inputMode="numeric" maxLength={1}
          value={write.value(col)} onChange={(e) => write.set(col, e.target.value)} onKeyDown={(e) => { if (e.key === "Enter") write.enter(); }} /></td>)}
        <td><button type="button" onClick={write.enter}>Enter</button></td>
      </tr>
    );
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
    default: return fieldValue(v[0]); // the role list, the list of parts: typed as JSON
  }
}

/** A typed string as the move language writes it: a number as a number, anything else as JSON text. */
export function fieldValue(text: string): string {
  const t = text.trim();
  if (/^-?\d+$/.test(t)) return canon(Number(t));
  try { return canon(JSON.parse(t)); } catch { return canon(t); }
}
