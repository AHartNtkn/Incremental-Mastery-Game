// A sitting with the flash cards of one place in the town (core/cards.ts): recall those due, or learn a few new ones. A number is
// written on the board; a name is typed, since the board reads no letters. A missed fact is shown, and asked for again after the rest.

import { useEffect, useRef, useState } from "react";
import { PosedBoard } from "../../../interfaces/src/board/Board";
import { cardGrade, onBoard, writesNumber, isRight, type FlashCard } from "../core/cards";
import type { Grade } from "../core/memory";

export type Turn = { card: FlashCard; ask: string; show: boolean; missed?: boolean };

const pick = <T,>(xs: T[]) => xs[Math.floor(Math.random() * xs.length)];
const asked = (card: FlashCard): Turn => ({ card, ask: pick(card.asks), show: false });

/** The turns of a sitting: recall these, in this order. */
export const toRecall = (cards: FlashCard[]): Turn[] => cards.map(asked);
/** Or learn these: shown in turn, then asked for starting from the first, so that each comes after the others. */
export const toLearn = (cards: FlashCard[]): Turn[] => [...cards.map((card) => ({ card, ask: card.asks[0], show: true })), ...cards.map(asked)];

export function FlashCards(props: {
  /** The place the cards stand in. */
  name: string; turns: Turn[]; wordsPerMinute?: number;
  onAnswer: (id: string, ok: boolean, grade: Grade) => void;
  onClose: () => void;
}) {
  const [turns, setTurns] = useState(props.turns);
  const [text, setText] = useState("");
  const since = useRef(0), took = useRef(0);
  const turn = turns[0];
  useEffect(() => { since.current = performance.now(); if (!turn) props.onClose(); }, [turn]); // eslint-disable-line react-hooks/exhaustive-deps
  if (!turn) return null;
  const next = () => { setText(""); setTurns((t) => t.slice(1)); };
  // the board shows how it turned out before going on, so the time is taken when it is judged
  const judge = (written: string) => { took.current = (performance.now() - since.current) / 60_000; return isRight(turn.card, written); };
  const submit = (ok: boolean) => {
    props.onAnswer(turn.card.id, ok, props.wordsPerMinute ? cardGrade(turn.card, took.current, props.wordsPerMinute) : "good");
    if (ok) return next();
    setText("");
    setTurns((t) => [{ ...turn, show: true, missed: true }, ...t.slice(1), asked(turn.card)]);
  };
  const [before, after] = turn.ask.split("{a}");

  return (
    <div className="veil">
      <section className={!turn.show && writesNumber(turn.card) ? "card wide" : "card"} role="dialog" aria-label={props.name}>
        <header className="cardhead">
          <h2>{props.name}</h2>
          <button className="ghost close" aria-label="Close" onClick={props.onClose}>×</button>
        </header>
        {turn.show ? (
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
