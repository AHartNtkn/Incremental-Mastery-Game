// Placeholder items for DAG items whose interface hasn't landed yet: the
// DAG's own worked example ({prompt, answer}) as one fixed typed-answer
// problem. Clearly a stand-in (the same instance every time, typed instead
// of the real interface); it lets the real DAG's town be played while the
// item modules arrive format by format. Each real module replaces its
// placeholder automatically.

import { Catalog } from "../../../interfaces/src/engine/session";
import type { Item, MoveSpec, SkillModule } from "../../../interfaces/src/engine/types";
import type { DagFile } from "./schema";

export type TextState = { widget: "text"; q: string; expected: string; value: string | null };

/** Lenient comparison for a placeholder: case, spaces, thousands commas, units and parentheticals ignored. */
export const normalizeAnswer = (s: string) =>
  s.toLowerCase().replace(/\(.*?\)/g, "").replace(/\b(m\^2|m2|m|deg|degrees|°|min|h|km)\b/g, "").replace(/[\s,]/g, "");

export function fallbackItems(dag: DagFile, skip: (id: string) => boolean): { catalog: Catalog<TextState>; items: Record<string, Item<TextState>> } {
  const modules = new Map<string, SkillModule<TextState>>();
  const items: Record<string, Item<TextState>> = {};
  for (const [id, it] of Object.entries(dag.items ?? {})) {
    const ex = (it as { example?: { prompt: string; answer: string } }).example;
    if (skip(id) || !ex) continue;
    const node = dag.nodes.find((n) => n.id === it.node);
    const unit = `placeholder:${node?.id ?? it.node}`;
    const kind = `type.${unit}`;
    if (!modules.has(unit)) {
      const spec: MoveSpec<TextState> = {
        kind, unit, step: "type", effects: ["value"], maxDeps: 0,
        offers: () => [], accepts: (_s, m) => String(m.args[0] ?? "").trim().length > 0,
        apply: (s, m) => ({ state: { ...s, value: String(m.args[0]) }, effects: [{ kind: "value", unit }] }),
        verdict: (s, m) => (normalizeAnswer(String(m.args[0])) === normalizeAnswer(s.expected) ? { ok: true } : { ok: false, error: `not ${m.args[0]}` }),
        deps: () => [], products: () => [], key: (_s, m) => `type:${normalizeAnswer(String(m.args[0]))}`, describe: (_s, m) => `answer ${m.args[0]}`,
      };
      modules.set(unit, {
        unit, role: "execute", node: node?.id ?? it.node, moves: [spec],
        annotations: { type: { goal: "Work it out.", direction: "Type {0}.", why: "That is the answer." } },
        explain: (_s, m) => `Not ${m.args[0]}.`,
      });
    }
    const given = (): TextState => ({ widget: "text", q: ex.prompt, expected: ex.answer, value: null });
    items[id] = {
      id, node: it.node, claim: unit, kind: "gate", palette: [unit], budget: Infinity, goalLeaves: 1, site: (_s, m) => m.kind, // one commit site per item
      prompt: `${ex.prompt} (placeholder: the real ${it.format ?? ""} interface is still being built)`,
      givens: given,
      grade: (s) => (s.value !== null && normalizeAnswer(s.value) === normalizeAnswer(s.expected) ? { ok: true } : { ok: false, error: s.value === null ? "No answer entered." : `The answer is not ${s.value}.` }),
      script: [{ move: { kind, args: [ex.answer] }, instructional: true }],
    };
  }
  return { catalog: new Catalog<TextState>([], [...modules.values()]), items };
}
