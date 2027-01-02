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
  onOffer: () => {}, onBuilding: () => {}, onGround: () => {},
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
      plots: [{ node: nodes[0], state: "built", fill: 0, flourishes: t.plots[id].levels.slice(0, bought) }], town: t, monuments: [],
      onOffer: () => {}, onBuilding: () => {}, onGround: () => {},
    }));
    // Each image is centred on the plot; the upgrades bought are laid over the building in the order bought.
    expect(plot(0)).toContain('<image href="h0.png" x="-10" y="-8" width="20" height="16"');
    expect(plot(0)).not.toContain("mill");
    expect(plot(2)).toMatch(/href="h0\.png".*href="mill\.png"/);
    expect(plot(2)).toContain("🌳");
  });
  it("lays a book, and no house, on the plot of a skill that can be started, where the scenery was", () => {
    const at = town.plots[nodes[0].id], tree = { src: "tree.png", width: 10, height: 10 };
    const t = { ...town, until: [{ x: at.x, y: at.y, art: tree }] };
    const drawn = (plots: Parameters<typeof Town>[0]["plots"]) => renderToStaticMarkup(createElement(Town, { plots, town: t, monuments: [], onOffer: () => {}, onBuilding: () => {}, onGround: () => {} }));
    expect(drawn([])).toContain("tree.png");
    const book = drawn([{ node: nodes[0], state: "plot", fill: 0 }]);
    expect(book).not.toContain("tree.png");
    expect(book).not.toContain(at.building!.src);
  });
  it("draws a building that is arriving out of its paper, with no bar until it stands, and an arriving upgrade in its place", () => {
    const id = nodes[0].id, bought = town.plots[id].levels.slice(0, 2);
    const arrive = (upgrade?: string) => renderToStaticMarkup(createElement(Town, {
      plots: [{ node: nodes[0], state: "built", fill: 0, barLabel: "soon", flourishes: bought }], town, monuments: [], arriving: { id, upgrade, k: 1 },
      onOffer: () => {}, onBuilding: () => {}, onGround: () => {},
    }));
    expect(arrive()).toContain('class="popup"');
    expect(arrive()).not.toContain("soon");
    expect(arrive(bought[1].id)).not.toContain('class="popup"');
    expect(arrive(bought[1].id)).toContain("soon");
  });
  it("shows a building with something to do by a full bar with what it brings under it, and no countdown", () => {
    const drawn = (offer?: { kind: "research"; label: string }) => renderToStaticMarkup(createElement(Town, {
      plots: [{ node: nodes[0], state: "built", fill: 1, barLabel: "soon", offer }], town, monuments: [],
      onOffer: () => {}, onBuilding: () => {}, onGround: () => {},
    }));
    expect(drawn({ kind: "research", label: "+5 a day" })).toMatch(/class="bar full".*\+5 a day/);
    expect(drawn({ kind: "research", label: "+5 a day" })).not.toContain("soon");
    expect(drawn()).not.toContain("bar full");
  });
  it("lays what needs tending over a building and its upgrades while its review is due, and only then", () => {
    const id = nodes[0].id, size = { width: 20, height: 16 }, mill = [{ id: "mill", icon: "🏭", name: "Mill" }];
    const t = townOf(nodes, { layout: STUB.town!.layout, buildings: Object.fromEntries(nodes.map((n) => [n.id, { upgrades: mill }])),
      art: { [`buildings/${id}/building`]: { src: "h0.png", ...size }, [`buildings/${id}/mill`]: { src: "mill.png", ...size }, [`buildings/${id}/upkeep`]: { src: "weeds.png", ...size } } });
    const drawn = (offer?: { kind: "research"; label: string }) => renderToStaticMarkup(createElement(Town, {
      plots: [{ node: nodes[0], state: "built", fill: 1, flourishes: mill, offer }], town: t, monuments: [], onOffer: () => {}, onBuilding: () => {}, onGround: () => {},
    }));
    expect(drawn({ kind: "research", label: "+5" })).toMatch(/h0\.png.*mill\.png.*weeds\.png/);
    expect(drawn()).not.toContain("weeds.png");
  });
});

describe("the facts in the town", () => {
  const sprite = (src: string) => ({ src, width: 10, height: 90 });
  const t = townOf(nodes, { ...STUB.town!, layout: { ...STUB.town!.layout, cards: { grove: { name: "Grove", art: "tree", at: { a: { x: 0, y: 0 }, b: { x: 20, y: 0 }, c: { x: 90, y: 0 } } } } },
    art: { ...STUB.town!.art, ...Object.fromEntries(["open", "new", "learned", "mastered", "due"].map((s) => [`scenery/tree-${s}`, sprite(`${s}.png`)])) } });
  it("stand where the town file places them, looking as far along as they are, once they are open", () => {
    const html = renderToStaticMarkup(createElement(Town, { plots: [], town: t, monuments: [], onOffer: () => {}, onBuilding: () => {}, onGround: () => {},
      cards: [{ id: "grove", states: new Map([["a", "learned"], ["b", "due"]] as const), offer: { kind: "research", label: "1 to recall" } }] }));
    expect(html).toContain('href="learned.png" x="-5"');
    expect(html).toContain('href="due.png" x="15"');
    expect(html).not.toContain("open.png");
    expect(html).toMatch(/translate\(20,\d+\).*1 to recall/);
    expect(t.cards.grove.room).toBe(20);
  });
});
