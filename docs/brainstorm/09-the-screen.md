# Brainstorm 09: the screen

What the player sees, worked out from
[`vision/gameplay-in-the-project-leads-words.md`](../vision/gameplay-in-the-project-leads-words.md),
[`vision/writing-style-references.md`](../vision/writing-style-references.md)
and [design.md](../design.md) "Philosophy: the player's screen". The rule
is **only essential text**: if the player can't predict what will happen,
an indicator is missing. The tested rules (memory model, planner, harvest)
stay underneath; this note covers only what is shown.

## The screen is the town

The whole screen is the town. The only other thing on it is a small
counter: the inspiration in hand (⏳), a "Collect +X" button when some has
come in, a meter of what is still coming, the hourly rate and when it is
all in ("⏳ +12 an hour, all in (308) in 14:45:40"), and when the next day
starts. Coins (◆) show beside it once the player has any use for them.

There is no task list, no menu bar and no side panel.

## Work shows up as bubbles

"These bubbles should build up and be on top of the town. The player should
have an intuitive sensation of cleaning up the bubbles from the town."

| Bubble | Where | When | What it says |
|---|---|---|---|
| Research | Above a built building | The planner scheduled its review today | 🔬 and the inspiration it brings ("🔬 ⏳ +45") |
| Build | Above an empty plot | The plot's skill is ready | 🔨, its price and the inspiration it brings ("🔨 93 → ⏳ +217", or "🔨 free" when the plot is already laid out); dimmed while it can't be paid for, and tapping it then says when it can be |

A bubble only appears when there is something to do. A town with no bubbles
is a finished day; the bars say when the next things come. Every ready plot
always has its bubble, and when the day's research is done the planner
plans more (decision 2026-12-01 "No cap on the lessons a player takes"), so
there is no "more" bubble. The prototype has a plain fast-forward for
testing, under `?dev`.

Rewards come first: "The player *should* be told beforehand which rewards
they will get prior to reviews, buildings, harvesting, etc." Every bubble
shows its reward as a number with an icon, and is the whole offer: one tap
builds or starts the research, with no confirming card in between ("Just
have the player press one button to build, not two", 11-25).

## Every bar counts down

A bar alone does not show that it is moving or what happens when it is
full. Each bar carries a ticking countdown (with seconds, so it visibly
moves even when it fills over days) and the icon of what it leads to.

| Bar | Fills to | Shows |
|---|---|---|
| Research, under a built building | The midnight on which the planner next researches the building, replayed on the path where every task succeeds (game/README.md choice 6) | "🔬 1d 4:07:09" |
| Inspiration, in the counter | When everything earned so far has come in | "all in (308) in 14:45:40" |
| Day, in the counter | Local midnight, when the next day's research is chosen | "☀ New day in 7:49:46" |

The research countdown is exact on the path where the player does each
day's plan and every task succeeds. A miss or a skipped task changes what
the planner will do, and the countdown changes with it, right away.

## Problems open in a card

"The problem interface itself can appear in a window/card on top of the
town interface. And it closes when the problem is over."

- The card holds the problem and at most two sentences: the prompt, and
  the guide's current line when there is one. Under the title, one short
  line says where the player is and whether it counts ("Follow the guide.
  This one doesn't count.", "Your turn. Undo anything; 3 wrong answers end
  it for today.", "This one counts.").
- The guide shows each step's goal and its direction together, with no
  held-back direction (decision 2026-11-26, "The game's guide shows each
  direction at once").
- A building's card moves through the lesson's stages (design.md A5): the
  worked example with the guide, practice on fresh problems with a "See
  the example" button, then the problems that count. A row of dots marks
  the stage, not labels. "Skip to the ones that count" is offered during
  the first two.
- A wrong answer in practice shows how it goes from where it went wrong.
- When the card closes, the reward lands on the town: the inspiration
  flies to the counter, or a building rises on its plot. A missed problem
  closes with one kind sentence saying when the next try comes.

## Buildings and attention

"Bars w/ timers can fill up to communicate to the player that there are
upcoming things." "Information relevant to player attention should be
available to the player, but it should be presented diagnostically."

- Every built building has a thin research bar with its countdown. Tapping
  a building shows its name and when its next research comes. Recall,
  stability and the planner's reasoning stay out of sight.
- A missed review shows nothing broken; the bubble just comes back sooner
  (design.md, "Honest, never harsh").

## Left out

- **Roads and the skill graph**: "aesthetic nice-to-haves which don't need
  to be in the first prototype."
- **Fog and locked plots.** Plots appear only when their skill can be
  built, so the town grows outward as the player learns and keeps the
  "what will the next building look like" surprise.
- **Developer tools** open only with `?dev` in the address.

## Writing

Every line is short and written the way a person talks. No system words
such as "lesson", "review", "gate", "scheduler" or "mastery" appear on
screen.

| Moment | Line |
|---|---|
| Build missed | "Not quite. Trying again is free on a later day." |
| Research missed | "Not quite. The bar under it shows when the researchers are back." |
| Practice wrong | "Not quite. Here's how it goes from where it went wrong." |
| Plot laid out, lesson not passed | "Laid out. Trying again is free on a day it's offered." |
| Collect | "+120" with the icon (no sentence) |
