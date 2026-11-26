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
import { useEffect, useMemo, useRef, useState, type ReactElement } from "react";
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
  const { templates, vocab } = useMemo(() => {
    const ts = [...new Set(cat.visible(item.palette).map((sp) => sp.template ?? ""))].filter(Boolean).sort();
    const v = new Map<string, Set<string>>();
    let st = item.givens(0);
    for (const step of item.script) {
      for (const o of cat.visible(item.palette).flatMap((sp) => (lawOf(sp.template ?? "")?.drop?.among === "vocabulary" ? sp.offers(st) : [])))
        v.set(cat.spec(o.kind).template!, (v.get(cat.spec(o.kind).template!) ?? new Set()).add(String(o.args[1])));
      st = cat.spec(step.move.kind).apply(st, step.move).state;
    }
    return { templates: ts, vocab: v };
  }, [item, cat]);
  const operands = (m: Move) => cat.spec(m.kind).operands?.(s, m) ?? [];

  /** The move a pick and a response make with a template, if the item has that step. */
  function act(template: string, pick: string[], response: string, place?: string, kind?: string): Move | undefined {
    const law = lawOf(template);
    const same = (byTemplate.get(template) ?? []).filter((o) => (kind === undefined || o.kind === kind) && (place !== undefined ? String(o.args[0]) === place : law?.pick.binds === "one" || sameSet(operands(o), pick)));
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
  function drop(target: HTMLElement, ids: string[]) {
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
    if (place !== undefined) {
      const card = display.find((c) => c.id === ids[0]);
      if (!card || ids.length !== 1) return setNote("Drag one card into a place.");
      return tryCommit(act(t, ids, canonOf(card), place), "That card does not go there.");
    }
    tryCommit(act(t, ids, r!, undefined, kind), ids.length ? "Nothing happened: no step takes those cards there." : "Pick the cards first.");
  }

  // pointer handling: a press without movement toggles a carrier in the pick; a press that moves drags
  // the pick (with the pressed carrier) and drops it on the target under the pointer at release
  useEffect(() => {
    const move = (e: PointerEvent) => {
      const p = press.current;
      if (!p) return;
      if (!p.moved && Math.hypot(e.clientX - p.x, e.clientY - p.y) > 6) {
        p.moved = true;
        setDrag({ x: e.clientX, y: e.clientY, ids: picked.includes(p.id) ? picked : [...picked, p.id] });
      } else if (p.moved) setDrag((d) => d && { ...d, x: e.clientX, y: e.clientY });
    };
    const up = (e: PointerEvent) => {
      const p = press.current;
      press.current = undefined;
      if (!p) return;
      if (!p.moved) { setPicked((xs) => (xs.includes(p.id) ? xs.filter((x) => x !== p.id) : [...xs, p.id])); return; }
      const ids = picked.includes(p.id) ? picked : [...picked, p.id];
      setDrag(undefined);
      const el = (document.elementFromPoint(e.clientX, e.clientY) as HTMLElement | null)?.closest("[data-template],[data-cell]") as HTMLElement | null;
      if (el) drop(el, ids); else setPicked(ids);
    };
    window.addEventListener("pointermove", move);
    window.addEventListener("pointerup", up);
    return () => { window.removeEventListener("pointermove", move); window.removeEventListener("pointerup", up); };
  });

  const carrier = (c: Carrier) => (
    <button key={c.id} type="button" className={`carrier c-${c.template}${picked.includes(c.id) ? " on" : ""}`}
      onPointerDown={(e) => { if (!disabled) { e.preventDefault(); press.current = { x: e.clientX, y: e.clientY, id: c.id, moved: false }; } }}>
      {label(c.value)}
    </button>
  );
  const isPart = (c: Carrier) => /#\d+$/.test(c.id);
  const givens = display.filter((c) => c.origin.startsWith("given:") && !isPart(c));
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
  const products = display.filter((c) => c.origin.startsWith("product:") && !c.at && !isPart(c));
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
      const opts = [...(vocab.get(t) ?? [])].sort();
      return (
        <div key={t} className="chips">
          {opts.map((r) => <div key={r} className="chip" data-template={t} data-response={r} onClick={(e) => picked.length && drop(e.currentTarget, picked)}>{label(r)}</div>)}
        </div>
      );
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

  return (
    <div className="item-view">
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
      {drag && <div className="ghost" style={{ left: drag.x + 8, top: drag.y + 8 }}>{drag.ids.map((id) => (id.startsWith("tile:") ? label(id.slice(5)) : label(display.find((c) => c.id === id)?.value))).join(" · ")}</div>}
    </div>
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
