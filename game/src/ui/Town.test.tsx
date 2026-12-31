import { describe, expect, it } from "vitest";
import { renderToStaticMarkup } from "react-dom/server";
import { createElement } from "react";
import { Town } from "./Town";
import { normalize } from "../content/schema";
import { townOf } from "../content/town";
import { STUB } from "../content/stub-package";

const nodes = normalize(STUB);
const town = townOf(nodes, { ...STUB.town!, monuments: [{ id: "w", x: 300, y: -200, puzzle: "field" }] });
const draw = (open: boolean) => renderToStaticMarkup(createElement(Town, {
  plots: [], town, monuments: [{ id: "w", open }],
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
    const t = townOf(nodes, { layout: { plots: { ...STUB.town!.layout!.plots!, [id]: { x: 0, y: 0 } } }, buildings: Object.fromEntries(nodes.map((n) => [n.id, { upgrades: two }])),
      art: { [`buildings/${id}/building`]: { src: "h0.png", width: 20, height: 16 }, [`buildings/${id}/workshop`]: { src: "mill.png", width: 20, height: 16 } } });
    const plot = (bought: number) => renderToStaticMarkup(createElement(Town, {
      plots: [{ node: nodes[0], state: "built", fill: 0, growth: 0, flourishes: t.plots[id].levels.slice(0, bought) }], town: t, monuments: [],
      onBubble: () => {}, onBuilding: () => {}, onGround: () => {},
    }));
    // Each image is centred on the plot; the upgrades bought are laid over the building in the order bought.
    expect(plot(0)).toContain('<image href="h0.png" x="-10" y="-8" width="20" height="16"');
    expect(plot(0)).not.toContain("mill");
    expect(plot(2)).toMatch(/href="h0\.png".*href="mill\.png"/);
    expect(plot(2)).toContain("🌳");
  });
  it("draws a building that is arriving out of its paper, with no bar until it stands, and an arriving upgrade in its place", () => {
    const id = nodes[0].id, bought = town.plots[id].levels.slice(0, 2);
    const arrive = (upgrade?: string) => renderToStaticMarkup(createElement(Town, {
      plots: [{ node: nodes[0], state: "built", fill: 0, growth: 0, barLabel: "soon", flourishes: bought }], town, monuments: [], arriving: { id, upgrade, k: 1 },
      onBubble: () => {}, onBuilding: () => {}, onGround: () => {},
    }));
    expect(arrive()).toContain('class="popup"');
    expect(arrive()).not.toContain("soon");
    expect(arrive(bought[1].id)).not.toContain('class="popup"');
    expect(arrive(bought[1].id)).toContain("soon");
  });
});
