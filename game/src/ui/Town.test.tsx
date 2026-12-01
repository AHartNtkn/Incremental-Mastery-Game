import { describe, expect, it } from "vitest";
import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { Town } from "./Town";
import { normalize } from "../content/schema";
import { townOf } from "../content/town";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB);
const town = townOf(nodes, { ...STUB.town!, monuments: [{ id: "w", x: 300, y: -200, puzzle: { id: "p", moves: ["answer.add"] } }] });
const draw = (open: boolean) => renderToStaticMarkup(createElement(Town, {
  plots: [], town, monuments: [{ id: "w", open }], wonder: { open: false, show: false },
  onBubble: () => {}, onBuilding: () => {}, onGround: () => {},
}));

describe("the town draws the town file's monuments", () => {
  it("draws an open monument where the town file places it", () => {
    expect(draw(true)).toContain('class="monument" transform="translate(300,-200)"');
  });
  it("hides a monument until its puzzle's units are learned", () => {
    expect(draw(false)).not.toContain('class="monument"');
  });
  it("draws a built building with its own art and the art of the upgrades bought", () => {
    const id = nodes[0].id;
    const two = [{ id: "workshop", icon: "🏭", name: "Open" }, { id: "tree", icon: "🌳", name: "A tree" }];
    const t = townOf(nodes, { layout: { plots: { [id]: { x: 0, y: 0 } } }, buildings: Object.fromEntries(nodes.map((n) => [n.id, { upgrades: two }])),
      art: { [`buildings/${id}/building`]: { svg: "<g class='h0'/>" }, [`buildings/${id}/workshop`]: { svg: "<g class='mill'/>" } } });
    const plot = (bought: number) => renderToStaticMarkup(createElement(Town, {
      plots: [{ node: nodes[0], state: "built", fill: 0, growth: 0, flourishes: t.plots[id].levels.slice(0, bought) }], town: t, monuments: [], wonder: { open: false, show: false },
      onBubble: () => {}, onBuilding: () => {}, onGround: () => {},
    }));
    expect(plot(0)).toContain("<g class='h0'/>");
    expect(plot(0)).not.toContain("mill");
    expect(plot(2)).toContain("<g class='mill'/>");
    expect(plot(2)).toContain("🌳");
  });
});
