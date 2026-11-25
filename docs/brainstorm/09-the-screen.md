# Brainstorm 09: the screen

2026-11-25. Anthony said the first prototype screen was noisy and read like
educational software ("The fact that there's a log visible to the player is
insane"). This note works out what the screen should be, using only
[`vision/gameplay-in-anthonys-words.md`](../vision/gameplay-in-anthonys-words.md)
and [`vision/writing-style-references.md`](../vision/writing-style-references.md).
The tested rules (memory model, planner, harvest) stay as they are. Only the
part the player sees changes.

## What went wrong

The first screen was built like a study dashboard. It had a "Today" task
list, step chips ("Worked example, Practice, Raise the building"),
instruction paragraphs, a price list, a developer panel with a memory table
and an event log that a player could open, and roads drawn from the skill
graph. Each of these explains the system to the player. The vision wants the
opposite: a town you look at, where the work shows up as things to tidy and
the systems stay underneath.

## The screen is the town

The whole screen is the town. The only other thing on it is one small
counter: coins in the storehouse, and how full the harvest is. Anthony said
"the maximum size of the harvest and the rate at which money accumulates can
still be visible", so the harvest shows as a meter with its cap.

There is no task list, no menu bar and no side panel.

## Work shows up as bubbles

"These bubbles should build up and be on top of the town. The player should
have an intuitive sensation of cleaning up the bubbles from the town."

| Bubble | Where | When | What it says |
|---|---|---|---|
| Research | Above a built building | The planner scheduled its review today | What doing it pays |
| Build | Above an empty plot | The planner offers a lesson today and the plot's skill is ready | Its price and what it pays ("93 ◆ → +217"); dimmed while it can't be paid for |
| Harvest | Above the granary | Some of the harvest is ripe | How much it holds |

A bubble only appears when there is something to do. A town with no bubbles
is a finished day, and that is the message, so no text says so.

Rewards come first: "The player *should* be told beforehand which rewards
they will get prior to reviews, buildings, harvesting, etc." Every bubble
shows its reward as a number with an icon. The bubble is the whole offer:
one tap builds, or starts the research, with no confirming card in between
(Anthony, 2026-11-25: "Just have the player press one button to build, not
two").

There is no "more" bubble. Asking for extra work would be a new mechanic;
the prototype has a plain fast-forward button for testing instead (Anthony,
2026-11-25).

## Problems open in a card

"The problem interface itself can appear in a window/card on top of the
town interface. And it closes when the problem is over."

- The card holds the problem and at most two sentences: the prompt, and the
  guide's current line when there is one.
- A construction runs as one card that moves through three stages: the guided
  walkthrough, one try with hints when a move is wrong, then one try that
  counts. Each stage is marked by a row of three dots, not by labels.
- When the card closes, the reward lands on the town: coins fly to the
  counter, or a building rises on its plot. A missed problem closes with one
  kind sentence and an offer to see how it goes.

## Buildings and attention

"Bars w/ timers can fill up to communicate to the player that there are
upcoming things." "Information relevant to player attention should be
available to the player, but it should be presented diagnostically."

- Every built building has a thin research bar. Tapping a building shows its
  name and when its next research is due, such as "Research due tomorrow".
  That is what the player needs to plan their attention. Recall, stability
  and the planner's reasoning stay out of sight.
- A building that did well in a review grows a little. A missed review shows
  nothing broken; the bubble just comes back sooner (principle 9).

## What is left out of this prototype

- **Roads and the skill graph.** Anthony called them "aesthetic
  nice-to-haves which don't need to be in the first prototype."
- **Fog and locked plots.** Plots appear only when their skill can be built,
  so the town grows outward as you learn. Hidden plots are a cheap way to
  keep the "what will the next building look like" surprise.
- **The developer panel.** It stays out of the player's view. It opens only
  with `?dev` in the address, and it has no log.

## Writing

Every line is short and written the way a person talks. There are no system
words such as "lesson", "review", "gate", "scheduler" or "mastery" on screen.

| Moment | Line |
|---|---|
| Building bubble opened | "Build the Column Adder? It earns about 60 ◆ a day." |
| Research bubble opened | "The researchers have something. Solve it to earn 45 ◆." |
| Walkthrough | The step's goal, then its direction. |
| Passed | "Done. The Column Adder is up." |
| Missed | "Not quite. Want to see how it goes?" |
| Harvest | "+120 ◆" (no sentence) |

## The problem interfaces themselves

The worksheet view, which lists each slot as a labelled row, is a
placeholder. It is honest, since it fills nothing in for the player, but it
reads like a form. Each format needs its own picture: columns of digits for
column arithmetic, the bracket for long division, a fraction bar, the
protractor. That is the next large piece of work. It belongs with the
interfaces, one format at a time. The card is built so that a format's view
can drop in without changing anything around it.
