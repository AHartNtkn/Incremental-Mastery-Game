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
import { useEffect, useMemo, useRef, useState } from "react";
import type { Session } from "../engine/session";
import type { Carrier, Move } from "../engine/types";

export type Law = { pick: { binds: "ports" | "one"; state: "any" | "unplaced" }; drop: null | { on: string; among: string } };
export type Instrument = { laws: Record<string, Law>; board: number };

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
  function act(template: string, pick: string[], response: string, place?: string): Move | undefined {
    const law = lawOf(template);
    const same = (byTemplate.get(template) ?? []).filter((o) => (place !== undefined ? String(o.args[0]) === place : law?.pick.binds === "one" || sameSet(operands(o), pick)));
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
    const t = target.dataset.template!, r = target.dataset.response, place = target.dataset.place;
    if (place !== undefined) {
      const card = display.find((c) => c.id === ids[0]);
      if (!card || ids.length !== 1) return setNote("Drag one card into a place.");
      return tryCommit(act(t, ids, canonOf(card), place), "That card does not go there.");
    }
    tryCommit(act(t, ids, r!), ids.length ? "Nothing happened: no step takes those cards there." : "Pick the cards first.");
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
      const el = (document.elementFromPoint(e.clientX, e.clientY) as HTMLElement | null)?.closest("[data-template]") as HTMLElement | null;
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
  const givens = display.filter((c) => c.origin.startsWith("given:") && !c.origin.includes("#"));
  /** A given laid out with its parts: each member a step reads is its own carrier, in place. */
  const laidOut = (g: Carrier) => {
    const parts = display.filter((c) => c.origin.startsWith(`${g.origin}#`));
    if (!parts.length) return carrier(g);
    let whole: unknown;
    try { whole = JSON.parse(String(g.value)); } catch { whole = g.value; }
    const members: unknown[] = Array.isArray(whole) ? whole : String(whole).split("");
    return <div className="parts">{members.map((v, i) => {
      const c = parts.find((x) => x.origin === `${g.origin}#${i}`);
      return c ? carrier(c) : <span key={i} className="static">{label(v)}</span>;
    })}</div>;
  };
  const products = display.filter((c) => c.origin.startsWith("product:"));

  const targets = templates.map((t) => {
    const law = lawOf(t);
    if (!law) return <p key={t} className="msg bad">No pick and drop law for template {t} in the record.</p>;
    if (!law.drop) {
      const go = () => tryCommit(act(t, picked, fieldValue(typed[t] ?? "")), picked.length ? "Nothing happened: no step takes those cards with that." : "Pick the cards first.");
      return (
        <div key={t} className="field" data-template={t}>
          <input aria-label={t} inputMode="numeric" value={typed[t] ?? ""} onChange={(e) => setTyped({ ...typed, [t]: e.target.value })}
            onKeyDown={(e) => { if (e.key === "Enter") go(); }} disabled={disabled} />
          <button type="button" onClick={go} disabled={disabled}>Enter</button>
        </div>
      );
    }
    if (law.drop.among === "board") return (
      <div key={t} className="board" role="group" aria-label="number board">
        {Array.from({ length: instrument.board }, (_, n) => <div key={n} className="detent" data-template={t} data-response={canon(n)} onClick={(e) => picked.length && drop(e.currentTarget, picked)}>{n}</div>)}
      </div>
    );
    if (law.drop.among === "vocabulary") {
      // the options of the step types this template poses now: public, the same whichever is right
      const opts = [...(vocab.get(t) ?? [])].sort();
      return (
        <div key={t} className="chips">
          {opts.map((r) => <div key={r} className="chip" data-template={t} data-response={r} onClick={(e) => picked.length && drop(e.currentTarget, picked)}>{label(r)}</div>)}
        </div>
      );
    }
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
      {!!products.length && <div className="rack products">{products.map(carrier)}</div>}
      <div className="targets">{targets}</div>
      {note && <p className="msg bad">{note}</p>}
      {drag && <div className="ghost" style={{ left: drag.x + 8, top: drag.y + 8 }}>{drag.ids.map((id) => label(display.find((c) => c.id === id)?.value)).join(" · ")}</div>}
    </div>
  );
}

/** A typed string as the move language writes it: a number as a number, anything else as JSON text. */
export function fieldValue(text: string): string {
  const t = text.trim();
  if (/^-?\d+$/.test(t)) return canon(Number(t));
  try { return canon(JSON.parse(t)); } catch { return canon(t); }
}
