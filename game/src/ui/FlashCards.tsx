// A sitting with the flash cards (core/cards.ts): recall those due, or learn a few new ones. A number is
// written on the board; a name is typed, since the board reads no letters. A missed fact is shown, and asked for again after the rest.

import { useEffect, useRef, useState } from "react";
import { PosedBoard } from "../../../interfaces/src/board/Board";
import type { Node } from "../content/schema";
import { cardGrade, cardsReward, onBoard, writesNumber, dueCards, freshCards, isRight, nextGroup, priceOf, type FlashCard } from "../core/cards";
import { perMinuteOf, type GameState } from "../core/game";
import type { Grade } from "../core/memory";
import { coins } from "./CoinShop";

type Turn = { card: FlashCard; ask: string; show: boolean; missed?: boolean };

const pick = <T,>(xs: T[]) => xs[Math.floor(Math.random() * xs.length)];
const asked = (card: FlashCard): Turn => ({ card, ask: pick(card.asks), show: false });

export function FlashCards(props: {
  g: GameState; deck: FlashCard[]; nodes: Node[]; wordsPerMinute?: number;
  onBuy: (ids: string[]) => void;
  onAnswer: (id: string, ok: boolean, grade: Grade) => void;
  onClose: () => void;
}) {
  const { g, deck, nodes } = props;
  const [turns, setTurns] = useState<Turn[]>([]);
  const [text, setText] = useState("");
  const since = useRef(0);
  const turn = turns[0];
  useEffect(() => { since.current = performance.now(); }, [turn]);

  const due = dueCards(g, deck), fresh = freshCards(g, deck), group = nextGroup(g, deck);
  const next = (more: Turn[] = []) => { setText(""); setTurns((t) => [...t.slice(1), ...more]); };
  const learn = () => {
    const cards = group.map((id) => deck.find((c) => c.id === id)!);
    props.onBuy(group);
    // shown in turn, then asked for starting from the first, so that each comes after the others
    setTurns([...cards.map((card) => ({ card, ask: card.asks[0], show: true })), ...cards.map(asked)]);
  };
  // the board shows how it turned out before going on, so the time is taken when it is judged
  const took = useRef(0);
  const judge = (written: string) => { took.current = (performance.now() - since.current) / 60_000; return isRight(turn.card, written); };
  const submit = (ok: boolean) => {
    props.onAnswer(turn.card.id, ok, props.wordsPerMinute ? cardGrade(turn.card, took.current, props.wordsPerMinute) : "good");
    if (ok) return next();
    setText("");
    setTurns((t) => [{ ...turn, show: true, missed: true }, ...t.slice(1), asked(turn.card)]);
  };
  const [before, after] = turn ? turn.ask.split("{a}") : [];

  return (
    <div className="veil" onClick={() => !turn && props.onClose()}>
      <section className={turn && !turn.show && writesNumber(turn.card) ? "card wide" : "card"} role="dialog" aria-label="Flash cards" onClick={(e) => e.stopPropagation()}>
        <header className="cardhead">
          <h2>Flash cards</h2>
          <button className="ghost close" aria-label="Close" onClick={props.onClose}>×</button>
        </header>
        {!turn ? (
          <>
            {!due.length && !fresh.length && <p className="stage">No cards for now.</p>}
            {due.length > 0 && <button className="primary" onClick={() => setTurns(due.map(asked))}>{`Recall ${due.length}`}</button>}
            {group.length > 0 && <button onClick={learn}>{`Learn ${group.length} new: ${coins(priceOf(g, group))} → +${coins(cardsReward(g, group, nodes))} a minute`}</button>}
            {fresh.length > 0 && !group.length && <p className="stage">{(() => { const price = priceOf(g, [fresh[0].id]), rate = perMinuteOf(g, nodes); return `The next card costs ${coins(price)}.${rate > 0 ? ` You'll have it in ${Math.ceil((60 * (price - g.coins.m)) / rate)} seconds.` : ""}`; })()}</p>}
          </>
        ) : turn.show ? (
          <>
            <p className="stage">{turn.missed ? "Not quite. It comes up again in a moment." : "Remember this one. You'll be asked for it in a moment."}</p>
            <p className="flash">{before}<b>{turn.card.answer}</b>{after}</p>
            <div className="actions"><button className="primary" autoFocus onClick={() => next()}>Next</button></div>
          </>
        ) : writesNumber(turn.card) ? (
          <PosedBoard key={turns.length + turn.card.id} ask={onBoard(turn.ask).ask} posed={{ board: onBoard(turn.ask).lines }} judge={judge} onDone={(_, ok) => submit(ok)} />
        ) : (
          <form onSubmit={(e) => { e.preventDefault(); if (text.trim()) submit(judge(text)); }}>
            <p className="flash">
              {before}
              <input key={turns.length} autoFocus aria-label="Your answer" autoComplete="off" autoCapitalize="off" autoCorrect="off" spellCheck={false} value={text}
                onChange={(e) => setText(e.target.value)} />
              {after}
            </p>
            <div className="actions"><button className="primary" disabled={!text.trim()}>Done</button></div>
          </form>
        )}
      </section>
    </div>
  );
}
