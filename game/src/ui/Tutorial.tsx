// What a new player has to know, and when they need it (docs/theory/176): three short pages before the first lesson, the
// last of which gives the first coin, and two more notes, one when the first building stands and one when the first
// review is due. Each page explains one thing, next to its picture.

import { useState, type ReactNode } from "react";
import type { Sprite } from "../content/schema";
import type { Building } from "../content/town";
import { ShutBook } from "./Arrival";

type Page = { title: string; text: string[]; picture: "book" | "building" | "coin" | "card" };

export const TUTORIAL: Record<"start" | "built" | "review", { pages: Page[]; done: string }> = {
  start: {
    pages: [
      { title: "Welcome!", picture: "book", text: ["This town grows when you learn math.", "A book lying on the ground is a lesson. Tap a book to open it. The lesson shows you how to do something, and then gives you a few problems to try."] },
      { title: "Lessons become buildings", picture: "building", text: ["When you pass a lesson, a building goes up where the book was.", "The building earns coins for you for as long as you are playing."] },
      { title: "Your first coin", picture: "coin", text: ["Opening a book costs coins. The price is written under it.", "Here is one coin. It is enough for your first book."] },
    ],
    done: "Take the coin",
  },
  built: {
    pages: [
      { title: "Your first building", picture: "building", text: ["It is earning coins now. You can see how many you have at the top of the screen.", "Tap the building to buy something for it, such as a tree or a lantern. Each thing you add makes the building earn more."] },
      { title: "Flash cards", picture: "card", text: ["A flash card has one small fact to remember, such as 2 + 2 = 4. Each one is a small part of the town, such as a tree, a signpost or a stone by the road.", "The seedlings in the park are flash cards you can buy now. Tap one to buy a few and learn them. The price is written beside them. Flash cards cost much less than books, and each one you learn earns a few coins too."] },
    ],
    done: "Keep playing",
  },
  review: {
    pages: [
      { title: "Do you still remember?", picture: "building", text: ["After a while, the game checks that you still remember what you learned. Until you answer, that building or flash card stops earning.", "Tap a glowing building and solve one problem. Flash cards glow too when it is time to check them. Tap one and give the answer. If you get it right, it earns coins again, and the next check comes later."] },
    ],
    done: "Keep playing",
  },
};

export function Tutorial({ part, plot, card, onDone }: { part: keyof typeof TUTORIAL; plot?: Building; /** A flash card as it stands in town before it is bought; without one, the town has none. */ card?: Sprite; onDone: () => void }) {
  const done = TUTORIAL[part].done, pages = TUTORIAL[part].pages.filter((p) => p.picture !== "card" || card);
  const [at, setAt] = useState(0), page = pages[at], last = at === pages.length - 1;
  const house = plot?.building && <img src={plot.building.src} alt="" />;
  const pictures: Record<Page["picture"], ReactNode> = {
    book: plot?.arriving && <svg viewBox="-75 0 150 95" aria-hidden><ShutBook sprite={plot.arriving} /></svg>,
    building: house, coin: <span aria-hidden>🪙</span>, // small things are drawn on a canvas around their place, their foot 40 below it, so this is the part with something on it
    card: card && <svg viewBox={`${card.width / 2 - 13} ${card.height / 2 + 20} 26 24`} aria-hidden><image href={card.src} width={card.width} height={card.height} /></svg>,
  };
  return (
    <div className="veil">
      <section className="card tutorial" role="dialog" aria-label={page.title}>
        <div className="picture">{pictures[page.picture]}</div>
        <h2>{page.title}</h2>
        {page.text.map((t) => <p key={t}>{t}</p>)}
        <div className="actions">
          {at > 0 && <button className="ghost" onClick={() => setAt(at - 1)}>Back</button>}
          <button key={at} className="primary" autoFocus onClick={() => (last ? onDone() : setAt(at + 1))}>{last ? done : "Next"}</button>
        </div>
      </section>
    </div>
  );
}
