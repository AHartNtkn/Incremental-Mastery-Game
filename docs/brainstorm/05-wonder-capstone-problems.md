# Brainstorm 05: what the wonder's capstone problems look like

2026-11-24. Anthony's ask: the wonder's capstone is a multi-step set of
problems that build on each other (agreed), but textbook-style word problems
are suboptimal and unambitious, and should be avoided for regular skills too
where possible. This note works out what the problems should be instead,
with a full worked 4th-grade capstone. It recommends; nothing here is decided
until it moves to [`decisions.md`](../decisions.md).

Context assumed from [`prototype-blockers.md`](../prototype-blockers.md) §4:
the wonder unlocks once every building is built, pays no income, and
finishing it ends the prototype. Content is the 22-topic 4th-grade slice in
`sim/mastery_sim.py`.

## What is wrong with the textbook word problem

Take the textbook version of one capstone step:

> The town needs 1,344 stone blocks for the clock tower. A cart carries 9
> blocks. How many carts are needed?

Four things make this weak, and each points at a fix.

1. **The story is a wrapper.** The reader's real job is to strip the story
   off and find "1,344 ÷ 9". Nothing in the situation needs thinking about.
2. **The numbers are handed over.** The player made no choice, so nothing
   depends on them, and every player gets the same answer.
3. **The answer goes nowhere.** Once typed, it is never used again. Steps in
   a textbook "multi-part problem" share a story, not results.
4. **It is a test of reading.** For a review, a paragraph adds a component
   (decoding the story) that the topic doesn't teach, so a failure can't be
   blamed cleanly on the topic (brainstorm 04 §4). That is the principled
   case against story wrappers in regular reviews, not just taste.

## Formats considered

Each with a 4th-grade example. The verdict column is for the capstone.

| Format | Example | Auto-graded? | Verdict |
| --- | --- | --- | --- |
| **Story chain** (textbook) | The cart question above, then "how many trips if 4 carts go at once?" | Yes, exact | Reject: the four problems above. |
| **Build to spec** | Draw the tower's base on a grid: area exactly 48 m², wall at most 32 m. (6 × 8 and 4 × 12 both pass.) | Yes: a checker tests the constraints | **Core of the capstone.** Many valid answers, so the player designs rather than recalls, and the design is theirs. |
| **Audit** | The master mason's order sheet for *your* tower has one wrong line. Find it and fix it. | Yes: line + corrected value | **Use once.** The injected error is a known misconception (ignoring a remainder, a place-value slip), so it tests understanding, not just procedure. |
| **Predict, then watch** | Your gears are built. When the hour hand has turned 75° more, what time is it and how many turns has your 60-tooth wheel made? Then the clock runs and you see it. | Yes: computed from the player's own design | **Use as the finale.** The numbers come from the player's earlier choices, and the payoff is watching the thing work. |
| **Optimize** | Choose gears so the train uses as few teeth as possible. | Only against a precomputed optimum | Reject as a pass rule: the single optimum tests cleverness more than the mastered skills. Constraints with slack instead. |
| **Estimate (Fermi)** | About how many blocks are in the town wall? | Only by range | Reject for this slice: range grading is loose evidence and 4th-grade estimation is a small part of the graph. |
| **Sandbox** | Build any tower; the game works out the costs. | Nothing to grade | Reject: the game does the maths, not the player. |
| **Explain / prove** | Why does 6 × 8 use fewer blocks than 4 × 12? | No | Reject: not auto-gradable. |

## Recommendation

**The capstone is a design brief that the player carries out in stages.
Each stage is a construction, an audit, or a prediction; each takes the
player's own earlier answers as its inputs; and the finished wonder is
built from those answers.**

The rules that make it work:

- **Answers are constructions in structured inputs**, never free text:
  drawing a rectangle on a grid, placing gears from a tray, setting clock
  hands, painting tiles, picking a line and typing a number. All are checked
  exactly, and guessing almost never passes.
- **Each stage is checked when submitted, before the next unlocks.** Later
  stages therefore always build on a correct design, and one early slip never
  dooms the rest.
- **A failed check names the requirement that isn't met, never the answer**
  ("the wall is 38 m; the council allows 32 m"). Retries are free (principle
  9). A design stage can be retried as is, since tinkering with a design is
  part of designing. An audit or prediction stage gets **fresh numbers** after
  a wrong answer, so it can't be passed by trying every line.
- **Feedback can name the building whose skill a requirement uses** ("the
  gear rule is the Counting House's work"), so the town's map explains
  itself. It never opens an extra review: reviews still come only from the
  schedule (principle 8).
- **Any new mechanism the brief uses (gears, a mosaic rule) is stated in the
  brief with a small interactive demo.** The capstone applies known skills to
  an unfamiliar situation; that transfer is what makes it more ambitious than
  a review, but the rule itself must not be the hard part.
- **The brief is generated, not fixed.** The area, wall limit, block size,
  gear stock and angles come from a generator that guarantees at least a few
  valid designs and keeps every computation inside 4th-grade standards
  (multiplication up to 2 digits by 2 digits; division by 1 digit).
- **The capstone doesn't update the memory model in the prototype.** With
  feedback and retries it isn't a clean observation, and finishing it ends the
  prototype anyway. Whether first submissions could count later is an engine
  question (principle 12), not one for Anthony.
- **It is content, not game code.** The brief, stage templates, checkers and
  topic tags belong in the decoupled content package; the adapter maps "the
  capstone" onto "the wonder", as it maps topics onto buildings.

## Worked example: the Town Clock

The wonder here is a clock tower for the town square. Any wonder works with
the same structure; a clock suits this slice because its parts need area,
division with remainders, factors, fractions and angles. One player's run,
with their choices in bold:

### Stage 1: lay out the base (build to spec)

> The tower's base is a rectangle of whole metres. The council asks for a
> floor of exactly **48 m²**, and the wall around it may be at most
> **32 m** long. Draw it.

The player draws on a grid. Factor pairs of 48 give 1 × 48, 2 × 24, 3 × 16,
4 × 12 and 6 × 8; only 4 × 12 (wall 32 m) and 6 × 8 (wall 28 m) pass. This
player draws **6 × 8, wall 28 m**.

*Checker:* width × length = 48 and 2 × (width + length) ≤ 32.

### Stage 2: check the mason's order (audit)

> The master mason has written the block order for your base. One line is
> wrong. Find it and correct it. (Blocks are 0.5 m long and 50 cm tall. The
> tower is 12 m high. A cart carries 9 blocks.)

| Line | Mason's sheet |
| --- | --- |
| 1 | Wall around the base: 6 + 8 + 6 + 8 = 28 m |
| 2 | Each block is 0.5 m long, so 2 blocks per metre |
| 3 | Blocks in one layer: 28 × 2 = 56 |
| 4 | Each layer is 50 cm = 0.5 m tall, so 2 layers per metre: 12 × 2 = 24 layers |
| 5 | Blocks in all: 56 × 24 = 1,344 |
| 6 | Carts: 1,344 ÷ 9 = 149 r 3, **so 149 carts** |

Answer: **line 6, 150 carts.** The 3 left-over blocks still need a cart.
The generator draws the error from a list of named misconceptions, each
tagged with the topic it belongs to: ignoring the remainder (line 6,
div_remainder), dropping a place value in 56 × 24 = 336 (line 5,
mult_2digit), reading 0.5 m as 5 blocks per metre (line 2, decimals),
6 layers from 12 ÷ 2 instead of 12 × 2 (line 4, unit_conversion). If the error is
early, the mason carries it through, and fixing the first wrong line
recomputes the rest. A player who drew 4 × 12 gets their own sheet: 64
blocks a layer, 1,536 blocks, 170 r 6, so 171 carts.

### Stage 3: build the gear train (build to spec)

> The clock's drive wheel turns once a minute. When a small gear turns a big
> one, the big one turns once for every (big teeth ÷ small teeth) turns of
> the small one; the tray only holds pairs where that is a whole number. Use
> two pairs so the minute hand turns once an hour, then one or two more pairs
> so the hour hand turns once every 12 hours. Each gear can be used once.
>
> Tray: 8, 10, 12, 15, 20, 24, 30, 40, 48, 60, 72, 80, 96, 120 teeth.

The minute train needs two ratios multiplying to 60, the hour train ratios
multiplying to 12. This player builds **10 → 60 (×6) then 12 → 120
(×10)** for minutes and **8 → 96 (×12)** for hours. With this tray there are
14 valid minute trains, 51 valid hour trains, and 154 complete designs that
use no gear twice (checked by script), so the player is choosing, not
finding the one answer.

*Checker:* each driven gear is a whole multiple of its driver; minute ratios
multiply to 60; hour ratios multiply to 12; no gear repeated.

### Stage 4: set the face (build to spec)

> The face's outer ring has 60 tiles, one per minute. Make 1/3 of them gold,
> in whole-hour blocks of 5, and 1/4 of them blue; the rest stay white. Then
> write what fraction of the ring is white, in twelfths. Finally, set the
> hands for the opening: minute hand on 12, hands 150° apart.

Gold is 1/3 of 60 = 20 tiles (4 hour blocks) and blue is 15. White is
60 − 35 = 25 tiles; in twelfths, 1 − 4/12 − 3/12 = **5/12**. Each hour mark
is 30°, so 150° is 5 hours: the player sets **5:00** (7:00 also passes).

*Checker:* tile counts and block rule; the fraction equals 25/60; the angle
between the hands is 150° with the minute hand on 12.

### Stage 5: predict the first bell, then watch (predict)

> Your clock starts at the time you set. The bell first rings when the hour
> hand has turned 75° more. What time will the clock show, and how many
> turns will your middle wheel (the big gear of your first pair) have made?

75° is 2 × 30° + 15°, so 2 1/2 hours = 150 minutes. From 5:00 the clock shows
**7:30**. This player's middle wheel (60 teeth) turns once per 6 turns of the drive wheel, so
once every 6 minutes: 150 ÷ 6 = **25 turns**. A player whose first pair was
8 → 96 (×12) gets 150 ÷ 12 = 12 r 6, so **12 1/2 turns** of its 96-tooth wheel; another start time
or angle changes everything. After a correct answer the clock runs on
screen, the gears turn, and the bell rings at 7:30. That is the moment the
prototype ends.

### What the finished wonder shows

The tower is drawn from the player's answers: a 6 × 8 base, the gold and blue
ring they painted, their gear train behind a glass back. After that it can
keep the game's real time. It has a lasting job in the town that pays
nothing, so it needs no fairness analysis (the echo idea from brainstorm 02,
without income).

### Skills it uses

| Stage | Topics from the slice |
| --- | --- |
| 1 Base | area_perimeter, factors, mult_facts, add_multi |
| 2 Mason | decimals, unit_conversion, mult_1digit, mult_2digit, long_division, div_remainder |
| 3 Gears | factors, mult_facts, div_facts, mult_1digit |
| 4 Face | frac_times_whole, equiv_fractions, add_frac_like, angles, sub_multi |
| 5 Bell | angles, mixed_numbers, unit_conversion, div_remainder |

That is 17 of the 22 topics. Not used: place_value and compare_dec (only
implicitly), rounding, compare_frac, word_problems. Rounding could enter
stage 2 as a line on the mason's sheet ("about 1,300 blocks"), if wanted.

### Size

Five stages, probably 20 to 40 minutes in all, saved between stages so it can
span several sessions. That is worth playtesting; if it drags, stage 4's
fraction question is the one to cut.

## What this means for regular skill problems

The same ideas, scaled down to one topic's component. Keep every review
problem tight on its topic (brainstorm 04 §4); change the *format*, not the
scope.

- **No story paragraphs.** They add a reading component the topic doesn't
  teach, which blurs blame. A building's fiction can show up as the *format*
  instead: the surveyors' office gives a plot on a grid, not a paragraph about
  a farmer.
- **Mix formats across a topic's ~10 templates:**
  - *Construct:* draw a rectangle with area 24 and perimeter 20 (only 4 × 6
    works); shade 3/4 of a 12-part bar (9 parts); set the hands 120° apart
    with the minute hand on 12 (4:00 or 8:00); make the largest number below
    5,000 from the digits 4, 0, 7, 2 (4,720).
  - *Reverse:* 3□ × 2□ = 864 (32 × 27 and 36 × 24 both pass).
  - *Audit:* a worked long division with one wrong step; find and fix it.
  - *Place:* put 2/3, 3/4 and 5/8 on a number line marked in 24ths
    (16/24, 18/24, 15/24).
  - *Bare computation* stays where the component *is* the procedure
    (mult_facts, add_multi, long division drill). It is the most honest
    measure of fluency and has no reading load. Use it, but not exclusively.
- **Avoid multiple choice.** A 1-in-4 guess rate is weak evidence. A
  construction is near-unguessable.
- **The `word_problems` topic in the toy graph should become "multi-step
  problems"**: its one new component is chaining two operations, tested with
  audit and predict formats on bare or constructed setups, not stories.
- **Each format is a UI widget** the prototype must build: number entry, grid
  rectangle, bar/tile painter, clock face, audit sheet, digit blanks, number
  line, plus the gear tray for the wonder. A widget's first appearance belongs
  in a lesson, so that learning the widget isn't mistaken for failing the
  topic. Construction formats take longer, so they need their own standard
  durations for harvest credit.

## For Anthony

1. Is "design brief in stages (construct, audit, predict), each built on
   your own answers" the right shape for the capstone?
2. Is a clock tower the wonder for the 4th-grade prototype, or should the
   wonder be something else? The format doesn't depend on it.
3. Is the regular-problem mix (constructions and reverse problems first,
   bare computation where fluency is the point, no stories, no multiple
   choice) acceptable?
