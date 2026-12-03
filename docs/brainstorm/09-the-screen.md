# Brainstorm 09: the screen

2026-11-25. The project lead said the first prototype screen was noisy and read like
educational software ("The fact that there's a log visible to the player is
insane"). This note works out what the screen should be, using only
[`vision/gameplay-in-the-project-leads-words.md`](../vision/gameplay-in-the-project-leads-words.md)
and [`vision/writing-style-references.md`](../vision/writing-style-references.md).
The tested rules (memory model, planner, harvest) stay as they are. Only the
part the player sees changes.

> **Amended 2026-11-26** after the project lead played the prototype
> ([his words](../vision/gameplay-in-the-project-leads-words.md#bars-text-and-walkthroughs-after-playing-the-prototype);
> [principle 13](../principles.md#13-only-essential-text-the-player-can-always-predict-what-happens-next)).
> The rule is **only essential text**, not minimal text: if the player
> can't predict what will happen, an indicator is missing. Every bar counts
> down and shows what comes when it fills; walkthroughs never pace their
> steps without showing it. The sections below are amended to match.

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
counter: coins in the storehouse, and how full the harvest is. The project lead said
"the maximum size of the harvest and the rate at which money accumulates can
still be visible", so the harvest shows as a meter with its cap. The counter
also says where the harvest is heading (its hourly rate, and when it fills
or stops, with a faint mark where it will stop), what to do when it is full
(build, which makes room), when the next day starts (that is when the day's
plots and research are chosen), and, when there is a choice of plots, how
many of them can be built today.

There is no task list, no menu bar and no side panel.

## Work shows up as bubbles

"These bubbles should build up and be on top of the town. The player should
have an intuitive sensation of cleaning up the bubbles from the town."

| Bubble | Where | When | What it says |
|---|---|---|---|
| Research | Above a built building | The planner scheduled its review today | 🔬 and what doing it adds to the harvest ("🔬 +45 🌾") |
| Build | Above an empty plot | The planner offers a lesson today and the plot's skill is ready | 🔨, its price and what it adds to the harvest ("🔨 93 ◆ → +217 🌾"); dimmed while it can't be paid for, and tapping it then says when it can be |
| Harvest | Above the granary | Some of the harvest is ripe | The coins it holds ("+120 ◆") |

A bubble only appears when there is something to do. A town with no bubbles
is a finished day; the bars say when the next things come.

Task rewards are harvest (🌾): they ripen into coins (◆) over a day, so they
are not shown as coins.

## Every bar counts down

A bar alone does not show that it is moving, and does not say what happens
when it is full. Each bar carries a ticking countdown (with seconds, so it
visibly moves even when the bar fills over days) and the icon of what it
leads to.

| Bar | Fills to | Shows |
|---|---|---|
| Research, under a built building | The midnight on which the planner next researches the building, replayed on the path where every task succeeds (game/README.md choice 6) | "🔬 1d 4:07:09" |
| Harvest, in the counter and on the granary | The cap, or where ripening stops if the fields run out first | "full in 9:14:19" or "stops at 308 ◆ in 14:45:40" |
| Day, in the counter | Local midnight, when the next day's research is chosen | "☀ New day in 7:49:46" |

The research countdown is exact on the path where the player does each day's
plan and every task succeeds. A miss or a skipped task changes what the
planner will do, and the countdown changes with it, right away.

Rewards come first: "The player *should* be told beforehand which rewards
they will get prior to reviews, buildings, harvesting, etc." Every bubble
shows its reward as a number with an icon. The bubble is the whole offer:
one tap builds, or starts the research, with no confirming card in between
(the project lead, 2026-11-25: "Just have the player press one button to build, not
two").

There is no "more" bubble. Asking for extra work would be a new mechanic;
the prototype has a plain fast-forward button for testing instead (the project lead,
2026-11-25). Nor is extra work asked for: every ready plot always has its
build bubble, and when the day's research is done the planner plans more
(decision 2026-12-01 "No cap on the lessons a player takes").

## Problems open in a card

"The problem interface itself can appear in a window/card on top of the
town interface. And it closes when the problem is over."

- The card holds the problem and at most two sentences: the prompt, and the
  guide's current line when there is one. Under the title, one short line
  says whether the current problem counts ("Follow the guide. This one
  doesn't count.", "Your turn. Mistakes here don't count.", "This one
  counts.").
- The guide shows each step's goal and its direction together. It never
  holds a direction back without a visible countdown to it. In the game the
  hold is zero, for walkthroughs and for "Show me how" alike: note 25 C6b
  sets it from what the commit-before-reveal race tells us, and nothing in
  the game reads guide timing yet (decision 2026-11-26, "The game's guide
  shows each direction at once").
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

- Every built building has a thin research bar with its countdown. Tapping a
  building shows its name and when its next research comes.
  That is what the player needs to plan their attention. Recall, stability
  and the planner's reasoning stay out of sight.
- A building that did well in a review grows a little. A missed review shows
  nothing broken; the bubble just comes back sooner (principle 9).

## What is left out of this prototype

- **Roads and the skill graph.** The project lead called them "aesthetic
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
| Walkthrough | The step's goal and its direction, together. |
| Passed | "Done. The Column Adder is up." |
| Missed | "Not quite." and when the next try comes ("Trying again is free on a later day.") |
| Harvest | "+120 ◆" (no sentence) |

## The problem interfaces themselves

The worksheet view, which lists each slot as a labelled row, is a
placeholder. It is honest, since it fills nothing in for the player, but it
reads like a form. Each format needs its own picture: columns of digits for
column arithmetic, the bracket for long division, a fraction bar, the
protractor. That is the next large piece of work. It belongs with the
interfaces, one format at a time. The card is built so that a format's view
can drop in without changing anything around it.
