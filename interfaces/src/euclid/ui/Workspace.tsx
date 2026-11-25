// The Book I workspace view. Subject content: the learner does not read this.
//
// Drags (Dragology): compass, straightedge and extend, each from a point.
// While a drag is held the tool draws what it would draw (tool physics);
// nothing is marked or stated by the view. Taps: mark a crossing, fill a rule
// card's slots, name the conclusion's segments. Every commit goes through the
// session, which alone knows the mode; the view renders the same moves in
// every mode and never calls an oracle.

import { DraggableRenderer, translate, type Draggable } from "dragology";
import { useEffect, useMemo, useState } from "react";
import { Session, type Mode } from "../../engine/session";
import { scriptOf } from "../../engine/annotate";
import type { Item, Move } from "../../engine/types";
import { catalog } from "../catalog";
import { arities, isFactSlot, RECOG_Q, SLOT_KIND, SLOTS, type Slot } from "../kit/ledger";
import { citeChoices, CITES, inputOk } from "../kit/cite";
import { ang, segParts, EXT_LEN, kindOf as factKind, openCrossings, pt, shape, stmtText, type EState, type FactKind } from "../kit/state";

type Tool = "compass" | "straightedge" | "extend";
type DState = { ws: EState; draft?: { kind: Tool; from: string; to: string }; pending?: Move };
type RuleBuilder = { kind: string; slots: Slot[]; filled: string[]; concl: string[] };
/** A citation in progress: inputs filled so far, and the points tapped toward the next angle input. */
type CiteBuilder = { kind: string; cite: true; ins: string[][]; cur: string[] };
type Builder = RuleBuilder | CiteBuilder;
const isCite = (b: Builder | null): b is CiteBuilder => !!b && "cite" in b;

const W = 640, H = 460;
/** A per-seed order for answer buttons, so a button's position never gives the answer away. */
const mix = (seed: number, x: string) => { let h = 2166136261 ^ seed; for (const ch of x) h = Math.imul(h ^ ch.charCodeAt(0), 16777619); return h >>> 0; };
/** Points per conclusion part: two name a segment, three an angle (vertex in the middle). */
const partSize = (k: FactKind) => (segParts(k) ? 2 : 3);
const conclParts = (k: FactKind, pts: string[]) => {
  const n = partSize(k), out: string[] = [];
  if (k === "contra") return out;
  for (let i = 0; i + n <= pts.length; i += n) out.push(n === 2 ? [pts[i], pts[i + 1]].sort().join("") : k === "area" ? pts.slice(i, i + 3).sort().join("") : ang(pts[i], pts[i + 1], pts[i + 2]));
  return out;
};
const captionOf = (unit: string) => {
  const spec = catalog.modules.get(unit)?.moves.find((m) => SLOTS[m.kind]);
  return (spec && SLOTS[spec.kind]?.caption) ?? unit;
};
const kindOf: Record<Tool, string> = { compass: "circle", straightedge: "join", extend: "extend" };

function drawObj(ws: EState, id: string, stroke: string, dashed = false, onClick?: () => void) {
  const o = ws.objs.find((x) => x.id === id) ?? null;
  return o ? drawShape(ws, o.kind, o.a, o.b, `obj-${id}`, stroke, dashed, onClick) : null;
}
function drawShape(ws: EState, kind: "seg" | "circle" | "ext", a: string, b: string, id: string, stroke: string, dashed: boolean, onClick?: () => void) {
  const sh = shape(ws, { id, kind, a, b });
  const dash = dashed ? "5 4" : undefined;
  const hit = onClick ? { onClick, style: { cursor: "pointer" } } : {};
  if (sh.kind === "circle")
    return (
      <g id={id}>
        <circle transform={translate(sh.c.x, sh.c.y)} r={sh.r} fill="none" stroke={stroke} strokeWidth={1.5} strokeDasharray={dash} />
        {onClick && <circle id={`${id}-hit`} transform={translate(sh.c.x, sh.c.y)} r={sh.r} fill="none" stroke="transparent" strokeWidth={12} {...hit} />}
      </g>
    );
  const t1 = kind === "ext" ? Math.min(EXT_LEN, 6) : 1;
  return (
    <g id={id}>
      <line x1={sh.p.x} y1={sh.p.y} x2={sh.p.x + t1 * sh.d.x} y2={sh.p.y + t1 * sh.d.y} stroke={stroke} strokeWidth={2} strokeDasharray={dash} />
      {onClick && <line id={`${id}-hit`} x1={sh.p.x} y1={sh.p.y} x2={sh.p.x + t1 * sh.d.x} y2={sh.p.y + t1 * sh.d.y} stroke="transparent" strokeWidth={12} {...hit} />}
    </g>
  );
}

export function Workspace({ item, mode }: { item: Item<EState>; mode: Mode }) {
  // Guide plays the canonical figure (seed 0, its worked example); lesson and test each draw a fresh
  // seed, so a test never repeats the example's answers (review of batch 2).
  const seed = useMemo(() => (mode === "guide" ? 0 : 1 + Math.floor(Math.random() * 90)), [item, mode]);
  const session = useMemo(() => new Session(catalog, item, mode, () => Date.now(), seed, 4000), [item, mode, seed]);
  const [, bump] = useState(0);
  const refresh = () => bump((x) => x + 1);
  const [tool, setTool] = useState<Tool>("compass");
  const [builder, setBuilder] = useState<Builder | null>(null);
  const [msg, setMsg] = useState<{ text: string; tone?: "bad" | "good" } | null>(null);
  const [now, setNow] = useState(Date.now());
  useEffect(() => {
    const t = setInterval(() => setNow(Date.now()), 250);
    return () => clearInterval(t);
  }, []);
  const ws = session.state;
  // Only the drawing tools the item offers (a palette can mask base moves).
  const toolsOn = (["compass", "straightedge", "extend"] as Tool[]).filter((t) => catalog.visible(item.palette).some((sp) => sp.kind === kindOf[t]));
  const ink = "var(--ink)", accent = "var(--accent)";

  const commit = (m: Move) => {
    let r;
    try {
      r = session.commit(m);
    } catch {
      setMsg({ text: "That can't be committed: check the slots (two different points name a segment).", tone: "bad" });
      setBuilder(null);
      return;
    }
    if (!r.accepted) setMsg({ text: r.explanation ?? "Not accepted.", tone: "bad" });
    else setMsg(null); // tests give no feedback on a committed move
    setBuilder(null);
    refresh();
  };

  const guideView = session.guide?.view(now);
  // After the reveal, highlight every operand of the directed move: points, objects, crossings, ledger lines, cards.
  const directed = guideView?.direction ? scriptOf(item, seed)[guideView.step]?.move : undefined;
  const highlight = new Set((directed?.args ?? []).map(String));
  const hiCrossing = directed?.kind === "mark" ? `x-${directed.args[0]}-${directed.args[1]}-${directed.args[2]}` : undefined;
  const hiCard = directed && directed.kind !== "mark" && catalog.spec(directed.kind).menu ? directed.kind : undefined;
  const [hoverFact, setHoverFact] = useState<string | null>(null);

  // The shelf shows exactly the graded menus: cards with a type-correct binding now (review P11).
  const menus = [...new Set(catalog.visible(item.palette).flatMap((s) => (s.menu ? [s.menu] : [])))];
  const onMenu = new Set(menus.flatMap((m) => catalog.menuAt(item.palette, m, ws)));
  const shelf = item.palette.filter((u) => !u.startsWith("-")).flatMap((u) => catalog.modules.get(u)!.moves)
    .filter((s) => (SLOTS[s.kind] || CITES[s.kind]) && onMenu.has(s.unit) && s.offers(ws).length > 0);

  // --- taps ---------------------------------------------------------------
  const tapPoint = (id: string) => {
    if (isCite(builder)) {
      const k = CITES[builder.kind].inputs[builder.ins.length];
      // each tap is checked against the figure only for its type (a drawn length, an angle between drawn lines)
      const push = (x: string[]) => {
        if (inputOk(ws, k, x)) { setMsg(null); setBuilder({ ...builder, cur: [], ins: [...builder.ins, x] }); }
        else { setMsg({ text: k === "part" ? `${x.join("")} is not drawn.` : `${x.join("")} is not an angle between two drawn lines.`, tone: "bad" }); setBuilder({ ...builder, cur: [] }); }
      };
      if (k === "pt") setBuilder({ ...builder, ins: [...builder.ins, [id]] });
      // a drawn length is tapped as its two ends (it may be part of a longer drawn line)
      if (k === "part" && !builder.cur.includes(id)) {
        const cur = [...builder.cur, id];
        if (cur.length < 2) setBuilder({ ...builder, cur }); else push(cur.sort());
      }
      if (k === "angle" && !builder.cur.includes(id)) {
        const cur = [...builder.cur, id];
        // an angle is tapped arm end, vertex, arm end; its name keeps the vertex in the middle
        if (cur.length < 3) setBuilder({ ...builder, cur }); else push([[cur[0], cur[2]].sort()[0], cur[1], [cur[0], cur[2]].sort()[1]]);
      }
      return;
    }
    if (!builder) return;
    const b = builder;
    if (b.filled.length < b.slots.length) {
      if (b.slots[b.filled.length] === "pt") setBuilder({ ...b, filled: [...b.filled, id] });
    } else {
      const ck = SLOTS[b.kind].concl, size = partSize(ck);
      if (b.concl.length >= size * Math.max(...arities(ck))) return;
      if (b.concl.slice(b.concl.length - (b.concl.length % size)).includes(id)) return; // a segment or angle needs different points
      setBuilder({ ...b, concl: [...b.concl, id] });
    }
  };
  const tapCircle = (id: string) => {
    if (!builder || isCite(builder)) return;
    const b = builder;
    if (b.slots[b.filled.length] === "circle") setBuilder({ ...b, filled: [...b.filled, id] });
  };
  const tapSeg = (a: string, c: string) => {
    if (isCite(builder) && CITES[builder.kind].inputs[builder.ins.length] === "seg") setBuilder({ ...builder, ins: [...builder.ins, [a, c].sort()] });
  };
  const tapFact = (id: string) => {
    if (!builder || isCite(builder)) return;
    const b = builder;
    const k = b.slots[b.filled.length];
    if (!isFactSlot(k)) return;
    const f = ws.facts.find((x) => x.id === id);
    if (!f || !SLOT_KIND[k]!.includes(factKind(f))) { setMsg({ text: `This slot takes a statement of another kind (${SLOT_KIND[k]!.join(" or ").replace(/_/g, " ")}).`, tone: "bad" }); return; }
    setBuilder({ ...b, filled: [...b.filled, id] });
  };

  const cite = isCite(builder) ? builder : null;
  const citeReady = cite && cite.ins.length === CITES[cite.kind].inputs.length;

  // --- drags --------------------------------------------------------------
  const draggable: Draggable<DState> = ({ state, d, draggedId }) => {
    const w = state.ws;
    const targets = (from: string): DState[] =>
      w.pts.flatMap((q) => {
        const m: Move = { kind: kindOf[tool], args: [from, q.id] };
        if (tool === "straightedge" && from > q.id) m.args = [q.id, from];
        return toolsOn.includes(tool) && catalog.spec(m.kind).accepts(w, m) ? [{ ws: w, draft: { kind: tool, from, to: q.id }, pending: m }] : [];
      });
    const draftShape = state.draft && (() => {
      const { kind, from, to } = state.draft;
      return kind === "compass" ? drawShape(w, "circle", from, to, "draft", accent, true) : kind === "straightedge" ? drawShape(w, "seg", from, to, "draft", accent, true) : drawShape(w, "ext", to, from, "draft", accent, true);
    })();
    return (
      <g>
        <rect width={W} height={H} fill="var(--canvas)" />
        {w.objs.map((o) =>
          o.kind === "circle"
            ? drawObj(w, o.id, highlight.has(o.id) ? accent : ink, false, builder && !cite ? () => tapCircle(o.id) : undefined)
            : drawObj(w, o.id, highlight.has(o.id) ? accent : ink, false, cite && !citeReady && o.kind === "seg" ? () => tapSeg(o.a, o.b) : undefined))}
        {hoverFact && (() => {
          const f = w.facts.find((x) => x.id === hoverFact);
          return f && factKind(f) === "seg_eq" && f.s.map((sg, k) => {
            const a = pt(w, sg[0]), c = pt(w, sg[1]);
            return <line id={`fact-mark-${k}`} x1={a.x} y1={a.y} x2={c.x} y2={c.y} stroke={accent} strokeWidth={5} strokeOpacity={0.35} />;
          });
        })()}
        {draftShape}
        {(catalog.visible(item.palette).some((sp) => sp.kind === "mark") ? openCrossings(w) : []).map((c) => (
          <circle id={`x-${c.o1}-${c.o2}-${c.idx}`} dragologyZIndex={1} transform={translate(c.xy.x, c.xy.y)} r={7} fill="transparent" stroke={hiCrossing === `x-${c.o1}-${c.o2}-${c.idx}` ? accent : "var(--faint)"} strokeWidth={hiCrossing === `x-${c.o1}-${c.o2}-${c.idx}` ? 2.5 : 1}
            style={{ cursor: "pointer" }} onClick={() => commit({ kind: "mark", args: [c.o1, c.o2, c.idx] })} />
        ))}
        {w.pts.map((p) => (
          <g id={`pt-${p.id}`} transform={translate(p.x, p.y)} dragologyZIndex={2} onClick={() => tapPoint(p.id)} style={{ cursor: builder ? "pointer" : "default" }}>
            {highlight.has(p.id) && <circle r={11} fill="none" stroke={accent} strokeWidth={2} />}
            <circle r={4.5} fill={ink} />
            <text x={8} y={-8} fontSize={15} fill={ink} style={{ userSelect: "none" }}>{p.id}</text>
          </g>
        ))}
        {!builder && w.pts.map((p) => {
          const at = state.draft && state.draft.from === p.id ? pt(w, state.draft.to) : p;
          const dragging = draggedId === `pen-${p.id}`;
          return (
            <circle id={`pen-${p.id}`} transform={translate(at.x, at.y)} r={13}
              fill={dragging ? "var(--accent-soft)" : "transparent"} stroke={dragging ? accent : "var(--faint)"} strokeWidth={dragging ? 1.5 : 0.6}
              style={{ cursor: "crosshair" }} dragologyZIndex={dragging ? "/1" : 3}
              dragologyOnDrag={() => d.closest(targets(p.id)).whenFar({ ws: w }, { gap: 28 }).withFloating()} />
          );
        })}
        {citeReady && citeChoices(CITES[cite.kind], w, cite.ins).map(({ variant, at }) => (
          // each possible result is shown where it would land; the player chooses one
          <g id={`side-${variant}`} transform={translate(at.x, at.y)} style={{ cursor: "pointer" }}
            onClick={() => commit({ kind: cite.kind, args: [...cite.ins.flat(), variant] })}>
            <circle r={10} fill="var(--accent-soft)" stroke={accent} />
            <text x={-4} y={5} fontSize={13} fill={accent}>{variant + 1}</text>
          </g>
        ))}
      </g>
    );
  };

  const rejects = catalog.visible(item.palette).filter((sp) => sp.kind.startsWith("reject."));
  const b = builder && !isCite(builder) ? builder : null;
  const bck: FactKind = b ? SLOTS[b.kind].concl : "seg_eq";
  const parts = b ? conclParts(bck, b.concl) : [];
  const bundleReady = b && b.filled.length === b.slots.length && b.concl.length % partSize(bck) === 0 && arities(bck).includes(parts.length);

  return (
    <div className="ws">
      <div>
        <p className="prompt">{item.promptFor ? item.promptFor(seed) : item.prompt}</p>
        <div className="row">
          <div className="seg" role="group" aria-label="Tool">
            {toolsOn.map((t) => (
              <button key={t} className={tool === t ? "on" : ""} onClick={() => { setTool(t); setBuilder(null); }}>
                {t === "compass" ? "Compass" : t === "straightedge" ? "Straightedge" : "Extend"}
              </button>
            ))}
          </div>
          <button disabled={!!session.submitted} onClick={() => { session.undo(); setBuilder(null); refresh(); }}>Undo</button>
          <span className="muted">moves kept: {session.kept}{Number.isFinite(item.budget) ? ` / ${item.budget}` : ""}</span>
        </div>
        <div className="canvas">
          <DraggableRenderer key={`${item.id}-${mode}-${tool}-${session.kept}-${builder ? 1 : 0}`} draggable={draggable} state={{ ws }}
            onDropState={(s) => { if (s.pending) commit(s.pending); }} width={W} height={H} />
        </div>
        {msg && <p className={`msg ${msg.tone ?? ""}`}>{msg.text}</p>}
        <div className="row">
          <button className="primary" disabled={!!session.submitted} onClick={() => {
            const v = session.submit();
            setMsg(v.ok ? { text: "Pass.", tone: "good" } : { text: mode === "test" ? "Not passed." : `Not yet: ${v.error}`, tone: "bad" });
          }}>Submit</button>
        </div>
      </div>
      <div className="panel">
        {session.guide && (
          <div className="guide">
            {session.guide.done ? <p>Guide finished. Submit when ready.</p> : <>
              {guideView?.why && <p className="why-text">Why that worked: {guideView.why}</p>}
              <p>{guideView?.goal}</p>
              {guideView?.direction && <p className="dir">{guideView.direction}</p>}
            </>}
          </div>
        )}
        <h4>Rules and tools</h4>
        <div className="shelf">
          {shelf.map((s) => (
            <button key={s.kind} className={`card ${builder?.kind === s.kind ? "on" : ""}`} style={hiCard === s.kind ? { outline: "2px solid var(--accent)" } : undefined}
              onClick={() => setBuilder(CITES[s.kind] ? { kind: s.kind, cite: true, ins: [], cur: [] } : { kind: s.kind, slots: SLOTS[s.kind].slots, filled: [], concl: [] })}>
              {SLOTS[s.kind]?.caption ?? CITES[s.kind].caption}
            </button>
          ))}
        </div>
        {b && (
          <div className="slots">
            {b.slots.map((k, i) => (
              <span key={i} className={i === b.filled.length ? "cur" : ""}>{SLOTS[b.kind].roles?.[i] ?? k}: {b.filled[i] ?? "_"} </span>
            ))}
            <div className={b.filled.length === b.slots.length ? "cur" : ""}>
              so {parts.length ? stmtText(bck, parts) : "…"}{b.concl.length % partSize(bck) ? ` (naming ${b.concl.slice(b.concl.length - (b.concl.length % partSize(bck))).join("")}…)` : ""}
            </div>
            <button disabled={!bundleReady} onClick={() => commit({ kind: b.kind, args: [...b.filled, ...parts] })}>State it</button>
            <button onClick={() => setBuilder(null)}>Cancel</button>
          </div>
        )}
        {cite && (() => {
          const d = CITES[cite.kind], i = cite.ins.length, role = d.roles?.[i] ? ` (${d.roles[i]})` : "";
          const n = citeReady ? citeChoices(d, ws, cite.ins).length : 0;
          return (
            <div className="slots">
              {citeReady ? (n ? "Choose the result." : "These inputs give no new point.")
                : { pt: `Tap a point${role}.`, seg: `Tap a drawn segment${role}.`, part: `Tap the two ends of a drawn length${role}${cite.cur.length ? ` (${cite.cur.join("")}…)` : ""}.`, angle: `Tap an angle${role}: arm end, vertex, arm end${cite.cur.length ? ` (${cite.cur.join("")}…)` : ""}.` }[d.inputs[i]]}
              {" "}<button onClick={() => setBuilder(null)}>Cancel</button>
            </div>
          );
        })()}
        {!!ws.cands?.length && <>
          <h4>To check</h4>
          <ul className="ledger">
            {ws.cands.map((c) => {
              if (c.ask) {
                const answered = (ws.answers ?? []).find((x) => x.cand === c.id);
                const spec = catalog.visible(item.palette).find((sp) => sp.unit === c.ask);
                return (
                  <li key={c.id} style={highlight.has(c.id) ? { outline: "2px solid var(--accent)" } : undefined}>
                    {RECOG_Q[c.ask]?.(c.s) ?? c.ask}{" "}
                    {answered ? <span className="why">(picked {/^[A-Z]{3}$/.test(answered.ans) ? `∠${answered.ans}` : answered.ans.replace("|", " and ")})</span>
                      : spec?.offers(ws).filter((m) => m.args[0] === c.id).sort((x, y) => mix(seed, String(x.args[1])) - mix(seed, String(y.args[1]))).map((m) => (
                        <button key={String(m.args[1])} disabled={!!session.submitted} onClick={() => commit(m)}>{/^[A-Z]{3}$/.test(String(m.args[1])) ? `∠${m.args[1]}` : String(m.args[1]).replace("|", " and ")}</button>))}
                  </li>
                );
              }
              const rejected = (ws.rejected ?? []).filter((r) => r.cand === c.id);
              return (
                <li key={c.id} style={highlight.has(c.id) ? { outline: "2px solid var(--accent)" } : undefined}>
                  {stmtText(c.kind, c.s)}{" "}
                  {rejected.length ? <span className="why">(marked: not by {rejected.map((r) => captionOf(r.unit.replace(/^judge-not\[|\]$/g, ""))).join(", ")})</span>
                    : rejects.filter((sp) => sp.accepts(ws, { kind: sp.kind, args: [c.id] })).map((sp) => (
                      <button key={sp.kind} disabled={!!session.submitted} onClick={() => commit({ kind: sp.kind, args: [c.id] })}>
                        not {captionOf(sp.unit.replace(/^judge-not\[|\]$/g, ""))}
                      </button>))}
                </li>
              );
            })}
          </ul>
        </>}
        <h4>Ledger</h4>
        <ul className="ledger">
          {ws.facts.map((f) => (
            <li key={f.id} className={b?.filled.includes(f.id) || highlight.has(f.id) ? "picked" : ""} onClick={() => tapFact(f.id)}
              onMouseEnter={() => setHoverFact(f.id)} onMouseLeave={() => setHoverFact(null)}>
              {f.id}: {stmtText(f.kind, f.s)} <span className="why">{f.given ? f.rule : `(${captionOf(f.rule)})`}</span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
