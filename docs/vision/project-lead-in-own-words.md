# The project lead, in his own words

Everything the project lead has said in this project about what the game is, how it
should feel, what the player sees and does, what it must not be, and the
corrections he gave. Collected 2026-11-25 from the project chat and every
thread in the project.

**How to read this**

- Every quote is verbatim, typos included. Ellipses ("…") mark cuts inside a
  message. Nothing in quotes has been reworded.
- Each quote carries its date and time (UTC) and where it was said. "Project
  chat" means the top-level chat; anything else names the thread.
- Where the project lead answered a question from Claude, the question is given in one
  line in *italics, marked [Claude]*, so the answer makes sense. That line is
  context, not the project lead.
- Where the project lead picked an option on a decision card, the option text was
  written by Claude. Those are marked **[option text by Claude]**.
- The repo's `decisions.md` restates many
  of these points. That file is **Claude's paraphrase**, not the project lead's
  words. Every point in it traces to a quote below, so they are not quoted
  separately.
- Long messages are quoted in full in the theme where most of their content
  belongs, and in part in other themes.
- No interpretation is added. Where two statements pull in different
  directions, they are listed side by side in the last section, without
  comment.

---

## 1. What the project is

**2026-11-23 20:28, project chat (opening message), in full:**

> Hello. So the goal of this project is to experiment with, as the title says, an incremental game for mastery learning. So I'm just going to kind of dump a lot of my thoughts that led to the creation of this project. And I'm trusting you to keep things organized. I did attach a fresh repo for you to keep stuff with. I gave you full ownership over the contents of that repo, so you can manage it however you wish. So on a high level, this concept is inspired by gamification in the context of learning. And so existing gamification, in my opinion, is somewhat shallow. It is based on a core principle that you have an outer loop, which is in some sense intrinsically rewarding or intrinsically addicting, but is on its own somewhat shallow and kind of a waste of time if it wasn't paired with anything else. And then you put in the inner loop something that's a bit more substantial. For ordinary gamification, there appear to be basically like 2 or 3 main mechanics that I see implemented over and over again. One is this kind of vague score system that you get for doing tasks that you're supposed to, and you can accumulate a score over time. And it's very basic, numbers go up. And then that's sometimes tied into other reward mechanisms, especially related to things like leaderboards or ranks or things like that. And the score system is just about the most basic way you can integrate a kind of numbers go up system with this. And the leaderboard and rank system is intended to try and capture some of the competitive aspects of gamification. And it's kind of operating under the assumption that part of the reason that people continuously play certain kinds of competitive games is specifically because they are motivated by a rank.
>
> Well, I guess all of that is well and good. The rank system doesn't really work that well if in a single player setting. I mean, there's an asterisk to that. A lot of mobile apps actually completely fake their ranking system. So you have this fake rank against fake users. And I don't know, I guess there must be some data suggesting that adds to the addictiveness. But at least to me, it's so obvious that it's fake, it just makes me roll my eyes. At the same time, I think there are better, more recent designs along these lines which could work better.
>
> Okay, so let me point to the inspiration. There was a game that I was playing. It's an incremental game. The design of incremental games is something that's sort of seen an explosion in the last couple of years. Early incremental games were basically idle games, where you just sort of clicked a bunch of buttons to purchase things, and then you those collectively increase the rate at which your main number goes up. And people have found that to be more addicting than numbers just going up. So instead of number go up, it's the rate of number go up. So, the derivative of number go up. And this is the underlying mechanic for games like Cookie Clicker. And it's pretty addictive by a lot of people's standards. But recently, people have taken this sort of incremental idea and they have introduced more mechanics to make it more interesting. A lot of the times it's like factory automation mechanics, etc., associated with it, or some other kind of management mechanics, which make it a bit more interesting. So there's one particular example that basically kind of inspired this whole thing. And the basic concept of it was that you have these little races that you do. And then after you complete a race, you have a ghost that is doing the race in the exact same route that you did. And every time the ghost goes past the finish line, you get a certain amount of money. And you can take that money and reinvest it to do a couple of different things. You can purchase new racetracks, or you can purchase more ghosts on the same racetrack. Or I think you can also purchase an upgrade that makes it so that each ghost is worth more. So all of that stuff is in the outer incremental loop. But here's the interesting thing. One of the best things you can do, especially early on when you just unlocked a new race, in order to increase the rate at which you're getting money, is to do the race itself over and over and over again in order to try and get the best time. Because every time you get a better time, your ghosts themselves are now earning money faster. It also encourages you to mess with the physics of the game. I originally did the race, which was like this sort of parkour thing over lava initially, somewhat slowly, but then I found ways to mess with the physics of objects and use those to flee myself to the ceiling and then around, and ultimately reduce the amount of time to 1/10 of whatever my initial time was. And this sort of stuff only comes about because there's this intrinsic encouragement to do the activity over and over again. And so, taking a step back, what is the actual structure that we're seeing here?
>
> So once again, you have this outer loop, which is somewhat shallow, that is really just about number going out. Now, it's a bit different from just a raw score, because you're controlling the rate at which the number goes up. And there are additional mechanics relating to using that number to unlock things. Some of those things are directly related to just increasing the number even faster, but some of it is about unlocking more content. And of course, that content itself is tied to more opportunities to make the number go up. But, and this is the important thing, that whole outer loop itself has seeded inside of it a hook into a more sophisticated mechanic. And that more sophisticated mechanic controls partly the number at its core. Right. And so that allows you to kind of abstract out things. So you have this outer loop that's intrinsically addictive, and then you have the inner loop, which is a deeper experience.
>
> So taking a step back, we have mastery learning as a concept, right? What is that as a concept? Well, we can think of it as kind of two separate data structures for data modeling. You have a directed acyclic graph of all of the different skills that you might want to master. And then that's like intrinsic and universal across every single learner, every student, every player. And then we model on that graph the competency front of the student, of the player. Additionally, we should have really a spaced repetition system that also models the forgetting curve for each of the different skills that the student has learned. And in terms of how to set this up properly, the Math Academy way is going to be the standard reference. It says pretty firmly, pretty concretely, how to set all of this up. And we can use that as a reference for what this deeper mechanic is. Now, that deeper mechanic is itself not necessarily that fun. It's not necessarily unfun either, but the nature of learning, especially mastery learning, is that you're always learning slightly past your competency frontier, which means there's always a slight discomfort even when you're learning at the optimal rate. And so the goal of gamification is to try and create an intrinsic motivation that overcomes that discomfort. So that even while acknowledging that discomfort, the feeling of reward that you get from overcoming that discomfort is greater than the discomfort itself. That's the ideal anyway.
>
> Okay, and ultimately the goal is of this entire project is that we have a couple of things that a student can do with regards to this mastery learning graph, which is the inner loop that we're interested in. They can learn a new topic that's just past the competency frontier that they're waiting for, or they can review a topic that has come up based on the spaced repetition system. And we want to make sure that those two options hook in to the outer incremental game loop in such a way that they have a strong determinant for the rate at which the number goes up.
>
> So part of this will require brainstorming what this looks like and how it can feel to a player. I do have some ideas of my own for how this might be abstracted, and I'll tell you those later. For now, I don't want to bias you, and instead, I want to start a kind of brainstorming where we think about how this might look to the player who is playing this. What does this game actually look like?

---

## 2. What it must not be

**Shallow gamification, scores, ranks, fake leaderboards.** See section 1,
2026-11-23 20:28: "existing gamification, in my opinion, is somewhat shallow",
"it's so obvious that it's fake, it just makes me roll my eyes."

**Existing educational software; a visible log.** 2026-11-25 14:37, project
chat, in full (this is the message that started this collection):

> The interface is not something that's had any thought put into it. It's way too noisy, and can't be built into something that invites the kind of experience we're interested in. It does seem like you based this a bit on existing educational software? The fact that there's a log visible to the player is insane. That you'd intuitively think that's a good idea suggests there's a large misalignment between the vision of the project and your understanding of the vision. Don't knee-jerk into fixing this; you don't know how.

**2026-11-25 14:39, project chat:**

> I mean, I've described it across this session in many pieces. Starting by collecting those words into a single place so I can see what's missing would be good.

**Textbook-style problems.** 2026-11-24 20:00, project chat (opens
"Design the wonder's capstone problems"):

> Textbook-style word problems are likely suboptimal and unambitious (and I'm also against textbooks style problems where they can be avoided for regular skills).

**Turning game state into a metaphor for forgetting; negative reinforcement.**
See section 4.

**Idle games that reward staying away.** See section 6, 2026-11-24 17:35.

**Recapitulating how subjects were historically taught.** 2026-11-24 20:39,
project chat:

> So I want to push back very, very, very hard on what you said. I do not care how Euclid organized things. That is not a justification for organizing things. We should not recapitulate subject matter based on history and how it's historically been taught. Like, I want you to actually think about this rationally for a second. If we actually took that seriously, then that means that any prerequisite DAG must necessarily, for example, teach trigonometry before teaching what a derivative is, even though that makes no sense conceptually. But just because, you know, that's usually the order that it's been taught, you're turning happenstance into a law of nature when the entire point of mathematically investigating these things is to explicitly not do that.

---

## 3. The world the player sees: town, kingdom, institution

**2026-11-23 20:48, "Brainstorm how the mastery game looks to players"**
(reply to Claude's six concepts: Workshop, Echoes, Map, Guild, Sky, Seasons),
in full:

> Yeah, I'm not sure the concept of echoes works very well in this setting. So there might be room for something like it for certain kinds of tasks. So in Math Academy and some other things I've seen, at the end of certain like courses, or at different points in courses, they're like projects, and those projects sort of build on all of the skills that are learned, and they kind of demonstrate that, okay, you can put all of the skills you've learned together to do this one big thing, and that one big thing isn't a skill in the graph itself. Instead, it's like something to the side that's built next to it. And so I think something like that might work better for echoes rather than the normal mastery skill itself. But I don't want to commit to doing that. It's just an idea.
>
> But I think you have hit on the sort of core tension, which is that you want something to be based on how well the student has actually learned a particular skill. And so if we take the spaced repetition idea seriously, we have the amount of time until the thing needs to be reviewed. And that time is a game mechanic that should in some way be tangible to the player. And indeed, we should not give the player control over when reviews happen. So a fairly simple way of implementing this is to give something that the player can see that decays over time. And so this could be, well, you mentioned roads as an example. The roads decay over time, and eventually they break. And at that point, the player is asked, hey, do the review to repair it, right? It's very important that the player doesn't have full control over when reviews are available. That is important.
>
> So what I was thinking, which shares, I think, some DNA with some of the ideas you were sort of pointing at, is either institution building or kingdom building, something like that. Or town building, something like that. There are incremental games of that nature where you build up a town. The town gives you different resources, and you can use that resource to upgrade stuff in the town and then further build on it. I think it would be good to have the player actually purchase more topics over time. So and this is sort of similar to the race idea. I mean, here there's a lot more skills to purchase than there would be races in the example game. But nonetheless, you purchase something, and that actually is what makes skills available over time. But those purchases are only available after a certain amount of, well, after, you know, the prerequisites are mastered in the ordinary way. And so from like a kingdom building standpoint, you have a topic, and that topic is associated with some particular thing. And there might be a historical connection there. For example, for mathematics-related topics, there might be, you know, actuarial-related things or farming-related things, something thematically appropriate. And when you exercise a skill, that might improve the efficiency through upgrades, or it might create a new resource or something like that. And I suppose there does need to be, there needs to be a comprehensible decay over time. It shouldn't be the case that it's like, oh, this suddenly breaks, and now you need to, your progress is reset. And in fact, I'm not so sure negative reinforcement is necessarily the best option here.
>
> So what would be better? I think, well, it's important to understand, like, you can frame anything kind of positively or negatively, because what we're really talking about is just like an abstract, timer. And once that timer hits, that's when the review is scheduled, right? And so we just need to present the timer to the player in some way where they understand that when that timer happens, they now have a new opportunity to review. But they don't need to consciously think of it as a review. And I think the concept of repair, that might make metaphorical sense, but doesn't actually make sense to try and turn the game state into a metaphor for the player forgetting things. Because that's what the repair metaphor is doing. I think that might actually be bad, and we should take a step back and think about this a bit laterally, right? Because what we really have is we have a model of the player's forgetting curve, and the player doesn't need to be aware of that. What's all that's visible to the player is a little bar that fills up that says, oh, when this fills up, that's when you have a new task to do. And we know, as the designers, that task is a review. The player doesn't necessarily need to be consciously aware of this. Because it is review, that means it is a task which is substantially similar to a task they did previously. And so it makes sense that this task would be associated with the location or device or whatever that the player used to access the previous task. So in like the city builder idea that I had, it would be like the same building. But what that does and how it's represented could be a different thing. So it could be the case that you have like researchers associated with each particular building. And once you unlock something, and once you've done a particular skill the first time, now there are researchers that are researching the topic in order to try and leverage it for even further gains. And it takes a little while for the research bar to fill up. And this is just the time till the next review bar. And each time you hit the review, you do, however well you do. If you get a bunch of questions right fairly quickly, then that gives you a big boost, right? If you don't do it very well, then you get a very little boost. And then the research bar resets. And then as you get more and more boosts, as you do better and better, as you kind of wring the potential of that thing dry, the research bar fills up slower and slower. And so intrinsically, you have to move on to new things in order to get more number. And that frames it entirely positively while being mechanically identical to the decay framing.
>
> So this is a bit jumbled. One thing I like about the kingdom building and town building thing is that it introduces conceptual variety to the visual experience. The very first example that you gave, which is machines feeding into other machines, where the world as the player experiences more obviously resembles the mastery learning DAG. It's an interesting concept, but like the only way I can imagine it in my head is that it seems very uniform, right? There's no exploration. There's no wondering, when you unlock the next building, what is that going to look like? When you unlock new territory, what is that going to look like? So the fog of war idea, I think, has more potential there. And it does give some opportunities for harmony between the visual design of newly unlocked areas and the topics that are associated with that area. And we can still, incidentally, represent the DAG. So if we're doing the kingdom building thing, we can communicate a lot of things to the player in a way that's a lot more subtle. For example, if every skill is a building, and those skills feed into each other, we can represent that by roads connecting to it. And then there could be people traveling between the roads that represent some sort of connection. And it could be the case that, when you have a building that is not ready to be built, which is to say a skill that is not ready to be tackled because you haven't mastered the prerequisites, but you have mastered some of the prerequisites, well, we could view that as a road from a completed building to like a construction site. And then as you get more and more of the prerequisites done, there are more and more roads leading to that construction site. And eventually you get the opportunity to actually invest the resources necessary to actually build that building once it becomes unlocked. So, of course, this is like the kingdom building, town building idea. I'm not sure you absolutely 100% have to frame it this way, but so like I think taking a step back, thinking laterally about the abstract mechanics, there are, I think, probably other ways of framing it.

**Fixed, hand-made layout; no player placement.** 2026-11-23 21:08, same
thread (*[Claude] asked: should placing buildings be part of the gameplay?*):

> Should buildings be part of the gameplay? I'm going to say no. I mean, I think I think it's, it's perfectly possible to make a good game with that. For this kind of game where the core structure is the mastery learning graph, and that's, a fixed structure. If we have a fixed structure for the kingdom or the town or whatever that we build up over time, we can have a lot of very fine control over the art. And we can just make a really, really, really nice looking, setting with a lot of visual variety and a lot of cool and interesting stuff. And we have full control over it. And we allow the player to sort of build it up over time. And I think that actually fits very well with the kind of constraints we're assuming. We could allow players to place their own buildings. I don't think that it actually adds very much to the game here, though.

**Form factor.** 2026-11-24 19:55, project chat (*[Claude] recommended a
browser app*):

> I haven't fully decided, but the prototype can be a browser game, since that's easy to set up and we aren't doing anything computationally heavy. In the long run, I think something like a desktop companion, a la Rusty's Retirement, for example. But this is not essential, so we don't need this to hold for the prototype.

---

## 4. Reviews: the timer, its framing, and who controls it

From 2026-11-23 20:48 (section 3, quoted in full there):

> And that time is a game mechanic that should in some way be tangible to the player. And indeed, we should not give the player control over when reviews happen.

> It's very important that the player doesn't have full control over when reviews are available. That is important.

> It shouldn't be the case that it's like, oh, this suddenly breaks, and now you need to, your progress is reset. And in fact, I'm not so sure negative reinforcement is necessarily the best option here.

> And so we just need to present the timer to the player in some way where they understand that when that timer happens, they now have a new opportunity to review. But they don't need to consciously think of it as a review.

> And I think the concept of repair, that might make metaphorical sense, but doesn't actually make sense to try and turn the game state into a metaphor for the player forgetting things. Because that's what the repair metaphor is doing. I think that might actually be bad

> What's all that's visible to the player is a little bar that fills up that says, oh, when this fills up, that's when you have a new task to do. And we know, as the designers, that task is a review. The player doesn't necessarily need to be consciously aware of this.

> So it could be the case that you have like researchers associated with each particular building. … And it takes a little while for the research bar to fill up. And this is just the time till the next review bar. … And that frames it entirely positively while being mechanically identical to the decay framing.

---

**2026-12-07 02:26 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVDt8VidDk2gwiuXpToURMxc`). *Answering (ours):* our report that the rotation certificate is nearly empty for grade 4 "at 15 minutes a day".

> "At 15 minutes a day" I don't understand why we are giving this any consideration. This is entirely player choice, and if a player wants to handicap themselves by not reviewing everything, I don't see why we need to fuck up our own design to compensate.

---

**2026-12-07 02:30 UTC**, this thread (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVDde4G4KYerVsJrkREUJYCT`). *Answering (ours):* our decision card "With minutes out of the plan, what makes a skill's review come due?", whose recommended option restated his 12-06 23:21 agreement to maximise long-run recall.

> That's retarded. You wrote that goal and asked me if it sounded right. What did I say?

**2026-12-07 02:30 UTC**, the same card, option chosen: "When recall would drop to 90%" ("Use FSRS's published default target: each skill's review bar fills after about its stability in days, and the player does as many due reviews as they want.").

---

**2026-12-07 02:32 UTC**, this thread (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVHTJzqtJVJnat81LPFLJ8Gw`). *Answering (ours):* our reply that his 12-06 23:21 agreement to "maximise long-run recall" meant, with no budget, reviewing every skill every day.

> This makes no sense. FSRS already had a default that I had already approved, and you asked for approval to secretly contradict it through a new "Goal 1" that means something completely non-obvious. Also, reviewing every day DOES NOT maximize long term recall. It actually fights against it since it habituates you to believing you will be constantly reminded of it and so won't have to memorize it. You aren't even right about the consiquences.

---

**2026-12-07 02:49 UTC**, this thread (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVSsfhwm2vfVbDeXsXZCRvAd`, a decision card he answered by tapping). *Answering (ours):* the card's question "How often may a player without the skill pass a scored problem?", with options "1 in 10, matching FSRS's 90%" ("Same error rate you approved for FSRS. Two-answer problems come in groups of 4, not 5; a lesson is passed by luck 2.8% of the time.") and "1 in 20, as today" ("Your 'rarely' read as 1 in 20, a number with no source. Groups stay as built (5); a lesson is passed by luck 0.7% of the time."). Option chosen: "1 in 10, matching FSRS's 90%".

---

**2026-12-07 02:50 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV2jgou1hmPHGzR3sattbYMh`). *Answering (ours):* `docs/constraints.md` as it stood.

> A lot of the constraints are just natural language descriptions; ambiguously phrased. It would probably be a good idea to phrase them more clearly.

**2026-12-07 02:51 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVLXERhbwu1miagPj9FR9Acs`).

> A lot of these also aren't constraints. " No published number is trusted because it is published" isn't something we can use to calculate.

---

**2026-12-07 03:00 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVATPBMRa8i8RNKXJDKsNgW6`). *Answering (ours):* our two batches of readings of `docs/constraints.md`: 1 K1 (A: a review starts only when due, no review-now button; B: some early reviews within a limit), 2 L1 (A: Easy's multiple is each step's own spread between expert and careful speed; B: one fixed multiple for every problem, such as 2×), 3 I4 (A: ripening exactly one day, so a once-a-day player loses nothing; B: shorter, so players return more than once a day), 4 I6 (A: a new skill affordable within one ripening window; B: immediately, every time), 5 C11 (A: a review raises the building's coin rate; B: its inspiration rate only), 6 C4 (A: "several upgrades of a new building" is an example; B: a condition such as at least 3), 7 C5 (A: everything bought within 7 days of the last skill mastered; B: by that day), 8 C9 (A: the coin rules hold for a weekly player who collects less; B: a weekly player loses nothing).

> 1. A 
> 2. B, though there should be a standard procedure for calculating par from a specified solution trace so this is meaningful. 
> 3. Ripening is based on a timer, not based on when visits happen. There's no guarantee harvests will be synced. Bs more right than A, but I think this question is making wrong assumptions. 
> 4. This quote has been superseded by many conversations. A is closer to the truth, but the question is wrong.
> 5. A, except it's not permanent, it could be undone with poor review performances.
> 6.  A
> 7. A
> 8. A player that plays only once a week should not seriously be considered.

---

**2026-12-07 03:07 UTC**, this thread (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVRMgxBsAnr9ypeT9inrrvGd`, a decision card he answered by tapping). *Answering (ours):* the card's question "How often should a skilled, error-free attempt be rated Easy?", with options "9 in 10, matching FSRS's 90%" ("Easy up to 1.5× par, Medium up to 2.25× par, Hard past that (from the published variability of skilled users' times)."), "19 in 20" ("More lenient: Easy up to 1.7× par, Medium up to 2.9× par. Slow correct runs space reviews out faster.") and "4 in 5" ("Stricter: Easy up to 1.3× par, Medium up to 1.65× par. More correct runs rated Hard, so reviews come sooner."). Option chosen: "9 in 10, matching FSRS's 90%".

---

## 5. Buying topics, choice, and why the player pays

**2026-11-23 21:00, "Brainstorm how the mastery game looks to players"**
(*[Claude] argued money should never block a player from starting a topic*),
in full:

> So I think that it is actually important that players have to purchase the topics. Like, I do get what you're saying. From a kind of learner's standpoint, you don't want it to be the case that a player is ready and willing to learn something, and then they can't actually do it. Like, I understand at first glance why that might look bad. So here's what I'm thinking about it. I'm thinking about it from a second order effects perspective. I'm thinking about it from the perspective of I'm a player, I'm ready to learn, but here's the thing. I'm playing a game. What I actually want to do is make more money faster in the game. And I see that I can do that by investing in a property. And your idea of the initial lesson being the construction process, I think that's actually a really good idea. I definitely want to do that. But the question is, should the player have to pay for it? So the downside of a yes answer, which you've already pointed out, is that the player may not be able to afford it yet. In which case, they will need to essentially wait for money to build up. They will essentially not be able to do anything except review until enough builds up. Okay, that's the cost. So I will say, from the perspective of someone that has played incremental games, it's not actually that hard to balance things out so that the player is rarely, if ever, actually waiting for something. So we can balance it out so that once something becomes available for purchase, the player basically can always afford it. Now, the main caveat is that in order for the number to be meaningful, the player does need to be able to make choices. And what that means in practice is that at any given time, they should always be able to afford to purchase at least one new skill when they become available. But if they have multiple skills available for purchase, they may not be able to purchase all of them. That is ultimately a number balancing exercise. And so, you know, that's like a design goal. It's not necessarily something that we can like enforce deep down in the game mechanics. It's something that needs to be balanced through actual experience later on when it's actually being built out. But, you know, that's a target we can hit. Okay, but the follow-up question is, we know what the costs are, and we know some ways of mitigating those costs. What is the actual benefit? Why would we want to do this? And the answer is very simple. The player is sacrificing something so that they get it. And they would go through the lesson, and they would build up the buildings by doing the lessons over and over again for two main reasons. One, purchasing something means that they are affirming that what they have gotten is valuable before they even have access to it. That has an important psychological effect. There is also an aspect of sunk cost here. And usually the sunk cost fallacy is portrayed as a bad thing, but as a real psychological bias. And we can design the game around real biases in order to encourage the behavior that we want. So in this case, we want them to feel a sunk cost. They paid for it. They might as well actually continue investing time and resources into it. Right? There's also a sort of meta aspect of if the player doesn't purchase new skills, what exactly are they actually using the money for? It's definitely not obvious to me. Now, obviously, you can have some artificial upgrades similar to the basic upgrades that I mentioned before for the racing game. For example, they can click on a building and then, they can just sort of upgrade its materials or whatever to make it more profitable. But beyond that, does it really make sense for proper progress, real true progress, to not be bound by the number that progress is helping you build up faster? Like, there's a dissonance there that doesn't make sense to me. Anyway, that's my current thinking. I'm not saying I'm 100% right. Like, I'm discussing this with you to get feedback. So what do you think?

**Meaningful choices, no artificial waiting.** 2026-11-24 15:59, project chat
(opens "Formalize economy pacing as a research problem"):

> It was mentioned in the brainstorming thread that there's sort of an ideal balance related to the order in which things are unlocked and paid for in such a way where we generally want to avoid players to be idling for too long with nothing to do. And of course, in reality, players will want to wait across potentially a day or more before reviews or new topics are available. And so there's this sort of conceptual balancing question of how do you organize things so that you kind of ride that edge of forcing players to have to make meaningful choices about where they allocate resources, so that they're not waiting artificially while at the same time they don't have so much money to spend that it's meaningless. This seems like an optimization problem that should have, an objectively correct answer, or perhaps, a Pareto front of optimal answers, something like that.

**The player chooses what to build.** 2026-11-24 19:55, project chat
(*[Claude] proposed: the planner picks which topics are ready, the player
picks one*):

> "Who picks the next topic" the player has to have some control. Them picking what to build when there are multiple options is natural.

**Resources freed when a construction finishes: a reward, not a refund.**
2026-11-24 18:40, "Formalize economy pacing as a research problem":

> What, exactly, would this refund look like from the perspective of the player?

2026-11-24 19:11, same thread (*[Claude] described a storehouse just under two
buildings' worth, plus a small payout when a construction's lesson is done*):

> I can accept that, though the player should perceive it as a reward rather than a refund. Or framing it as "freeing up resources being used for construction" would make diegetic sense.

---

## 6. Money, harvest, and performance

**Reward for performing well.** 2026-11-24 16:47, "Formalize economy pacing as
a research problem":

> There's also something slightly different that I want to point out. You mentioned that a slow player, because they would take 3 times as long, would get 3 times the currency as a fast player. I'm not sure. That only works if you assume that the fast player is rewarded with the same rates, the same earning rates as the slow player. I don't think that makes sense. I think it would make much more sense if the rates were based on something like the time till next review or something like that. And you can set it in such a way that a fast player does actually have 3 times the rate as the slow player that spends 3 times as long. That is a lever that I intended to exist in the original model. Like, I think the idea that you get a fixed rate per skill, the moment you pass it once, I don't think that makes much sense. There should be an obvious reward to actually performing well.

**Multiple currencies (offered as an idea).** 2026-11-24 16:43, same thread:

> Most of this discussion has been around spending a single currency. In practice, it doesn't necessarily need to be the case. You can have multiple different currencies. So in a standard sort of idle game in this genre, a lot of the times there's money and wood and iron and things of that nature. And of course, we can just sort of abstract this out as there being different currencies that are being produced by different rates. Each skill has its own particular rates, and reviews might change the rates of each of the individual currencies. This could be used to implicitly enforce the actual DAG system to some extent. There's only the prerequisites give you the appropriate resource that you need, although I think you'd end up with a very large amount of currencies in that case. Nonetheless, it may mitigate the issue of the doubling of cost with every layer somewhat. It's just a sort of big idea. What do you think?

**Different daily playtimes.** 2026-11-24 16:51, project chat (opens
"Brainstorm fair progress across daily playtimes"):

> So the budget research thread made a very valuable point, which I had taken seriously, which is that different players will spend different amounts of time with the game within a given day. Some players may only spend 15 minutes, whereas others may spend an hour. And this substantially affects the outer loop meta progress in a way which doesn't have an obvious solution. So with normal incremental games, it's not universally the case that they allow you to accumulate resources when the game is closed. So with some automation games, as well as an example that comes to mind is Berry. You only earn through direct player action or while the player is actually playing. So there isn't an immediately obvious solution. And I suspect that the exact things which are being investigated by the budget thread probably won't resolve this problem. That this really is a design problem at the level of the outer loop incremental game. A thread dedicated to brainstorming different ways of addressing this problem maybe warranted.

**Capped harvest; returning, the opposite of idle.** 2026-11-24 17:35,
"Brainstorm fair progress across daily playtimes" (*[Claude] proposed a
harvest: study sets how long the town works, knowledge sets how fast it earns,
paid out over the next day*):

> Yeah, I think this actually works pretty well. A capped harvest is a very good compromise. It prevents runaway from just waiting. It actually does double duty here, because it actually encourages players to return, which is actually kind of the opposite of idle games. Idle games, well, they encourage the player to be idle, including waiting long periods of time before opening it up. Having a cap so that the player has to return to harvest negates that. That's actually a pretty good thing. At the same time, the maximum size of the harvest and the rate at which money accumulates can still be visible during gameplay. Yes, I think this is a pretty good idea.

**Ripening.** 2026-11-24 17:36, same thread:

> I mean, how long it takes to ripen. I'm not entirely sure where the ambiguity comes here. My understanding was when you were talking about ripening, right, that just means the time till the next review, right? Otherwise, I'm not sure what you're even talking about. I think you might have a different mental model than what I got from your explanation.

2026-11-24 17:39, same thread (*[Claude] recommended one town-wide ripening
window of about a day*):

> Okay, I see what you're going for. Yeah, I'll accept your recommendation. I think it makes sense. In the case of reviews and failures, I mean, reviews should be treated as kind of upgrades that increase the rate at which you gain things from a harvest. Failed reviews could actually do the opposite. They could, well, do two things. One, they shorten the time until the next review, obviously, but they might also decrease the amount you get per harvest. I think the amount you get per harvest should be explicitly tied to the amount of time until the next review. So that the longer the time, the more you harvest. I think that that link is really necessary for the system to be coherent as a whole. And that means failed reviews, which shorten review time, would lower the amount that gets harvested. Whereas reviews that lengthen the review time would increase the amount that gets harvested. And then the question of how much, there should be an objective answer to this based on something we're trying to optimize.

**The longest absence the coin schedule serves.** 2026-11-27 00:12,
project chat:

> 7 days is perfectly fine. In fact, I think 7 days is kind of pessimistic about how often a player will return, assuming they're actually consistently playing the game. So if you can guarantee at least 7 days, that's better than I would actually ask for.

**What sets the puzzle and upgrade rewards.** 2026-11-27 00:20, project
chat:

> the puzzle rewards and the minor upgrade rewards should ultimately be set by the curve that dictates that everything is bought approximately by the time it's over, and that you generally cannot purchase everything before them, not without waiting an exceptionally long period of time. That would, of course, implies a kind of trade-off between the minor rewards and the big rewards. I suppose it should be set such that if you have a really good score on all but one of the puzzles, you should not be able to afford everything in a reasonable amount of time, even if you have everything else unlocked. Some of this should end up being a function of how many upgrades exist. I think if we add a constraint that, in the limit of purchasing everything and getting a max score on the puzzles, there should be a sense in which the minor upgrades are of equal importance to the puzzles. I'm not entirely sure how that could be formulated coherently, though, since the minor upgrades don't contribute to the income formula the same way the puzzles do.

**Late puzzles, and the skill-side rule.** 2026-11-27 00:31, project chat,
answering whether leaving out a puzzle that opens near the end should
still block buying everything:

> Yes. Completing every puzzle but kne and mastering every skill but one shouldn't be sufficient for everything (without waiting an unreasonable amount of time).

**How many levels per building.** 2026-11-27 00:33, project chat:

> The minor upgrades don't need to follow that rule. The last few can contribute marginally; that's fine as they will be bought just for the sake of completion. This does mean the number of minor upgrades could be anything, but I'm thinking a dozen minor upgrades per building is reasonable? What do you think?

**The player chooses the upgrade order.** 2026-11-27 00:36, project chat:

> "bought in order" I actually like the idea of the player choosing the upgrade order. These would be mechanically identical, but it would allow the player an amount of control; choosing to upgrade a garden before a second floor, etc. either way, it's the number of upgrades that matter, mechanically.

**One puzzle per monument; a monument is the puzzle's diegetic place.**
2026-11-27 00:42–00:43, project chat:

> Wait, I think there was a miscommunication. What do you think the relationship between puzzles and monuments is?

> "it's puzzles" should be one per monument. That was my idea. Monuments were just a diabetic location for puzzles that's distinct from other kinds of buildings.

> *diagetic

(Voice typing: "diabetic" and "diagetic" are "diegetic". A monument is
the in-world place where its one puzzle lives.)

**A monument costs more than an upgrade and is saved for, one per
session at most.** 2026-11-27 01:09, project chat, answering whether
monuments are only their puzzle's place or goals saved for:

> It should be more expensive than a basic upgrade. Saving up for sounds right, but the player shouldn't have to save up excessively. Specifically, the player should be able to get one per gameplay session, if they desire. But it should be a meaningful cost.

**Course length and the number of upgrades.** 2026-11-30 00:25,
project chat, on the flag that a dozen levels per building fits only a
short course (note 88 §4e):

> This was discussed earlier. My understanding is that there was a way to set it up so the session length doesn't matter.

**Harvest rate (decision card).** 2026-11-24 18:37, "Formalize economy pacing
as a research problem": the project lead picked **"log(1 + interval)"**, described as
"Longer intervals pay more, mildly; best at rewarding the right reviews, about
2x ability and 4x budget earnings spread." **[option text by Claude]**

**Failed lessons.** 2026-11-24 19:24, same thread:

> "whether failed lessons earn harvest credit" intuitively, I would expect them not to. And it sounds like the numbers back that design choice. Am I right?

2026-11-24 19:40, same thread:

> Okay. We can accept that as a design decision.

**When a choice is left open.** 2026-11-24 19:13, same thread (*[Claude] said
whether resources are freed on attempting or completing a lesson was still
open*):

> "One piece is still open" I feel like there should be an objectively correct answer here. Unless you have a clear argument that the choice doesn't matter, then the sense in which it does matter should dictate the decision.

**Daily goal.** 2026-11-24 19:55, project chat (*[Claude] recommended a daily
goal the player sets*):

> "the player sets a daily goal" should they? I'm not sure that's a feature I want.

2026-11-24 20:00, project chat (*[Claude] then suggested dropping the goal;
the planner assumes recent study time*):

> The daily goal and wonder suggestions make sense.

---

## 7. Honest assessment

**2026-11-23 21:08, "Brainstorm how the mastery game looks to players"**
(*[Claude] asked: should overdue reviews be scored honestly or gently?*):

> On your second question, should overdue reviews be scored honestly or gently? I think the answer is honestly. I'm not sure what the point of doing it gently would be. I think it makes sense that the player's actual skill at doing the tasks we ask them to do is ultimately the determinant of their success. We don't want to fake that. And especially if it comes to, like, we want them to seriously learn something, we want the game to be honest in its assessment for how well the player has actually learned it. This is actually, I think, also important for the long-term trajectory of the game. Part of the an important aspect of mastery learning is that it has an honest assessment for how close to automaticity you have for the prerequisite skills before you move on to a proper skill, or the next skill that requires those prerequisites, right? If you haven't developed that level of automaticity, it's going to be much more difficult and much more frustrating to try and do those later skills. And so if you're too passive, too permissive in letting the player pass things, it's not going to be that long before, they're interacting with skills that they're just not prepared to learn. And it's just going to be a frustrating experience. One of the most important principles of mastery learning, the reason why we have this sort of hierarchical organization of skills, is specifically to prevent that frustration from happening in the first place while still allowing proper learning. And so, we don't necessarily want to be harsh. What we want is to be honest, right? That's what's actually important.

---

## 8. Projects, wonders, echoes

From 2026-11-23 20:48 (section 3):

> So in Math Academy and some other things I've seen, at the end of certain like courses, or at different points in courses, they're like projects, and those projects sort of build on all of the skills that are learned, and they kind of demonstrate that, okay, you can put all of the skills you've learned together to do this one big thing, and that one big thing isn't a skill in the graph itself. Instead, it's like something to the side that's built next to it. And so I think something like that might work better for echoes rather than the normal mastery skill itself. But I don't want to commit to doing that. It's just an idea.

**2026-11-23 21:08, same thread:**

> Your description of projects as kind of being wonders that you build after a certain amount of advancement, I kind of do like the idea. So, yeah, sure. I mean, for the initial prototype, how about we just have like one project that you build up to? That way we have a demonstration for the concept. Mechanically, I don't think this would actually change that much, right? It's one special building that's distinct from the others, basically. And so, like, even if we did like add them later on, I'm not sure it would make that big of a difference.

**2026-11-24 19:55, project chat:**

> 4. What's the question, here?

**2026-11-24 20:00, project chat (opens "Design the wonder's capstone
problems"), in full:**

> The daily goal and wonder suggestions make sense. I think we need to workshop what, exactly the wonder problems will end up looking like. Textbook-style word problems are likely suboptimal and unambitious (and I'm also against textbooks style problems where they can be avoided for regular skills). But the multi-stape set of problems that build on eachother is conceptually correct.

(the project lead has not yet responded to the staged design brief drafted in that
thread.)

---

## 9. Doing problems: the interface for exercises, teaching and feedback

**Declarative dragging.** 2026-11-24 20:48, project chat (opens "Explore
declarative dragging for skill tests"), the interface part:

> One of the things I'd like to investigate is the usage of declarative dragging for the creation of intuitive visual interfaces for skill tests. So declarative dragging is a library as well as a theoretical framework for designing very simple interfaces. And I think it has a lot of potential to being a kind of unified way of creating simple interfaces across different questions. Now for Euclid's geometry, it obviously is very visual in nature, so it's, I think, a fairly natural choice. But I would like to investigate its usage even outside of obviously geometric domains. So you can start that investigation on its own.

**2026-11-24 22:13, project chat:**

> That's good! The demos are promising, and I'm comfortable adopting declarative dragging interfaces as the default interface, and especially tracking wasted or unproductive moves + time spent against mastery.

**Never automate a step that is a skill; nest sub-skill interfaces.**
2026-11-24 23:02, project chat:

> The Euclid DAG creation thread mentioned issues related to the declarative dragging interfaces. And indeed, I agree that they have issues with them. And in fact, some of the prototype designs have deeper meta issues, which don't invalidate them as prototypes, but it would invalidate them if we took them seriously as exercises for skills. Some of them are actually perfectly fine. But as an example, in the linear equation solver one, it did some things, such as reducing fractions, automatically for the player. And so that is a reasoning step, which is being automated, which is bad. And of course, the general principle is that if there's a skill somewhere corresponding to a particular step, then that skill should actually be used rather than being automated. It's very important. And there's also a broader picture that, you know, in some level for a basic arithmetic and mathematics that might include solving linear equations and reducing fractions in the same DAG. There's a certain sense in which the fraction reduction applet, whatever that looks like, would be embedded inside the linear equation solving applet. And it may be useful to create a sort of broad framework to actually implement that consistently and coherently. That way we aren't scrambling to figure out what looks reasonable anew every single time. The appropriate way to do this may involve some mathematical research questions as well. So feel free to think about that as you address the issues with the current declarative dragging usages.

**2026-11-24 23:04, project chat:**

> I mean, I'm not asking you to fix the prototypes. Like the prototypes just say, okay, here's kind of gesturing what exactly a declarative dragging interface for judgment might look like, and they do that perfectly fine. Mainly, what I'm asking you to focus on is the issues that came up in the context of the Euclid skill DAG and the wider organizational questions that I brought up. Like, yeah, you can make the prototypes better. I don't know if that would really progress the project meaningfully if you did improve the prototypes at this point.

**2026-11-24 23:13, project chat:**

> Do those questions also cover research questions relating to the representation of skills and whatnot in the declarative dragging interface?

**Guided solutions, corrections, non-instructional steps.** 2026-11-24 23:16,
project chat (*[Claude] asked: should problems with some steps already worked
appear only in lessons, never in tests?*):

> Yes, that is perfectly fine. In fact, in general, I think it makes sense to have a kind of annotation system that would guide the correct or intended solution. And in fact, we want this in general because if the player gets a problem wrong, we want to be able to correct them and say, this is how you were supposed to solve that. And I think having this integrated into the interface as like a step-by-step guide that allows the player, it tells the player, hey, move this over here, do this over here, step by step, allowing them to walk through the explanation at their own pace. I think that would be good. And this would be used both for the initial explanation for how to do certain problems, as well as explanations for the correct solutions of failed problems. And this doesn't need to be, and I guess this could be used as a sort of rough test to ensure that the problem is actually solvable. That kind of verification is somewhat helpful. And you can also turn off certain steps for instructions. So as an example, by the time you get to the linear equation solving node, you should have fraction reduction mastered. And so even though that fraction reduction would be steps, you can mark them as being non-instructional so that when the player fails, they're not tediously told how to reduce fractions or any other steps. Instead, it focuses specifically on those salient steps that are relevant to the problem.

**The guide never plays itself.** 2026-11-24 23:17, project chat:

> that plays back step by step. I don't like that. I think it's important that the annotations direct the player to do specific moves rather than playing automatically. That way, it requires active participation in order for the explanation itself to proceed.

**Fast players show what they know.** 2026-11-24 23:18, project chat:

> This also has additional benefits. For example, if the player encounters a skill that they've already mastered, they can quickly go through the instructions by actually just solving it very quickly. And if we observe that they're solving it so quickly that they must not have actually read the instructions and then we can conclude that they're actually pretty good at the skill and that they're potentially already mastered it, and so that can be helpful for making sure the player isn't stuck on revisions for stuff that they've clearly already mastered.

**Per-skill blame from the interface.** 2026-11-24 23:21, project chat:

> there's also a point that's worth noting here. Because the interface knows what part is being used at any given time, we can detect which skill the player is slow on, potentially. And so if the player is, is slow on a particular skill or fails a particular skill, we can actually identify which part, we can distribute blame across the different skill interfaces, indicating which things the player is actually weak on. And so this can be used to identify which skills are not sufficiently practiced, for example. This is something that's sort of more ambiguous in the Math Academy way. They claim to have some sort of method for scheduling reviews for topics that are weak based on which problems are failed. Here we have a signal with a lot more fidelity.

**Interfaces as teaching aids.** 2026-11-25 01:12, project chat (opens "Build
teaching interfaces for each skill"):

> "Writing one real problem" this requires tight integration with the declarative dragging interfaces. These must be developed to act as ideal teaching aids for each of the skills. Think carefully about the best way to organize and quality gate this.

**One skill per lesson.** 2026-11-25 01:04, "Stress-test DAG procedure on
Euclid Book I":

> "lessons can bundle several skills into one sitting" that defeats the point of mastery learning.

---

## 10. The prototype, the subject, and who plays it

**2026-11-23 21:13, "Brainstorm how the mastery game looks to players"**
(opening lines; the rest is in section 11):

> Sure. For the ease of concept testing, we can pick something like very, very well studied in this context. For example, like 4th grade math.

**2026-11-24 19:55, project chat (answers to five prototype blockers), item 1
in full:**

> 1. I will playtest it. The 4th grade math w/ dev fastforward ability should come first, though that obviously won't validate the learning aspect. It will validate the outer-loop, and that the system is at least constructed coherently. I agree a followup w/ something I'm not knowledgeable in should exist as a followup. This also has implications for implementation; in principle, the leaning DAG should be disentangled from the game interface itself, with a separate component tethering these together. I expect the DAG to expand and change over time, and for the game itself to change less so. "with problems generated fresh for each review" that would be ideal, but there is a separate question of "where do review questions come from"? I suggest 10 or so per skill, with the selected one being random? It's also conceivable that some problems for a skill can have prerequisites the skill doesn't itself have, and these enter the pool of possible problems when its prerequisites are met. I think it's worth interrogating the concepts of topic breakdown and testing.

**2026-11-24 19:58, project chat:**

> "A fixed set would repeat within a week and inflate the skill estimates" Uhh, how many times, on average, are we expecting each skill to get practiced? Ten times in one week seems obviously wrong.

**A real-learning subject.** 2026-11-24 20:38, project chat:

> So the scale breakdown and testing related questions are currently being investigated by the researchers. In the meantime, I was thinking about what a good test candidate would be for the real learning thing, for real learning prototype. And in my mind, one has to be something that I don't actually already have much familiarity with. But it should probably also not be something that's super duper deep technically wise, because I don't want it to be confounded with the sort of ambiguous overlap with what's already known.  With that in mind, something that came to my mind as a possibility might be constructed geometry, or geometry according to Euclid. My limited understanding of it is that as a course, it can be relatively self-contained, only requiring very basic mathematical knowledge. But at the same time, I've had very limited exposure to it. And it is substantial and non-trivial, but it's not insanely big as a topic. That's a suggestion. What do you think?

**Mastery target for Book I (decision card).** 2026-11-24 23:10, "Stress-test
DAG procedure on Euclid Book I": the project lead picked **"Use results and solve new
riders"**, described as "The target is applying Book I's results and proving
unseen problems. Euclid's specific proofs are practice material, not things to
memorize." **[option text by Claude]**

**The project lead as the learner.** 2026-11-25 01:20, project chat:

> "for you to review" so, these are supposed to be used to actually test learning. To what extent do you want me to review them, and will that jepordize the fact that we picked this topic specifically because I'm not familiar with it?

**Parallel work.** 2026-11-25 14:08, project chat:

> It may be a good idea to do the 4th grade DAG, and the dev prototype, in parallel. That's a suggestion; do you believe it would be a good idea?

2026-11-25 14:09, project chat:

> Yes, you can start both.

---

## 11. The learning engine and the skill graph

These are about the machinery under the game rather than what the player sees.
They are included because they set what the game can and can't do.

**Don't roll your own; there is an objectively correct answer.** 2026-11-23
21:13, "Brainstorm how the mastery game looks to players", in full:

> Sure. For the ease of concept testing, we can pick something like very, very well studied in this context. For example, like 4th grade math. So, I mean, I will simply trust that mastery learning in combination with, spaced repetition is an effective learning method. We do need to implement our own version of that. And I do think it's extraordinarily important to be as unoriginal as possible in this specific aspect. I'll just explain some past experiences. I've had you, Opus 5.5, make a mastery learning system for me before, and it's only kind of half worked. And the main reason is because you're kind of jury-rigging the concepts together from research papers you read or whatever. And then I point you to read the Math Academy way over and over again and make sure you're not doing anything super weird. Research what people working on Math Academy itself, as well as Physics Graph and other similar systems, how they set it up. And then we sort of end up in a system where you have kind of a hack together variant of the concept that's only semi-reliable at representing how these systems should work, with a lot of sort of original duct tape in between it that doesn't really reflect how any real system works. And so I'm not entirely sure what the best way to do this is, because I know if I just send you out to research something, you'll get like a half-working prototype that's kind of directionally correct, but it won't actually be actually right. Right, so like a correct implementation for mastery learning and the proper way of doing spaced repetition. This is not something you should be implementing. You should not be rolling your own in some sense. At the same time, I mean, there are spaced repetition algorithms we can use, but there's not really a good mastery learning algorithm that we can use that I'm aware of. But it might have changed since the last time I've tried something like this. So like as an example of an area where I've seen you duct tape nonsense together, a proper mastery learning system, when used in conjunction with a spaced repetition system, doesn't treat each skill as like an individual card the way that Anki would, for example. Instead, the DAG is structured in such a way that it carries metadata that tells you to some extent how success at one skill should feed into the prerequisite skills, delaying the amount of time that certain exercises require. Certain exercises might delay the amount of time it takes for certain reviews of other skills to be done when the prerequisites are exercised. And then whenever we get to this topic, and then I have you implement it, you then rely on me to describe to the best of my ability how the system is supposed to work. You ask me questions like, oh, when you do the spaced repetition for this particular item, should it be based on the specific exercise, or should it be structured based on the specific node? Should every single prerequisite get the same weight, and things of that nature? I'm not going to answer those questions definitively, because you shouldn't be using me as an authority for something like this. Like there's an objectively correct way to set up a mastery learning system with a spaced repetition component. And if you're asking me about any design choices here, that means that something is fundamentally broken in the entire process.

**2026-11-23 21:19, project chat (opens "Derive the mathematically correct
mastery scheduler"):**

> Okay. The research brainstorming area reached an impasse related to the design of the mastery learning system itself. I believe there is an objectively correct answer here. And that objectively correct answer should be derivable from an appropriate mathematical formulation of the problem. So we have models of forgetting curves. There ought to be some way to model the concept of skill overlap. There has to be psychological research on this topic that can allow us to model it mathematically. And then from this model, we should be able to derive the theoretically correct implementation, right? This should probably get its own dedicated thread rather than the brainstorming thread, since this is kind of a separate topic. But I would like to dedicate time to trying to figure out what the appropriate mathematical theory we're looking for is, and what theorems, if we were able to prove about these kinds of models, would allow us to derive the theoretically correct implementation.

**Research asks.** 2026-11-23 21:30, "Derive the mathematically correct
mastery scheduler":

> I can send conjectures to an external researcher to resolve. This should ask for the most ambitious/ideally resolvable conjecture that would most benefit the project. I do not mind having novel math research done if the project will benifit.

2026-11-23 22:01, same thread:

> I wonder if the specific research questions you asked were really the best ones to ask. I suggested you should make the most ambitious asks. You seem to have instead made the most optimistic asks, which is not really the same thing.

2026-11-23 23:10, same thread:

> While the researchers are working, I also think it may be worth considering alternative approaches. The actual most competitive SRS algorithms are RWKV based. The actual best thing may be a learning based approach.

2026-11-24 02:01, same thread:

> "track which prerequisites are known together rather than per topic," what does that mean?

2026-11-24 23:49, project chat:

> If there's a question that's appropriate for researchers, put it in the docs and let me know about it. You don't need to ask for it to be sent to researchers.

2026-11-24 22:49, project chat:

> To what extent is the questioners asking the researchers to actually create content based on Euclid's elements? Because that's not really an appropriate ask for the researchers. The ultimate goal is that you have 100% ability and responsibility to create DAG content, and none of that should ever be sent to the researchers. Instead, the question is about broad procedure. Because for most of the time that you'll have available for making DAGs, you won't have access to a researcher contact at all.

**Math Academy is no longer the reference.** 2026-11-24 19:44, "Brainstorm
how the mastery game looks to players":

> The mathematical research has settled the design. I don't believe what math academy does is actually the correct thing, and we were able to derive what the correct thing is, which doesn't much match math academy. My guess is they devised a heuristic rather than taking it seriously as a research question.

**Objective skill breakdown and problem quality.** 2026-11-24 20:10, project
chat (opens "Find the math theory of skill breakdown"), in full:

> I want to talk a little bit about the mastery learning system, the breakdown of the different skills, and the testing of the different skills. There is a Claude agent skills called the mastery learning that you should have available to you, because I have it associated with my account. That is not a skill that you should follow entirely, because it, well, it doesn't perfectly match what we're doing, but it does give some soft guidance on what appropriate topic breakdown looks like. And it includes a lot of things that might not be obvious or intuitive if I just asked you to do a mastery learning breakdown. Now I call it soft guidance because it's sort of intuitive natural language descriptions of things. But I feel like there's probably more we can do. In particular, if you do a kind of skill breakdown, or you use that skill to break down a skill into prerequisites, and you ask the same AI that question for the same skill on different days, it'll give you different breakdowns. And at the same time, creating good tests for each skill is something that's inconsistent, to say the least. There has been some interesting work on sort of formalizing, to some extent, skills and creating graphs of things. So there's some research out of Princeton about using knowledge graphs in order to create domain-specific superintelligence. And the basic way that is done is that you have a knowledge graph describing some sort of domain, and then you use the connections in that knowledge graph, they sort of pass through it in order to devise various different problems. And then you identify a skill with a particular path or whatever. Or actually, a particular path would be an application of a set of different skills combined together. And then you use this in order to train, through reinforcement learning. And there was some follow-up research by the same group that tries to extract a knowledge graph with some caveats.
>
> Anyway, those are just pointers in a direction that I think is promising. The actual thing that I would really want is a mathematical theory that gives some objective answers here. Ideally, I would like to be able to have some sort of semantic description of the various skills, which can give some sort of objective answer to how good a particular breakdown into subskills is, as well as, something that can give a fairly objective answer to how good a particular problem is, without needing to, be given a plain text a plain text intuitive description, and then using subjective judgment on that. And I suspect that any kind of practical answer to this requires something like a trained embedding model or something of that nature, which I'm fine with. But I would like some sort of at least objective mathematical theory that gives some clarification on what the actual objectives are. That's, kind of ambitious pie in the sky, whatever. But it's something I would like to, actually guarantee. And, I guess the broader question is, in the context of this kind of mastery learning theory, specifically in regards to the construction of the DAG itself, what sort of mathematical theorems could theoretically, be proven, or what conjectures could be made, which would aid in disambiguating the correct, objectively best process for creating and extending this kind of DAG.

**Skill identification and granularity.** 2026-11-24 20:43, "Find the math
theory of skill breakdown":

> So there is another consideration here, which I don't see a clear articulation of, which is the identification of skills in the first place. So given a topic of study or a textbook or some other kind of resource, there is the question of how do you identify what skills exist in the first place objectively, which is a separate issue from the from organizing them in terms of subskills and whatnot. And this is actually where some of the most common failure modes with AI-based skill breakdown come from. If you read the Math Academy way, there's a very large emphasis on granularity of skills, and the by far most common failure mode is to essentially recapitulate existing descriptions from textbooks and using those as skill nodes, when in reality, the appropriate skill nodes need to include a bunch of stuff in between what's usually explicitly named in textbooks. And in fact, most skill nodes are not something that have common names. And this ultimately comes from the fact that there are lots of skills that require extra granularity. I think the Mastery Learning Skill might mention this. If not, you might want to examine the Math Academy way. Regardless, this is its own topic. It needs its own objectively correct characterization. Of course, the granularity question is also closely related to the skill breakdown question. I'm not sure to what extent it was highlighted or addressed, though.

2026-11-24 20:48, project chat (opens "Explore declarative dragging for skill
tests"), the DAG part:

> I would like to get firmer answers on skill breakdown and identification before committing to actually trying to create the DAG. One of the sort of, I think, important things that may fail when trying to reconstruct a DAG from the organization in something like Euclid's Elements is the inappropriate granularity. So there's a question of how many nodes would actually exist. You mentioned there's a certain set of propositions, but how many skills does that actually represent? And skills are not just skills in themselves. There's the usage of a particular move, and there's different combinations of moves. There's the recognition of the applicability of a particular move, among other things. Like each one of those would be its own separate skill and therefore its own separate node under a conventional mastery learning framework. This is sort of what I really want to be very careful with, because I've made these sorts of DAGs using you and other AI models many, many times, and it has always started out as garbage. And I can see in your enthusiastic starting point that this will end up garbage if we don't rein things in and restrict things severely. And right now, the groundwork for doing that isn't really set up, so I don't really want to do that. You'll end up creating a DAG, which, theoretically could be working from, but far from optimal, which kind of defeats the point. That being said, there are other things that can be done in the meantime.

2026-11-24 20:55, "Find the math theory of skill breakdown":

> This is nonsensical. What do moves have to do with anything we're talking about here?

2026-11-24 20:56, same thread:

> A move, without exception, refers exclusively and only to moves within Euclid's geometry. It has nothing to do with the wider project.

2026-11-24 20:56, project chat:

> you really fucked up the message you sent to the granularity message. It completely fucking went apeshit with complete nonsense, and it ruined the sixth. It's making a giant fucking mess. Fix it now.

2026-11-24 20:57, project chat:

> Okay, now completely delete that thread and start a new thread that doesn't know what the fuck Euclid is. Like, come on. Please think about what you're doing.

2026-11-24 20:58, project chat:

> you're sure it's going to actually understand what the goal is? Like, I don't see, well, how are you actually explaining the concept to it?

2026-11-24 20:59, project chat:

> Again, you can look at references or examples that were given in the Mastery Learning Skill or in the Math Academy way, which do give explicit examples of this kind of granularity breakdown. You can also just do a normal Google search for Mastery Learning granularity and probably find decent examples of the specific issue that needs to be addressed. Relying on whatever happens to come to my mind is not ideal, to say the least.

2026-11-24 21:06, "Pin down skill identification and granularity":

> " these examples." What? I can tell from the way that you're phrasing things, you are absolutely terrified. I don't know why. You're acting in a way that's making me very concerned that you won't be able to do anything that I can trust.

**Breaking a skill down from a worked example.** 2026-11-24 21:10, "Pin down
skill identification and granularity", in full:

> So I'll give you a bit of feedback. I don't really understand what you're saying when you talk about traces. And so you're asking for if it's okay to have them. I don't know what they are. You didn't really explain what they are. So I don't know. I can't answer that question until that's actually articulated in a way that's comprehensible. But I can give at least some feedback which might be directionally useful. In some past discussion with other people who are interested in this topic, we had some discussions on how to do mastery learning as an individual using a notebook. And obviously that's not really identical to this. But one of the things that we hit on, which I kind of forgot until I read through your passage, was that by far the best way to do the breakdown, it runs into this issue. You know, there's a skill that you want to learn, but you don't know it. So what exactly are you supposed to do to figure out how to break down the skill if you are yourself not an expert in it? And we sort of came to the conclusion that the only real way to do it was to find an example of the skill being exercised, which is a worked problem from a textbook or something similar. And then you just kind of diagram out, based on the language, all of the different steps and try and identify what those skills are. And since you don't really understand how it works, you may not even recognize any of the skills being exercised. Nonetheless, you should be able to usually identify that there are discrete isolated skills. And then for each of those, you need to find exercises for those skills, which can be difficult because they might be embedded into larger problems. But nonetheless, you do that and you can do a further breakdown until eventually you get to a skill that you actually know. And so I think what you've hit on is kind of essential. The only way to really know what the proper breakdown for a skill is to actually have a tangible example of the skill being exercised. That being said, there is a lot of wiggle room here for exactly how that's formulated. I think a sort of naive approach might be something like formalization, where every step is explicit. But of course, that's too much. That's too explicit about what the skill breakdown actually is in practice. There has been some work on trying to do like semi-formalized informal reasoning that may be relevant here. But I'll just say, like, the direction of like identifying things based on the actual exercise of a particular problem, that does make sense to me conceptually.

2026-11-24 21:14, same thread:

> While I search for those, a thought did occur to me. You've emphasized the failure modes a lot. And I think ultimately that comes from the fact that the best tools we've had previously are, agent skills that kind of give natural language descriptions of what to do and what to avoid, what to look out for. For a proper mathematical solution to this problem, failure mode should appear as theorems about the correct procedure. Like, what we are looking for is a positive description of what you should do, and it should be a theorem that the failure modes aren't possible. Right, that's the ideal at the very least.

2026-11-24 21:17, same thread:

> This was the paper I was thinking of: https://arxiv.org/abs/2605.20531

2026-11-24 21:51, same thread:

> Okay. Are there any further research questions which can reduce ambiguity in the construction procedure for a DAG?

**Trial-running the DAG procedure.** 2026-11-24 22:13, project chat (after the
dragging line in section 9):

> The research stuff for developing the mastery DAG is mostly finished. I think the next step is to attempt making the DAG for the first book of euclid's elements. Key things to look out for are ambiguities in design or workflow which can be formulated as research questions with objective answers. The goal, for now, is NOT to make the elements DAG; it's to identify issues with the DAG making procedure.

2026-11-24 23:09, "Stress-test DAG procedure on Euclid Book I":

> I have a separate thread looking at declarative dragging related issues. For the moment, is there anything standing in the way of you pushing forward the Euclid DAG development and identifying further areas for disambiguation and improvement?

2026-11-25 00:23, project chat:

> This is mentioning things about geometry. I assume these are euclid's elements specific? If so, the properties of skill decomposition in this domain aren't unique.

**One fixed DAG for everyone.** 2026-11-24 22:28, project chat:

> Right. We are building the DAG in advance, and it will not vary from person to person. What will is there competency frontier on that DAG.

2026-11-24 22:34, project chat (relaying the researchers' question):

> The researchers are asking "Do you have randomized learner records for the Book I tasks, or access to a cohort and a study setting for collecting them? The trial asks for measured transfer, interference, and per-use errors."

2026-11-24 22:49, project chat:

> Too late for that. The researchers are already mostly done.

**Never data-driven.** 2026-11-25 00:27, project chat:

> We are not evolving the DAG over time. That's not practical. We CANNOT form the DAG in a data driven manner.

2026-11-25 00:28, project chat:

> Where did this idea of a data driven dag come from? It makes no sense. Did you seriously assume we'd have an essentially arbitrary order that destroys any ability for a learner to actually learn, and them subject learners to that awfulness until we figure out how the dag is actually supposed to work?

2026-11-25 00:29, project chat:

> I'm wondering how this was conceptualized *before* I made that clarification. I'm trying to understand what you were thinking.

2026-11-25 00:31, project chat:

> "My own rule". The fact that you are using me as an authority implies you think it's a bad rule that couldn't be justified in a vacuum. Tell me what I have wrong.

**Edges from example executions; containment only.** 2026-11-25 00:31,
project chat:

> What happened to the derivation of subskills from an example execution idea? That was established early on.

2026-11-25 00:48, project chat:

> Right. In the mastery learning skill, there was a distinction between two different kinds of prerequisites. There the "you can't practice A without practicing B, implicitly" version, but also another? What was it?

2026-11-25 00:51, project chat:

> What are some convincing examples from the current euclid dag project?

2026-11-25 00:54, project chat:

> It sounds like a solution is to assume only containment edges, and the apparent usage of other kinds of edges points to a trace deficiency. Is that correct?

2026-11-25 00:54, project chat (*[Claude] said yes, with the caveat that an
added step must be one the gate actually grades, and asked whether to record
it*):

> Yes.

2026-11-25 01:01, "Stress-test DAG procedure on Euclid Book I":

> How are you sure the correct level of granularity is obtained?

2026-11-25 01:03, project chat:

> Create a fresh reviewer for the current DAG and the existing standards. Get its recommendations, and send them back to the stress test thread to make the final decision on what to do with those recommendations.

**2026-12-06 23:21 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV7hdr4v4s2N7UB33xjYfzef`). *Answering (ours):* the six proposed constraints of `docs/constraints.md` (P1 the scheduler's objective, P2 pass and guess tolerances from P1, P3 the harvest's interval is the scheduled one, P4 memory numbers measured, P5 grading scale, P6 approximations never change what is offered).

> 1. Yes, I think that's right. I'm not sure what the alternative would be.
> 2. If you can do that, sure. Anything determined by a deeper principle shouldn't be given a separate decision; that would lead to an overall inconsistent system.
> 3. Yes? I don't know what the alternative interpretation would be.
> 4. It depends on what they are used for. You have to give these to me on a case by case basis. I do NOT want to trust something just because it's an aesthetically similar system to ours and is published. Application may not be appropriate, or the published thing could simply be wrong, which we already discovered in some instances as part of previous research.
> 5. Hmm... yes, I can accept that.
> 6. Correct.

**2026-12-06 23:28 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV4T68WxvWPnpDYZzq6ebakg`). *Answering (ours):* the memory-model numbers listed one by one (curve shape, first-lesson stabilities, success growth, lapse, one difficulty, the 10-year cap, the 90% lesson success ceiling).

> We do need to fix a model for our memory related calculations to be meaningful. Published FSRS defaults are fine.
>
> "A 10-year cap on memory strength" is a cap really needed? This seems like something where a lack of cap would be indistinguishable, in practice, from a system with a cap, so why have one?
>
> "One difficulty for every skill" I don't know what this means.
>
> "A 90% lesson pass rate for a ready player" ya, we do need to set it somewhere, and requiring actual perfection could be annoying as it may punish minor mistakes. I'm not sure what all is going into that 90% calculation, though. 90% across different skills? And what does that number feed into?

**2026-12-06 23:42 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVCJGTTH2aoib7TdPrexGXXd`). *Answering (ours):* the grade 4 skill bag's report that "some skills can now be reached by any one of several routes" (note 144's first answer, `anyOf`).

> "some skills can now be reached by any one of several routes" this is incoherent. What are we using routes for? Why are we keeping track of routes?

**2026-12-06 23:44 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV7osLUa59RT1MbGJp8WB2X4`). *On the same:*

> If that is the case, it's a procedural error which may warrent correction in the relevant philosophy paragraphs.

**2026-12-06 23:47 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV58wRr9fD28DMZ313Giuv5d`). *Answering (ours):* the proposed change to P's locked paragraph "Edges come from the same solutions", from "A comes before B when every way of solving B's problems does A" to "A comes before B when doing B always involves doing A. A skill is one way of doing something: where a problem can be solved in different ways, each way is a separate skill with its own edges."

> I approve the paragraph change.

---

**2026-12-06 23:40 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVWDuWzSvBo3sMQyYDtYZdBQ`). *Answering (ours):* "each unit holds the stability its lesson gives, about 4 days after a lesson" (the FSRS first-Good stability, 3.71 days).

> "about 4 days after a lesson" so the student doesn't see an actual skill review until four days after the lesson? That's insane. What made that look reasonable?

**2026-12-06 23:41 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVCPNMX26aaCoqFJZR8PhQFR`). *Answering (ours):* the FSRS "Good" first-lesson stability of about 4 days.

> "good" would actually be fine, as long as we can actually measure that meaningfully. That would be for a lesson for a skill the person already had, so four days is reasonable, then. It's emphatically NOT reasonable for a genuinely new skill they aren't good on.

**2026-12-06 23:47 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVAFRMdyKYSZk9hmdkkT6uF2`). *Answering (ours):* note 146's proposal to move to FSRS-6 and redo the planner proofs that use the FSRS-4.5 curve.

> "Move to FSRS-6, the current published version" thats what we should have been using from the begining. "so some planner proofs have to be redone." so be it. If you have trouble, make an external researcher note and inform me so I can send it off.

**2026-12-07 00:06 UTC**, thread "Rewrite unclear philosophy sections plainly" (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV7yWABRpqE9MpAJmkHV5XHM`). *Answering (ours):* 28 proposed plain rewrites of locked philosophy sentences, numbered 1 to 28 (items 1–16 are the mastery, game-loop and economy sections of design.md; 4 was "no change").

> I approve 1-5. 6's suggestion is obscure and I can't understand what you intend by a skill "doing work". 7 and 8 are fine.
> 9-13 are good. for  14 "one who is three times as fast can earn at about three times the rate." is an insane constraint that we can't actually design around. That would make any currency accumulate WAY to fast. I don't recall the quote, but I was likely exaggerating to pump intuition. We want a multiplier, but the size of that multiplier needs to come from outside constraints. On 15, a month was my example of a long time. I feel like the actual point of diminishing returns may have a more objective answer, like the elbow of a curve or something. This issue MUST have come up in the past, of using an exponential curve to characterize an imagined wall past which it's unreasonable to go. We should use well defined methods, not rely on an example from my gut. 16 is fine.

**2026-12-07 00:07 UTC**, same thread (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBKf9GgCAdKK71CwA35hrP5`). *Answering (ours):* batch 3 of the audit, items 17–21 (puzzle variety and count, who plays a puzzle before it is kept, memory on screen, when Book I is finished).

> Batch 3 is fine.

**2026-12-07 00:16 UTC**, thread "Rewrite unclear philosophy sections plainly" (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVPgv566rPsjBMYK2wzJfpUw`). *Answering (ours):* "Approved" answers new wordings 6, 14, 15 and 29; the rest answers batch 4 (items 22–28 for P and interfaces), item 24 being "Each problem uses what this skill adds to the skills it contains, and nothing beyond them."

> Approved. I'll look at batch 4 next.
>
> To clarify 24, it *should* be possible for there to exist different problems with different dragging interface constructions for the *same skill*. Further, some of those example problems can use prerequisites that aren't required for the skill itself; in such a case, the problems are locked until those additional prerequisites are met. This is a *design option* for problem creators. It is explicitly NOT a constraint that each skill uses the same interface for all example problems (though there will generally be a component associated specifically with the skill; how that's used in the problems can vary). In any case, there's a set of prerequisites for each problem (this may be larger than the set for the skill itself), and the skill exercises what the skill ads to that set, nothing more.
>
> The rest of batch 4 look fine.

**2026-12-07 00:18 UTC**, thread "Finalize the Euclid Book I skill bag" (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVSmjZD6yXbCHFLLQM69hvvZ`, a decision card he answered by tapping). *Answering (ours):* the card's question "When a skill is 'doing several skills together', which combinations did you mean?", with options "Only combinations needing something new" ("A combination is its own skill only when it needs a step beyond its parts, such as deciding how they fit; that step is found and recorded as the skill.") and "Every combination a problem uses" ("Every sampled problem's combination is a skill, plus a chain of smaller combinations under it; the bag then depends on which problems were sampled.").

> Chose "Only combinations needing something new".

**2026-12-07 00:19 UTC**, thread "Rewrite unclear philosophy sections plainly" (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVGqKWnyJjchEEbyGQ2hGr3V`). *Answering (ours):* the new wording for item 24 (each problem's own prerequisite set).

> 24 is correct, though I suspect this one paragraph has information that should be elsewhere?

**2026-12-07 00:20 UTC**, same thread (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV5hmbPMNZ7mynGA5ZAevnJj`). *Answering (ours):* item 30, splitting P's "Made for this skill" paragraph across P, the mastery section and the interfaces section.

> Approved.

**2026-12-07 01:01 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVFAe8tfhaKhumpoukY1CK1t`). *Answering (ours):* the grade 4 thread's report that the rule for keying input choices (which choices are one skill) was sent to the outside researchers as ask 151.

> So why is it being sent to external researchers? Like, what is the actual formal problem that you don't know how to solve?

*What followed (ours):* the ask's undecided part was a definition we owe, not a mathematical problem; it was withdrawn and note 151 derives the rule.

## 12. Working arrangements

These are about how the work runs, not the game. Listed so the record is
complete.

- 2026-11-23 20:28, project chat: "I'm trusting you to keep things organized. … I gave you full ownership over the contents of that repo, so you can manage it however you wish."
- 2026-11-23 21:32, "Derive the mathematically correct mastery scheduler": "You can add it to docs as an md file for ease of sending."
- 2026-11-23 22:03, same thread: "You can do that check. I don't mind."
- 2026-11-23 22:40, same thread: "Is it ready?"
- 2026-11-23 23:09, same thread: "Sure, go ahead with that."
- 2026-11-24 02:03, same thread: "Go ahead."
- 2026-11-24 13:22, same thread: "Run everything you believe would be helpful."
- 2026-11-24 15:55, same thread: "What are the results?"
- 2026-11-24 16:28, "Formalize economy pacing as a research problem": "Why is it in a PR instead of main?"
- 2026-11-24 16:29, same thread: "Well, the orchestrator has full ownership over the repo, so you should just ask them."
- 2026-11-24 16:43, same thread: "I've sent it off to the researchers to take a look."
- 2026-11-24 16:45, same thread: "Yes, add that."
- 2026-11-24 19:41, project chat: "Sure. Are there any major design decisions which need to be made before a full prototype can be made?"
- 2026-11-24 20:35, project chat: "Yes, you can add that to the project instructions." (commit straight to main)
- 2026-11-24 21:53, "Pin down skill identification and granularity": "Go ahead."
- 2026-11-24 23:44, project chat: "Are any of the threads idling even though they have unfinished work they've already commited to?"
- 2026-11-24 23:47, project chat: "What are \"riders\"?"
- 2026-11-25 13:10, project chat: "Is anything stalled?"
- Notices that researcher responses were posted (2026-11-23 21:57, 23:06; 2026-11-24 01:59, 18:13, 18:27, 21:43, 22:06, 22:55, 23:39; 2026-11-25 00:02, 00:20, 00:53, 02:00). These carry no design content.

<a id="how-the-work-is-coordinated"></a>
**How the work is coordinated (2026-11-30)**

- 2026-11-30 00:25, project chat: "This was discussed earlier. My understanding is that there was a way to set it up so the session length doesn't matter."
- Same message: "A good process should make doing the right thing easy and doing the wrong thing hard. Having a bunch of regulations, having a bunch of checks, having a bunch of permission sequences, assuming that's set up right, which it clearly isn't, but assuming that it's set up right, at most it can make doing the wrong thing hard. I'm not convinced that it's necessarily even good at that."
- Same message: "What we really need, what would actually be like most helpful, and what you should be spending most of your time doing, is getting rid of things that just make doing the wrong thing hard, and adding things that actually make doing the right thing easy."
- Same message: "Instead, it's all post hoc checks, which allows models to just waste an infinite amount of time doing random garbage. And then that garbage never gets published, and nothing productive is ever made."
- Same message: "Having a lot of filters and checks just makes the process extraordinarily inefficient, and it often doesn't improve the quality."
- Same message: "It may be helpful to take a step back and look at principles for designing good bureaucracy. So this might include works on general management, but also, since you're acting as the orchestrator for a group of AIs, surely people have investigated principles for organizing AIs and what sort of techniques are good or are bad. And in particular, whether these kinds of really complex check and balance systems are really worth their costs."
- Same message: "This could be partially a research question. Perhaps there is a mechanism design solution that can provide insight into exactly what's being done wrong, and more importantly, what it takes to do this right."
- 2026-11-30 00:33, project chat: "What I'm really asking for is research on content coordination. I simply do not trust that you actually know what to do, at least not totally. So asking you to keep correcting the process will, at best, respond to direct observed failures without ever settling on a design that we should actually believe in."
- 2026-11-30 00:33, project chat: "Have you forgotten how research questions work in this repo?"
- 2026-11-30 00:35, project chat: "This is a program. I expect many notes. … You are the orchestrator; orchestrate the research. Just know that if a decision or ambiguity can be cleared up by a well-defined question, it can be sent to external researchers for clarification and possibly full resolution."

**How the design is made (2026-12-01 to 12-02)**

- 2026-12-01 21:00: "you are supposed to derive all used content *from* the DAG to gaurantee these properties; not guess and check."
- 2026-12-01 21:08: "The research is what the design is supposed to be based on. I have a few high level goals, but the research is a much bigger authority than me; it is what reduces ambiguity in the design space and can tell us the right thing to do without having to guess and check. If we do find ourselves guessing and checking to try satisfying a set of constraints, what we really want is a procedure to calculate FROM those constraints. If it's not already covered by research, it needs to go up as a research note."
- 2026-12-02 16:45: "If there's a genuine ambiguity, make sure to ask."

---

## 13. Statements that pull in different directions

Listed side by side, without comment.

**Math Academy as the reference**

- 2026-11-23 20:28, project chat: "the Math Academy way is going to be the standard reference. It says pretty firmly, pretty concretely, how to set all of this up."
- 2026-11-23 21:13, brainstorm thread: "I do think it's extraordinarily important to be as unoriginal as possible in this specific aspect."
- 2026-11-24 19:44, brainstorm thread: "I don't believe what math academy does is actually the correct thing, and we were able to derive what the correct thing is, which doesn't much match math academy."

**Whether the DAG changes over time**

- 2026-11-24 19:55, project chat: "I expect the DAG to expand and change over time, and for the game itself to change less so."
- 2026-11-25 00:27, project chat: "We are not evolving the DAG over time. That's not practical. We CANNOT form the DAG in a data driven manner."

**What a well-reviewed building pays**

- 2026-11-23 20:48, brainstorm thread: "as you kind of wring the potential of that thing dry, the research bar fills up slower and slower. And so intrinsically, you have to move on to new things in order to get more number."
- 2026-11-24 17:39, playtimes thread: "I think the amount you get per harvest should be explicitly tied to the amount of time until the next review. So that the longer the time, the more you harvest."

**Visible decay**

- 2026-11-23 20:48, brainstorm thread, early in the message: "a fairly simple way of implementing this is to give something that the player can see that decays over time. … The roads decay over time, and eventually they break." and "there needs to be a comprehensible decay over time."
- Same message, later: "I think the concept of repair, that might make metaphorical sense, but doesn't actually make sense to try and turn the game state into a metaphor for the player forgetting things. … I think that might actually be bad".

**How firmly the town is the setting**

- 2026-11-23 20:48, brainstorm thread: "One thing I like about the kingdom building and town building thing is that it introduces conceptual variety to the visual experience."
- Same message: "I'm not sure you absolutely 100% have to frame it this way, but so like I think taking a step back, thinking laterally about the abstract mechanics, there are, I think, probably other ways of framing it."

**Echoes**

- 2026-11-23 20:48, brainstorm thread: "I'm not sure the concept of echoes works very well in this setting. So there might be room for something like it for certain kinds of tasks."
- Same message: "I think something like that might work better for echoes rather than the normal mastery skill itself. But I don't want to commit to doing that. It's just an idea."

**Who reviews the content**

- 2026-11-24 19:55, project chat: "I will playtest it." (the 4th-grade prototype)
- 2026-11-25 01:20, project chat: "To what extent do you want me to review them, and will that jepordize the fact that we picked this topic specifically because I'm not familiar with it?" (the Euclid content)
