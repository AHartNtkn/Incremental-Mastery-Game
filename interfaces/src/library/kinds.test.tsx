// What every component must hold to, whatever it is (table.tsx `Kind`). Each is played from each of its samples, both
// one drop deep everywhere and along random play.
import { Children, isValidElement, type ReactNode } from "react";
import { existsSync, readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { KINDS } from "./index";
import { BENCH, ROOM, SCENE, type AnyKind } from "./table";

const one = process.env.KIND;
const files = import.meta.glob("./*/*.tsx") as Record<string, () => Promise<Record<string, unknown>>>;
const all: [string, AnyKind][] = [];
if (!one) for (const [subject, kinds] of Object.entries(KINDS)) for (const k of Object.values(kinds)) all.push([subject, k]);
else for (const [path, load] of Object.entries(files)) {
  if (!path.endsWith(`/${one.replaceAll("-", "_")}.tsx`)) continue;
  for (const x of Object.values(await load())) if (x && typeof x === "object" && "drops" in x && "samples" in x) all.push([path.split("/")[1], x as AnyKind]);
}
const skills = (subject: string) => {
  const p = new URL(`../../../content/${subject}/dag.json`, import.meta.url);
  return existsSync(p) ? new Set((JSON.parse(readFileSync(p, "utf8")) as { nodes: { id: string }[] }).nodes.map((n) => n.id)) : new Set<string>();
};
function drawn(node: ReactNode, out: string[] = []): string[] {
  if (Array.isArray(node)) node.forEach((n) => drawn(n, out));
  else if (isValidElement(node)) {
    const p = node.props as { id?: string; children?: ReactNode };
    if (p.id) out.push(p.id);
    Children.forEach(p.children, (c) => { drawn(c, out); });
  }
  return out;
}
function check(k: AnyKind, s: object, ids: Set<string>) {
  const z = k.size(s);
  const seen = drawn(k.draw(s, { piece: (id) => ({ id }), can: () => true }));
  expect(new Set(seen).size, `ids drawn twice in ${JSON.stringify(s)}`).toBe(seen.length);
  const drops = k.drops(s);
  const slides = new Set(drops.filter((d) => !d.zone).map((d) => d.piece));
  const outs = k.outlets?.(s) ?? [];
  for (const d of drops) {
    expect(seen, "a drop's piece is drawn").toContain(d.piece);
    if (d.zone) {
      expect(slides.has(d.piece), `${d.piece} both slides and is carried`).toBe(false);
      expect(d.zone.x >= -1 && d.zone.y >= -1 && d.zone.x + d.zone.w <= z.w + 1 && d.zone.y + d.zone.h <= z.h + 1, `${d.piece}'s zone is inside the drawing`).toBe(true);
    }
    if (d.step !== "move" && k.skills[d.step.skill] === undefined) expect(ids, "a contained skill").toContain(d.step.skill);
  }
  for (const o of outs) { expect(seen, "an outlet is drawn").toContain(o.piece); expect(slides.has(o.piece)).toBe(false); }
  expect(k.card(s).length).toBeLessThanOrEqual(22);
  return drops;
}

describe("every component", () => {
  it("is found", () => { if (one) expect(all.length).toBeGreaterThan(0); });
  for (const [subject, k] of all) describe(`${subject} ${k.kind}`, () => {
    const ids = skills(subject);
    it("does skills of the graph, and names its tools", () => {
      for (const id of Object.keys(k.skills)) expect(ids).toContain(id);
      if (!one) for (const t of k.tools ?? []) expect(Object.keys(KINDS[subject])).toContain(t);
      expect(k.samples.length).toBeGreaterThan(2);
    });
    it("fits where it is put", () => {
      const max = k.scene ? (k.tools?.length ? SCENE : ROOM) : BENCH;
      for (const g of [{}, ...k.samples]) {
        const z = k.size(k.start(g));
        expect(z.w, JSON.stringify(g)).toBeLessThanOrEqual(max.w);
        expect(z.h, JSON.stringify(g)).toBeLessThanOrEqual(max.h);
      }
    });
    it("holds together wherever play goes", () => {
      let seed = 7;
      const rnd = (n: number) => (seed = (seed * 48271) % 2147483647) % n;
      check(k, k.start({}), ids);
      for (const g of k.samples) {
        const s0 = k.start(g), before = JSON.stringify(s0);
        for (const d of check(k, s0, ids).slice(0, 200)) check(k, d.to, ids);
        for (let run = 0; run < 3; run++) {
          let s = s0;
          for (let i = 0; i < 40; i++) { const ds = check(k, s, ids); if (!ds.length) break; s = ds[rnd(ds.length)].to; }
        }
        expect(JSON.stringify(s0), "drops never change the state they start from").toBe(before);
      }
    }, 60000);
  });
});
