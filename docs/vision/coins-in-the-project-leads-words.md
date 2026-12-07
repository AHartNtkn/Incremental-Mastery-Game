# Coins in the project lead's words

Everything the project lead has said about the secondary currency (coins; once
"the gold economy"): what it is for, what it buys, how prices grow,
puzzles, monuments, balance, pace, and how its numbers are set. His words
are copied exactly, with the date and time (UTC) and the message id. He
asked for this on 2026-12-03 02:00: "It would probably be useful to
collect together everything I said about how the secondary currency is
supposed to work and consolidate it into something permanent."

**How to use it.** His words are the goals for coins.
[`docs/design.md`](../design.md) A8 and A9 restate them and cite this
file. Where any restatement, note, ask, decision or line of code says
something his words here do not, his words win and the other text is
fixed. Before writing or changing anything about coins, upgrades,
puzzles or monuments, read this file whole, including
[What we added](#what-we-added-and-whether-it-contradicts-him). Do not
ask him anything this file answers. **How coins treat different paces is
answered (section 9); he has been asked three times.**

**Sources, read in full on 2026-12-03:** every top-level message in the
project chat from 2026-11-23 to 2026-12-03 02:03 (he writes almost
everything there); his messages inside threads to 2026-12-01
(`understanding/project-lead-threads-complete.md` in the project folder) and
the coin, pricing, design and monument threads since; `docs/vision/`;
`docs/design.md`, `docs/decisions.md` and the rulings in `CLAUDE.md`.
Each message appears once, under the subject it is mainly about, whole
unless marked as an excerpt. Typos and voice-typing slips are kept.
Anything marked "ours" is context we wrote, not his words.

**Contents.** [His words](#his-words) (sections 1 to 11), then
[What his words settle](#what-his-words-settle), then
[What we added](#what-we-added-and-whether-it-contradicts-him).

---

## His words

### 1. Why there is a second currency

**2026-11-23 21:00 UTC**, thread "Brainstorm how the mastery game looks to players" (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVVMiMtJKSUHPBe38MLJ2ipB`). *Answering (ours):* our suggestion that skills need not be bought.

*Excerpt; the rest of the message is on another subject.*

> There's also a sort of meta aspect of if the player doesn't purchase new skills, what exactly are they actually using the money for? It's definitely not obvious to me. Now, obviously, you can have some artificial upgrades similar to the basic upgrades that I mentioned before for the racing game. For example, they can click on a building and then, they can just sort of upgrade its materials or whatever to make it more profitable. But beyond that, does it really make sense for proper progress, real true progress, to not be bound by the number that progress is helping you build up faster? Like, there's a dissonance there that doesn't make sense to me.

**2026-11-24 16:43 UTC**, thread "Formalize economy pacing as a research problem" (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVYD4qbAq9cn4cR6sFuQ8A3P`)

> I've sent it off to the researchers to take a look. At the same time, something did occur to me. Most of this discussion has been around spending a single currency. In practice, it doesn't necessarily need to be the case. You can have multiple different currencies. So in a standard sort of idle game in this genre, a lot of the times there's money and wood and iron and things of that nature. And of course, we can just sort of abstract this out as there being different currencies that are being produced by different rates. Each skill has its own particular rates, and reviews might change the rates of each of the individual currencies. This could be used to implicitly enforce the actual DAG system to some extent. There's only the prerequisites give you the appropriate resource that you need, although I think you'd end up with a very large amount of currencies in that case. Nonetheless, it may mitigate the issue of the doubling of cost with every layer somewhat. It's just a sort of big idea. What do you think?

**2026-11-26 18:58 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV6YNBSUzE1faWW8aENP9cCX`)

> So I was thinking about something else while thinking about how the game plays. Currently, the only way to interact with the resource generation mechanism is through reviews and learning new material. So this has the issue of the game having a lot of downtime. To some extent, that's unavoidable. But if we take one of the inspiring examples, the racing game that I mentioned early on, racing and improving your time in the race is not the only way to interact with the money system. You can buy other upgrades as well. This allows you to have some amount of interaction and thought about the organization of the system. And it gives you things to spend money on, which aren't directly related to learning. And so to me, this is sort of a design question, because there's the obvious issue that introducing these sort of mechanisms willy-nilly can completely desync the money system from the motivation for learning. And so whatever the final system looks like, actually learning material and reviewing material, when those options are available, they should dominate the other options. But it would also be good to have some other kinds of interaction which are separate from the learning system, but also more frequently available.

**2026-11-26 19:00 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVQhE1qgGSc7Q43zusZZ8v6w`)

> So one big direction of an idea that I had goes back to the multiple currency idea. So I proposed that early on, and it was sort of dismissed as being kind of redundant. As it turns out, it doesn't really aid learning at all, which is fine, but it might actually work well here. If we have a currency system, or a secondary currency system, which is tied mainly to upgrading non-learning objectives, and we ensure that all upgrades related to this secondary currency always end up bottoming out at some point, requiring learning or reviewing in order to get past that threshold. That could work.

**2026-11-26 19:26 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV48eCW7iCAqJybMyEm48gmJ`)

> So in terms of side activities that we can have upgrades for, some of this I think can be sort of standard, somewhat shallow, incremental game type stuff, like just buying upgrades to buildings that will increase the rate at which the secondary currency is gained. And in fact, I think it would make sense not to use bubbles and harvesting for the secondary currency. Like that specific way of doing things centered around the incentives related to learning. If we have a secondary currency that's not tied to learning, then we have no reason to hold things off like that. You can just have a real-time game, and that gives a cleaner separation in the player's mind between how they interact with the two currencies. And in the regular shallow upgrades are maybe blocked or hindered by the review times being small or something like that. That way, there's a positive feedback where doing reviews either unlocks new upgrades or just makes those upgrades more effective. But aside from that, we basically have full incremental game freedom with the secondary currency. And we can try to have some resonance there. So an obvious thing to me, and exactly what this would look like, I think will probably depend on exactly what the topic is. But if we take the Euclid example, we could have just like a little, well, how we abstract this out could be a different thing. We can imagine it being like a machine or a production inside of a building or something like that. And it's tied to a construction, which is unlocked after we have a certain number of lessons. So after the certain prerequisites are unlocked. And then that thing is just like a straight up optimization problem. And so in the case of like Euclidean construction, it could be something like constructing a particular figure in a minimum number of moves. And then the rate at which you get currency is based on the on how efficiently you're able to solve the problem. And so it's not a question with a definitive answer. Instead, it's an open-ended problem where you use the tool set that you're learning about to try and solve it. And then how well you solve it dictates certain things. And we can compare this sort of to a Zachtronics-like game. Taking it from a high-level perspective, what we actually have is basically a little slot to put in a declarative dragging interface. And then the API for that declarative dragging interface is basically a puzzle that could be solved in a bunch of different ways. And then based on the solution, you get a number out. And then we use that number to calculate the rate of returns in the secondary currency for that solution. And the better the solution, the higher the rate of return. And then we can dot those sorts of things all over the map. And I think something like that conceptually would probably be better than the dedicated project stuff that the project monument idea that we had before. Of course, we could have both, but with the project monument, we haven't really decided what a good design for that looks like, and it would likely be its own sort of stage system in order to kind of mimic the multi-stage word problem inspiration that it came from. And, I'm less and less enthusiastic about it. But I think this Zach-like open-ended problem idea, I think it has more legs. And it would be simpler to integrate. It would be simpler to conceptualize and implement. And I think it actually would have greater resonance. And I think it would ultimately benefit the game more.

### 2. Separate from learning, but bounded and amplified by it

**2026-11-26 19:29 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVU1echoVwAwbhRLyHe8fYvY`)

> Having the monuments with their associated problems purchasable only through the secondary currency, I think makes sense. That heavily encourages the player to actually interact with the secondary currency. And in fact, it may be a good idea to have the majority of purchasable things for a town be small aesthetic things, gardens, trees, road upgrades, things of that nature. Whereas like new buildings and essential infrastructure are tied to learning. And so that encourages interaction with the secondary currency, but in a way which kind of gilds what the main currency allows you to build. And of course, each of the secondary currency purchases are ultimately upgrades. They're flourishes on what the main currency buys, which inherently limits the role of the secondary currency. So it's not, it's progress, but limited by the foundations of the first currency, the learning currency has purchased.

**2026-11-26 19:45 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVSLiP87H47z4zxojTiCyw8C`). *Answering (ours):* our explanation that "coins" was then our internal name for the learning currency.

> I mean, I think it would make more sense to think of coins as being the secondary currency, since you're just purchasing things outright with it. It's just growing steadily over time. And the stuff you harvest could be something like growth points or research points or something like that. I think that makes a bit more sense. There is a bit of a conceptual dissonance here between building buildings and getting vague growth points to do that building. But nonetheless, I think identifying the main currency with something other than coins would make sense.

**2026-11-26 19:46 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV3y7Lfpx1QQhFvKPW2rR7AJ`). *Answering (ours):* our rule tying coin production to review interval and recall.

> I also absolutely 100% do not want the secondary currency to be tied to learning at all. That doesn't make any sense.

**2026-11-26 19:47 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVS9wv97rErZ1LJ6iU1kf4pw`)

> Yeah, I'm objecting specifically to your assertion that somehow income in the secondary currency should be tied to how well you remember something the same way the main currency is. It fundamentally just makes the first and the secondary currency like more closer to the same mechanic. And for the same reason that it doesn't make sense to harvest the secondary currency, it doesn't make sense to have it tied to learning that way.

**2026-11-26 19:48 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV6AA3rJZZkYrBuVyi7nQA26`). *Answering (ours):* our "Coin income will depend only on what you've bought".

> Okay, but I'm not satisfied. I need to understand what you were originally suggesting in the first place so that I know what I'm even rejecting. You've never explained this to me.

**2026-11-26 19:49 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVTymoNEVfj3eWiUEnGmsC1c`). *Answering (ours):* our explanation that a building's review interval would amplify what its coin upgrades produce, with no coins paid for reviews.

> Okay, that actually makes a lot of sense. The way you were explaining it before, it sounded like you just get a fixed income based on review, but having it be tied to something that amplifies upgrades, that makes more sense. And I retract my assertion that I 100% don't want it tied in. This, what you described, is a good idea, and I approve of it. But your previous description just made it sound like it was working the same way that the main currency works. And I didn't like that.

*Note (ours):* This retracts 19:46's "not ... tied to learning at all" for the amplifier only. 19:47's objection, that coins must not work like the main currency, stands.

**2026-12-01 20:24 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBgaczoXaHzYseZqUafu6MF`). *Answering (ours):* our answer to a card about money and unlimited lessons.

> That answer doesn't make sense. The secondary currency has nothing to do with lessons. And also, inspiration currency doesn't come from lessons either. It's built up and harvested. Like, that was already agreed on. And in fact, you mentioned it not that long ago. Like, this is genuinely incoherent. And it seems like you don't actually have a design. You're like reading one document that contradicts some other document somewhere else. And you don't actually have a single design. That's my guess based on the nonsense you're telling me.

### 3. What coins buy: upgrades, mostly flourishes

**2026-11-27 00:33 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVNthAo3mCpcxAxmoJE8Ce1g`). *Answering (ours):* our report that his rules determine the puzzle rewards and the upgrade factor except for one case.

> The minor upgrades don't need to follow that rule. The last few can contribute marginally; that's fine as they will be bought just for the sake of completion. This does mean the number of minor upgrades could be anything, but I'm thinking a dozen minor upgrades per building is reasonable? What do you think?

*Note (ours):* "That rule" is the leave-one-out rule of 00:31 (section 8). "a dozen ... reasonable? What do you think?" is a question; we adopted 12 levels per building.

**2026-11-27 00:36 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVPNPnYwwctXDBnBTwBWzTrJ`). *Answering (ours):* our wording that a building's upgrades are "bought in order".

> "bought in order" I actually like the idea of the player choosing the upgrade order. These would be mechanically identical, but it would allow the player an amount of control; choosing to upgrade a garden before a second floor, etc. either way, it's the number of upgrades that matter, mechanically.

**2026-12-01 17:43 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVUZiCSxDjKDYekpedhZ19DY`)

> For the city information related to building it with its DAG, you said previously that it is data-driven. Does that include essentially every component that is needed? The art for all the buildings, the layout, the city, the art for what the buildings are built on top of for the city, the upgrades and how that changes the art of the buildings. Is all of that data-driven as it should be?

**2026-12-01 17:55 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVHEEEg1sxkfzCRFgvLax4XA`). *Answering (ours):* our admission that building and upgrade art had not been thought through.

> So the intended design is that every building and every upgrade for every building has unique art associated with it. Of course, that doesn't ban art reuse, but that's not really part of the vision. Really, the benefit of splitting it up is so that you can give a thread the task of designing one building, and it doesn't need to open a giant file that contains text descriptions of art. That's just insane. It's obviously the argument for art reuse is a kind of unimportant in comparison to the actual problems with storing all art in a single text file of all things.

### 4. How upgrade prices grow

**2026-11-26 22:07 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVL6aZyQSgmGyJFxoRyM44LL`)

> The issue of the secondary currency for a bit, I came with a few hypotheses. So thinking about purchases, I guess upgrades need to get exponentially more expensive. My initial conception was that each upgrade has a particular price. There's like a spectrum, and some of them are exponentially more expensive than others. But a more elegant design is just to make each subsequent upgrade exponentially more expensive based on what's already purchased. And in fact, this can also influence upgrades for other parts of town. So that means that adding an upgrade to any part of town will always be more and more expensive over time, even for new buildings. So I was sort of thinking initially that maybe things become exponentially more expensive, or like the least expensive upgrades would become exponentially more expensive for buildings that are deeper in the learning graph. But just having like a uniform cost multiplier for subsequent upgrades based on what's already been purchased, it's a much more elegant solution. And at the same time, so what I was thinking about were the monuments and the problems. There's a conceptual issue there, which is how do you make sure that, let's say, a player has unlocked the full mastery learning thing. How are they incentivized to go back and do old problems? And at least to me, the solution has to be that the contribution of every single problem has to be of the same nature. And intuitively, that would mean some boost to the gold economy. And how big that boost is going to be based on how well you actually solved the problem. But each one contributes a boost of the same nature, and they build on each other. It's a hypothesis. All right. Am I speaking sense?

*Note (ours):* The second half (puzzles) is in section 5.

**2026-11-26 22:20 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV2fQLdL4Ftygbiw1xAkRUUr`)

> There is an aspect that I thought of related to psychology of play and the feeling that you're actually building up things. So I feel like if I were a player and I had built up a significant town, I would want it to be the case that when I buy a new building, I should be able to immediately buy several of its upgrades. Maybe not all of them, but several of them, specifically under the theory that it's a new building, and so early upgrades should be cheaper, right? And so this would imply two things. Firstly, that upgrade or subsequent upgrade penalties apply more to buildings that are already upgraded, and they apply less to buildings that aren't as upgraded. But there is still an upgrade penalty, but that is outpaced somewhat by a discount or an implicit discount that exists for new buildings that aren't very upgraded. And if everything's sort of aligned properly, then around the time that the player finishes mastering all of the skills and has decent scores on all of the problems, then it shouldn't take that long to finish buying all of the upgrades across the entire game, right? And so it should be like exactly at the point that you're finished with all of the content. Right then, the implicit discount should cancel out the exponential growth of subsequent upgrades. This has two effects. It psychologically feels like as you build up the town, you have more resources to build it up faster. And it also makes it so that the player doesn't feel like they have a bunch of busy work to do when the game is essentially over. And this also gives a nice constraint for curve alignment. And it should allow us to formulate an objective problem for how to align these different things.

**2026-12-01 20:51 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVXUp2VdUsULcyZ72WaUXtVN`). *Answering (ours):* our report listing "Coin prices go by level number, not by what you've already bought" as a conflict.

> "Coin prices go by level number" why?

**2026-12-03 01:56 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVAsb3VC7AiyTRE9GRK8DaQU`). *Answering (ours):* our "Fixed prices can't both let a fast player buy everything by the end and stop a slow player who skips a puzzle from buying everything within 7 days."

> "Fixed prices" What are you talking about? That directly contradicts what I said.

### 5. Puzzles: what they are and how they pay

The first description of puzzles is his 11-26 19:26 message in section 1.

**2026-11-26 19:38 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVMyuvVkgSF6GnotZNNY4PNB`). *Answering (ours):* our suggestion of more than one score per puzzle.

> The more than one score per puzzle idea, I think, is pretty interesting. The best way to incorporate that, I think, is to ultimately have the the income from a puzzle be, in some sense, like the convex hull of the different solutions, right? And so you can try solving the puzzles according to various different metrics. You can optimize the number of moves, or minimize the number of unique moves, or something like that. In a more conventional electronic game, a lot of the time, you'd be looking at speed versus cost versus footprint, or something like that. And exactly what these metrics might be might vary from domain to domain, so we can keep them open. And also, we can actually have that be part of the API for these problem games. And then the idea is that you can create different solutions, and the income is not just what's the best solution, but the income is some combination of the cheapest solution, the smallest solution, the fastest solution, etc., computed together in one score function. And so you can fixate on one particular aspect in order to increase the income. And then you can start a completely new puzzle and fixate on that aspect to increase the income without undoing previous progress. So I think the multiple score idea is good. I care less about the competitive or histogram aspect, except the one thing that I think is good about it potentially is that it gives a hint to the player about how much better their puzzle can be. So if they see that their solution is kind of in the middle of the road, that'll tell them that, oh, there's some trick that they can figure out that'll make their solution even better. So yeah, I think that is a good idea. It gives a player a hint at what sort of directions they can look for improvements.

**2026-12-01 20:02 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV69rwp3KZDgsGWSqkpKkmEr`). *Answering (ours):* our repeat-back of what was agreed on puzzles and earnings.

> Right, that is correct. On the convex hole versus the area distinction, I suppose the area idea was that you have some kind of radial graph showing all of the things that are being weighed against, and then the area of that covered by the radial graph is what dictates the multiplier. I'm actually perfectly fine with that. That's intuitive and fairly easily viewable, and you can indicate that pretty easily to the player. Mechanically, I'm not sure it would be that much different than the convex hole. You know, it would be a different number in the end, but I'm not sure it would matter that much mechanically.

**2026-11-26 22:10 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV8Tr7ZEGsNYttBnfU1CqhWV`). *Answering (ours):* our "Yes, that makes sense" to his 22:07 message (section 4).

> Yeah. It could be a multiplier, and the multipliers from all of the different problems add together, but it's a fixed multiplier over the coin economy, which gives the problems an outsized effect, which is what we want them to have. We want them to be the best upgrades possible. But we don't necessarily need them to all multiply together. They can all add together and then multiply the coin income. You mentioned before certain numbers requiring playtesting. I feel like there ought to be an objective answer to this sort of question.

**2026-11-26 23:04 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV5g2aEJ7JV3N7s7dyT2psMr`). *Answering (ours):* our status line "puzzle bonuses add together".

> "puzzle bonuses add together" I thought you said you changed that?

**2026-11-26 23:04 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV6kZSYJNVFAKDUdBV4xGPRa`). *Answering (ours):* our "No, the rule never changed. Earlier I misstated it as puzzles multiplying ...".

> There is no rule for this, what are you talking about?

**2026-11-26 23:05 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVAprZYx1BWii1sYf6ThFk2F`). *Answering (ours):* our "Rule B" explanation and question whether he meant its sizing or the adding itself.

> I'm not entertaining this. Stop screwing with me

*Note (ours):* His own rule is 22:10 above: bonuses add together, and the sum multiplies coin income.

### 6. Monuments

**2026-11-27 00:40 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVVqrQYgkyJdVoamagpWYgwD`). *Answering (ours):* our "Your rules now fully determine the coin numbers apart from monuments."

> Wouldn't this be a function of the number of monuments?

**2026-11-27 00:42 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVLFZu278J4Ma9vLN4ZjYf8K`). *Answering (ours):* our proposal that monuments and upgrades each take half of all coin spending.

> Wait, I think there was a miscommunication. What do you think the relationship between puzzles and monuments is?

**2026-11-27 00:43 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV7zhUq71z6WRd8ddtcEVRPG`). *Answering (ours):* our reading that monuments were mostly aesthetic coin purchases and the puzzle link was our invention.

> "it's puzzles" should be one per monument. That was my idea. Monuments were just a diabetic location for puzzles that's distinct from other kinds of buildings.

**2026-11-27 00:43 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVBrCxTjsbCwc2Jsvv8NEPXu`)

> *diagetic

**2026-11-27 01:09 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV5sY4kEZVqYsamwybzfH22z`). *Answering (ours):* our question whether monuments should be saved for or open free ("Until you say otherwise, monuments will open for free").

> It should be more expensive than a basic upgrade. Saving up for sounds right, but the player shouldn't have to save up excessively. Specifically, the player should be able to get one per gameplay session, if they desire. But it should be a meaningful cost.

### 7. Making the puzzles

**2026-11-26 19:32 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVXPexUJpgcqT79mu7hmwxYY`). *Answering (ours):* our suggestion to generate puzzles from the procedure so they do not become hand work per topic.

> I think we do want the puzzles to become handwork per topic. In general, the puzzles, there will be many fewer puzzles than there are skills. I think a ratio of 1 to 10 seems realistic. That's not a goal, and that's not something I definitively know. Don't take it as gospel. Don't write it down as anything that anybody knows. But intuitively, something in that order of magnitude makes sense to me. And it makes sense that we'd want the puzzles to be hand-authored, and we'd want them to be designed with the care and standards that a problem in a Zach-like game, a good one, actually has. So, I think giving them the attention that they require and having them have their own standards, specially for them, that makes sense to me. The authoring cost, at least to me, would only come in if we assume that these puzzles are as common as the skills themselves are, which is not true. The puzzles are more complicated, much more complicated than the actual skill problems themselves, and there are just fewer of them, and there's a less of a requirement for a bunch of intermediate puzzles than in comparison to the skills, where there's a requirement for a lot of intermediate skills.

**2026-11-26 19:35 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVDhYDudLdt3WgcdCnhZHfGh`). *Answering (ours):* our "Fair, I'll drop the generation idea."

> In general, not designing the puzzles in isolation might make sense. Instead, I think it probably would make sense to complete the full mastery DAG so that we have a complete kit of declarative dragging interfaces for all of the skills. And then that gives us the ingredients that we can use to design the actual problems. And then we could take a kind of Zachtronics-like approach, right? What they do, or at least the way they describe it, is that they make lots and lots, sometimes hundreds of different puzzles. They play them, and they see, which ones require the most interesting thought or have the most interesting aspects of them. And they pick the ones which are best, as well as which ones are the most unique. And then you create, the set of puzzles which are collectively the best set of puzzles for the particular game that they're making. And they add them afterwards. I think that sort of procedure probably makes a lot more sense than trying to design the problems in isolation the same way we're designing skills. Like the standards are just not the same. The standards really are the collection of puzzles as a whole rather than individual ones. There are obviously individual standards, but it's relative. You could have two really, really good puzzles, but taken together, they might be very similar, and so having both in the same set might make the set as a whole worse, as an example.

**2026-11-30 03:18 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVQQb4T6VULpHAg41xemrK44`)

> The puzzle count makes sense to me. I'm fine with no automated gaurds; they've costed a lot. Those can be decisions.

*Note (ours):* Which puzzle count he meant is not stated in the message or the reply; it went to the coordination-research thread. Recorded for completeness.

**2026-12-01 19:52 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVJwjb8ip6mMKBNwkDBWp8uV`)

> Since the 4th grade DAG is now done, that means you should have all the components necessary to build out puzzles that can be used for monuments. And you also should be able to calculate the total number of monuments that would go in the demo. And you should be able to actually stress test the procedure, which we described before, for creating monument puzzles.

**2026-12-01 19:57 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVNzVkyPF2fEC9ZNkiJj3kfe`). *Answering (ours):* our "Next up is working out how many monuments grade 4 gets, then running the monument puzzle procedure for real".

> discuss at length the proper procedure for, well, 1, what puzzles/problems are supposed to be in the first place, 2, how they contribute to earnings, and 3, the broad procedure for the creation of these puzzles in the first place. To make sure you're not just making this up as you go, can you please repeat back to me what we agreed on?

**2026-12-03 01:26 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV1ViUVX9QBtAMBykkM6XZhE`). *Answering (ours):* our report of three hand-designed grade 4 puzzles.

> It's not actually following the procedure we established before, which is to say generating a whole bunch of things and then filtering after?

**2026-12-03 01:30 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVXRk54pMREHCSZWgRkRbrkh`). *Answering (ours):* our "hundreds of different puzzle designs generated".

> Well, hundreds was a hypothetical number. The actual number should be dictated as some multiple of the total number of puzzles that we know that we're going to write. For example, 120% or something like that.

**2026-12-03 01:38 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV1oMqmSQd8j4UfBjXELn8jC`). *Answering (ours):* a card: "Only 1 of 9 generated designs passes the tests. Generate more, or keep 1?"

> I think having a limit on the number of generations is probably the wrong approach. It is an observation from Zach-like development that a significant number of puzzles end up getting thrown away. But the plan isn't to generate a bunch of puzzles and throw them away. It's to generate puzzles until you have enough distinct and high quality puzzles.

*Note (ours):* This replaces the 120% of 01:30: there is no batch size.

**2026-12-03 01:47 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVAWhazjq9kUAUxsya6q2TZU`). *Answering (ours):* our report of 7 puzzles, one per operation set.

> how many total puzzles were calculated to be needed? and what is the ratio between skills and puzzles.

*Note (ours):* Our answer: no total was calculated; 7 is the number of operation sets the card puzzles use, about 43 skills per puzzle (now 277 skills). His 11-26 19:32 "1 to 10" is explicitly not a target.

**2026-12-06 23:09 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVNe7PKf73mU689Rkn5JMRNT`). *Answering (ours):* our "the count is settled by note 95 (as many as pass, fewer than skills), and it then forces the coin tail".

> The number of puzzles should be set by the total number of skills. Like that's already determined from past constraints. If I'm mistaken about that, what's the actual free parameter?

**2026-12-06 23:11 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVELQivdxWaUgcmHNRuvNAfE`). *Answering (ours):* our "as many puzzles as can be made distinct and good, always fewer than its skills."

> "as many puzzles as can be made distinct and good, always fewer than its skills." I'm going to be staight up, that's not a good rule.

*Note (ours):* Note 142 derives the count from his leave-one-out wall instead; with the content ending at the last lesson, note 138 §3 bounds it, and §5 puts the goals that bound forces apart to him.

### 8. Balance: every mechanic pays, everything is bought about at the end, and the wall

**2026-11-26 21:42 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVG1MUmnudxaKyvqELhrLv6Y`)

> On the design of the secondary currency system, the actual amount of reward that you get for upgrades, as well as for the problem solutions, needs to be balanced in such a way that there's always some incentive to build them up. This is not an issue that most incremental or idle games have. It seems like there's sort of standard solutions or partial solutions for this, but we should actually agree on what a proper design is to make sure that players are properly incentivized to actually interact with these mechanics, regardless of what state they might be in.

**2026-11-27 00:09 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVFYa4zsHGkkBSGrZ45C6yuZ`). *Answering (ours):* our "A fourth coin target has turned up".

> I wonder if any of these questions have somewhat standard answers for idle and other incremental games. Presumably, there must be some standardization or other common approach to these sorts of problems, because clearly these basic problems have been solved fairly well many times in the past.

**2026-11-27 00:12 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV8isgP5XNdehhPBqSrb3JzA`). *Answering (ours):* our "... longest break ... Right now it's a picked 7 days, so it's being removed until you set it."

> 7 days is perfectly fine. In fact, I think 7 days is kind of pessimistic about how often a player will return, assuming they're actually consistently playing the game. So if you can guarantee at least 7 days, that's better than I would actually ask for.

**2026-11-27 00:20 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVJrs3NgPLeB5tPUk3YXSY8W`). *Answering (ours):* our "Thanks. The schedule will guarantee a 7-day absence ..."

> the puzzle rewards and the minor upgrade rewards should ultimately be set by the curve that dictates that everything is bought approximately by the time it's over, and that you generally cannot purchase everything before them, not without waiting an exceptionally long period of time. That would, of course, implies a kind of trade-off between the minor rewards and the big rewards. I suppose it should be set such that if you have a really good score on all but one of the puzzles, you should not be able to afford everything in a reasonable amount of time, even if you have everything else unlocked. Some of this should end up being a function of how many upgrades exist. I think if we add a constraint that, in the limit of purchasing everything and getting a max score on the puzzles, there should be a sense in which the minor upgrades are of equal importance to the puzzles. I'm not entirely sure how that could be formulated coherently, though, since the minor upgrades don't contribute to the income formula the same way the puzzles do.

**2026-11-27 00:31 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV6JmyjakJJS2HStejeygGvn`). *Answering (ours):* our "Your rules now determine the puzzle rewards and the upgrade factor, except for one case" (whether leaving out a puzzle that opens near the end should count).

> Yes. Completing every puzzle but kne and mastering every skill but one shouldn't be sufficient for everything (without waiting an unreasonable amount of time).

**2026-12-03 01:59 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVGG6DQpunbMFDpGSmLsCr2M`). *Answering (ours):* our claim that under purchase-based prices "a player can stop before the last lesson, sit idle for a month collecting coins, and then buy everything at once, even with a puzzle skipped. That breaks your leave-one-out rule."

> No, that contradicts what I said. Um, Waiting 1 month is exactly having to wait 1 month rather is the exact sort of wall that we're looking for. We're not looking for a hard wall. We're looking for an unreasonable wall. No player is going to wait for a month like that without just quitting the game entirely. Like, the opportunity cost doesn't make any sense. Like, it would be more effort to wait and come back than it would be just to do the next lesson. So that concern doesn't make any sense. Like when we say, oh, you shouldn't be able to get anything, that obviously doesn't prevent a player from waiting an arbitrarily long amount of time. But the fact that they do have to wait for an extreme amount of time is the wall.

**2026-12-06 23:30 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV8wcr54GWhtG5JSTG6fsRsB`). *Answering (ours):* our answer that the skill price scale's "everything mastered" day puts every skill at the memory model's 10-year stability cap.

> 10 years is an INSANE requirement for mastery.

**2026-12-06 23:50, 23:52 and 23:53 UTC**, this project's thread on puzzles and coins. *Answering (ours):* note 138 §3, that with the content ending at the last lesson a month's leave-one-out wall allows only a few puzzles unless income falls after the lessons end, and our example that a player finishing in 47 days with 10 puzzles would wait about 6 days.

> You're going to have to explain this in more detail. What are the two rules that supposedly clash? And what are the implications of each? Like, I never approved any rule whatsoever that said that skills need to be 10 years mastered. That's insane. Obviously, that would completely blow past any month waiting time.

> I don't understand this. Why would the income of someone who spends more time be higher than someone who spends less time? That would make their instantaneous rate of income when they finish for the day higher. But why would that matter?

> "The wall is about 6 days, not a month." Okay, so one of your input numbers is wrong. I think you're treating an input number as a constraint, and you're treating the month as an output instead of a constraint.

> "while its skill is kept" What does that mean? (23:54)

> "The locked mastery section uses the same words: "shown, then kept"." They better fucking not, because I don't know what the fuck that means. (23:54)

> I approve that changed wording. (23:55, approving "A skill is mastered when its lesson is passed, and stays mastered while the learner keeps passing its reviews." for the locked mastery section)

> "Right now a building's coin rate is tied to how well its skill is remembered." Yes, that should be how it works. And in fact, I don't think anything in your mathematical description causes the problem you're talking about. You said it needs to scale with ln(1 + S), that doesn't include any sort of constant which might depress this rate or modify it in some other way, you should presumably be able to still scale with this function modulo some parameters. As far as the design philosophy of the game is concerned, it is actually important that reviews earn something. And what they earn it makes sense that it would be permanent upgrades to the rate at which a building earns. And at the same time, if you do poorly, it should punish that rate, right? That is actually an intended mechanic. I don't know if you just didn't give yourself enough parameters to satisfy the actual constraints? (23:57)

*Note (ours):* Reviews earning permanent rises in a building's rate, and poor reviews lowering it, are intended (23:57), which rules out note 138 §5(i)'s income falling when the lessons end. Missing one of P puzzles makes every purchase about 1/P slower whatever the formula, so a wall of W days needs about W·P days of buying: either buying runs on after the last lesson, paid by reviews (§5(iii)), or the puzzles are few (§5(ii)). The month itself was his example, not the wall (12-07 00:06).

**2026-12-07 00:06 UTC**, thread "Rewrite unclear philosophy sections plainly" (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV7yWABRpqE9MpAJmkHV5XHM`). *Answering (ours):* 28 proposed plain rewrites of locked philosophy sentences, numbered 1 to 28 (items 1–16 are the mastery, game-loop and economy sections of design.md; 4 was "no change").

> I approve 1-5. 6's suggestion is obscure and I can't understand what you intend by a skill "doing work". 7 and 8 are fine.
> 9-13 are good. for  14 "one who is three times as fast can earn at about three times the rate." is an insane constraint that we can't actually design around. That would make any currency accumulate WAY to fast. I don't recall the quote, but I was likely exaggerating to pump intuition. We want a multiplier, but the size of that multiplier needs to come from outside constraints. On 15, a month was my example of a long time. I feel like the actual point of diminishing returns may have a more objective answer, like the elbow of a curve or something. This issue MUST have come up in the past, of using an exponential curve to characterize an imagined wall past which it's unreasonable to go. We should use well defined methods, not rely on an example from my gut. 16 is fine.

*Note (ours):* on coins this says two things. A faster player earns at a higher rate, but "three times" (11-24 16:47) was an illustration: the multiplier's size comes from other constraints. A month was his example of an unreasonable wait: the wall's length is found by a well-defined method, such as where returns diminish on the price curve, not taken from the example (note 148).
**2026-12-07 00:23 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV7pggmHFVwxZsdPGMLCTKBQ` and `cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVRS8VoFSrMk6VRB82DfzR7b`). *Answering (ours):* the locked mastery sentence approved 12-06 23:55, quoted in a report as "mastered when its lesson is passed".

> "mastered when its lesson is passed" I didn't approve that. I don't know what "passed" means here. (00:23:05)

> I can accept some analog of getting a good rating on either the lesson or a review. (00:23:42)

*Note (ours):* He withdrew his understanding of the 23:55 approval, so what "mastered" means is open until he approves new wording. His direction: mastery is shown by something like a Good rating, in a lesson or in a review. With his 12-06 23:41 ("good" is right for a skill the player already had, "emphatically NOT reasonable for a genuinely new skill"), a lesson's rating counts only when its teaching was skipped.

**2026-12-07 00:29 and 00:30 UTC**, thread on engine values and the memory model (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVHBVCpgveWQiWWdTdGVcMep`, `cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVHh3Z6hsGWDhrJ2Ndoy2U1B`). *Answering (ours):* proposed wording for when a skill is learned and mastered.

> "That has to happen when it tests what they kept" Confusing wording. (00:29)

> I approve. (00:30, approving the wording now in design.md "Philosophy: mastery learning": learned when its lesson is passed, as spelled out there; mastered once a problem is solved correctly, without help and rated medium or easy for time, in a review on a later day or in a lesson whose worked example and practice were skipped; a failed review takes mastery away until the next review rated medium or easy)


**2026-12-07 02:49 UTC**, this project's thread on puzzles and coins, a decision card. *Answering (ours):* "Does 'one monument per gameplay session' mean one per daily return?", with the options "Yes, one day's income" (a session is one return; a monument costs more than any open upgrade and at most one day of coin income at its opening) and "No, a weekly visit".

> Chose "Yes, one day's income".

**2026-12-07 02:49 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVGUzam9E1Ug4hkDaKsTua5m`).

> "a days income" was a gut estimate, not a constraint.

*Note (ours):* a number in his words is a constraint only when he says so; otherwise it is an example, and the value comes from a defined method.

### 9. Pace: how long a player plays a day does not matter

He has answered this repeatedly. Do not ask it again.

**2026-11-24 16:47 UTC**, thread "Formalize economy pacing as a research problem" (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVFztocYw3VESeQeDzkes4ZF`). *Answering (ours):* our "a player three times slower still ends up with about three times the needed amount of every currency".

> There's also something slightly different that I want to point out. You mentioned that a slow player, because they would take 3 times as long, would get 3 times the currency as a fast player. I'm not sure. That only works if you assume that the fast player is rewarded with the same rates, the same earning rates as the slow player. I don't think that makes sense. I think it would make much more sense if the rates were based on something like the time till next review or something like that. And you can set it in such a way that a fast player does actually have 3 times the rate as the slow player that spends 3 times as long. That is a lever that I intended to exist in the original model. Like, I think the idea that you get a fixed rate per skill, the moment you pass it once, I don't think that makes much sense. There should be an obvious reward to actually performing well.

*Note (ours):* Said of the learning currency's rates; the principle (reward performing well, not time spent) is the one his coin rules use.

**2026-11-24 16:51 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV5R2TKjpv5ocer72sLgxpQ4`)

> So the budget research thread made a very valuable point, which I had taken seriously, which is that different players will spend different amounts of time with the game within a given day. Some players may only spend 15 minutes, whereas others may spend an hour. And this substantially affects the outer loop meta progress in a way which doesn't have an obvious solution. So with normal incremental games, it's not universally the case that they allow you to accumulate resources when the game is closed. So with some automation games, as well as an example that comes to mind is Berry. You only earn through direct player action or while the player is actually playing. So there isn't an immediately obvious solution. And I suspect that the exact things which are being investigated by the budget thread probably won't resolve this problem. That this really is a design problem at the level of the outer loop incremental game. A thread dedicated to brainstorming different ways of addressing this problem maybe warranted.

**2026-11-24 17:35 UTC**, thread "Brainstorm fair progress across daily playtimes" (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVQW696JkbHSEzdbGhz7jmBy`). *Answering (ours):* our proposal of a capped harvest where study sets how long the town works and knowledge how fast it earns.

> Yeah, I think this actually works pretty well. A capped harvest is a very good compromise. It prevents runaway from just waiting. It actually does double duty here, because it actually encourages players to return, which is actually kind of the opposite of idle games. Idle games, well, they encourage the player to be idle, including waiting long periods of time before opening it up. Having a cap so that the player has to return to harvest negates that. That's actually a pretty good thing. At the same time, the maximum size of the harvest and the rate at which money accumulates can still be visible during gameplay. Yes, I think this is a pretty good idea.

**2026-11-27 01:26 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVG1VQVogwPQ9txevd1VXqnq`). *Answering (ours):* our "the planner needs daily study minutes, and nothing sources that number. The game's 15 minutes is a placeholder. The run will refuse until that's derived" (the run that coin prices were computed from).

> This was discussed earlier. My understanding is that there was a way to set it up so the session length doesn't matter.

*Note (ours):* Context from the record's list of corrections (`project-lead-chat-verbatim.md`); the record's Context line shows only the rate-limit notice that came between.

**2026-11-30 00:25 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVJb5m3TYMtX7jN5W2Szef1a`). *Answering (ours):* our status reply that missed his two unanswered messages.

*Excerpt; the rest of the message is on another subject.*

> I meant these things I sent you: ... This was discussed earlier. My understanding is that there was a way to set it up so the session length doesn't matter.

*Note (ours):* He re-sent the 11-27 01:26 message because it had gone unanswered (the other re-sent message is about process).

**2026-12-01 20:18 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVRDMWFGHodufJxrXYLhTEHT`). *Answering (ours):* our "Coins now work in grade 4, and the economy has no daily lesson cap anywhere."

> Why was the storehouse limit removed? Didn't that come from the resolution of an open research question? Specifically the question of how do we make sure that it doesn't matter if the person spends 15 minutes or an hour or more each day? Like, wasn't that what it was supposed to be addressed? So if that's gone, how is that being addressed now? Like, what? Actually, there's a more important question. Why are you ignoring the large set of questions that need firm, permanent, absolute solutions that are supposed to guide this project? Like, things that come from answers to those questions, those cannot be gotten rid of. They can be replaced, but as long as the question is there, the answer to that question can't be removed. And how are you making sure that that's actually respected? It seems like you aren't. In fact, it seems like you've completely fucking forgotten that this entire project is driven by questions in the first place.

**2026-12-02 00:56 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVDkuW1nm4EBWKmycZSWXnbU`). *Answering (ours):* our questions on skill prices: "Whose day. Is that billion for 15 minutes of study a day, or an hour?"

> "the first lesson earns about 10." Let's make the first be 1. Let's use the full scale.
>
> "Whose day." shouldn't matter since it's set by harvest and reviews. Assuming everything is mastered, what would you harvest the next day?  have no clue how you would relate a play time in minutes to the metrics that actually matter, here. I'm starting to think asking about daily play time in the first place was a mistake since it's impossible to even know how much a player can accomplish in that time.
>
> "Lessons stop paying for themselves." Ya, that was never the intent. The intent was just to make sure the typical player doesn't get stuck when they are ready to learn due to money troubles.
>
> "each topic already learned adds a fixed amount of review time to the next price" I don't know what time means, here.

*Note (ours):* About inspiration prices, but the point is general: daily play time is not an input.

**2026-12-03 02:02 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVPWnGc1B6VDvJgeeuT6jxYu`). *Answering (ours):* a card in the monument thread: "Does a steady slow player count as having waited, or must leave-one-out still bind them?"

> This is the third fucking time you've asked me this.

### 10. How the numbers are set

**2026-11-26 23:08 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVXsXNDLfRH7Ra3MkTzUM8nk`). *Answering (ours):* our coin-economy status listing constants ("about ×3.3 at best", about 6% per puzzle).

> Why are you listing constants? Those should be calculated, not hard coded. If these are the results of objective calculations (which trial and error are not, for the record), then it's the calculation that should have been implemented; the constant should not have been added.

**2026-11-27 01:16 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVKSZJrwYm9aTZDKGdRj73xd`). *Answering (ours):* our "I'm starting a thread to build the simulator run that coin prices are computed from."

> Why is a simulation run being used? Is that principled, here?

**2026-11-30 18:03 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVEtFQnPUHkJekQr1g7MJzyJ`). *Answering (ours):* our report that CI is gone and tests run locally, which mentioned "the coin economy".

> "the coin economy" that has to be calculated from the town data model, presumably?

**2026-12-01 20:54 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVRtFMbSPiqtkf2hiVRHjNeF`). *Answering (ours):* our "In use but never agreed by you: the economy's specific constants ..."

> "In use but never agreed by you: the economy's specific constants" I agreed that they should be determined by specific constraints. Their exact values are not something I should be passing judgement on, as that would be meaningless.

**2026-12-02 00:25 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVPstapKQTyGxKQXVEhwbSS2`). *Answering (ours):* our report that the new coin rule's growth was invisible "because it was built to keep the reference player's purchase days exactly as they are".

> "the reference player" what? there is no reference anywhere. That completely undermines the entire philosophy here. How can you say that and not feel like an idiot?

**2026-12-02 00:26 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVW3Ps52ib3Lbd8L6yRiEdzt`)

> Is "reference player" listed among the known constraints things are supposed to be calculated on top of?

**2026-12-02 00:30 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV6Hfcdjqg99HNjd8QRSJWDV`). *Answering (ours):* our list of everything else built on the reference player.

> If the constraints aren't enough, to uniquely determine a number, then you have to characterize (or ask researchers to characterize) the knobs which can be used to add new constraints. I would expect you to run common sense suggestions by me, but so far you've just done guess and check.

**2026-12-03 01:53 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV4BFM3B73YYzc8EUxxHP68c`). *Answering (ours):* our "Their coin limits and pricing wait on the coin research."

> What do you mean it's waiting on coin research? What research? As far as I'm aware, all of that research is done. What's missing?

**2026-12-03 01:57 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVATpNHav3MVpEzoMndVGQVT`). *Answering (ours):* our "every price in it was worked out for one simulated 'reference player'".

> You said the research was based on a reference player. Is this actually what the external researcher said, or is that something you made up?

*Note (ours):* Our answer: we made it up; the researchers used it because our asks told them to.

### 11. Main-currency statements that bear on coins

These are about inspiration (the learning currency), not coins. They are here because they state the incremental-game principle his coin rules also rest on, or because coin work has to respect them.

**2026-11-25 15:01 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVDBXmmXFums1M2HtkypWMFb`). *Answering (ours):* our suggestion that "A short line on what a building earns would do."

> The player *should* be told beforehand which rewards they will get prior to reviews, buildings, harvesting, etc. This information should not be opaque.

**2026-12-01 20:47 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVPbqjtSVvTb66ZRAsvMxTrK`). *Answering (ours):* our item "How big the harvest cap should be".

> "How big the harvest cap should be," why would there be a cap? The student has to play the game to do the harvest, so they will see the available lessons. The exponential curve should be what discourages idle behavior; if they idled long enough to harvest enough to pay for all available lessons, the price on all the other lessons would jump after the first purchase so they are no longer all affordable. Are you actually taking into account the exponential inefficiency of waiting without building at all? Because that's the main motivation mechanism of incremental games; idling without buying anything costs a LOT in terms of opportunity cost. There's an actual clarification that you are refusing to articulate. An actual scenario that you refuse to describe for some reason, so I cannot clarify since I don't know what you are actually worrying about.

**2026-12-02 00:49 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVKTRKjtFCKopZZkseA7veGS`). *Answering (ours):* candidate constraints for the skill-price multiplier.

*Excerpt; the rest of the message is on another subject.*

> > every purchase raises your earning rate by at least half
>
> Assuming this ONLY applies to inspiration, this could be acceptable. This doesn't work, though, since there will be hundreds of buildings for full games, maybe even thousands. 1.5^200 is ALREADY more than 10^35. So this would simply grow way too fast.

*Note (ours):* The growth-rate objection (hundreds or thousands of buildings) applies to any exponential price, coins included.

**2026-12-02 00:49 UTC**, the rest of the same message: what sets the skill price curve.

> What if we set a specific rate by the time the game ends? Like ~a billion inspiration per day?
>
> > a player who fails one lesson in five hits a money wait at most once in ten times a lesson unlocks several topics (this caps it)
>
> This makes some sense, but this is hard to reason intuitively about. I don't know what the implications of this would be.
>
> > a typical lesson does, so a short lesson needs reviews to top up
>
> Keep in mind, the vast majority of learning activities a player will do will be reviews. In the long run, lessons should be fully purchasable with review inspiration. This only creates an issue early on when there are no reviews. I'm okay cheating a little here, allowing the first lesson to be free, and the first 5 or so reward enough to unlock the next lesson. But this should skew so lessons aren't enough for new lessons, requiring some number of reviews to make up the rest. In the long run, I'd like the sum of lessons and reviews to be able to unlock available reviews at any given time.
>
> > The refund on a first attempt
>
> None. The player should feel the cost, and they also have to wait for a review, anyway. If they have nothing saved at all, reviews+whatever next harvests will have to cover the next thing.

**2026-12-02 02:04 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hVKf3dEAnLR18DkS3mcaWQGU`). *Answering (ours):* the recommendation in thread "Decide how fast lesson runs stay affordable": option B, "Each lesson's harvest pays for the next skill", against "About 14 lessons a day always affordable".

> Let's do it B.

**2026-12-02 02:42 UTC**, project chat (`cmsg_01Uy7FbGdKCpYuMgNMUbQ1hV2fhiTU6MnYuoCJwhtbV3C4`). *Answering (ours):* our question whether a player may hold one paid lesson at a time or buy ahead.

> I think it makes sense that buying immediately starts the initial lesson tutorial.

---

## What his words settle

A short index of the rules the quotes above state. Each line cites the
quotes it rests on; read them, not this line, before relying on it.

1. **Coins exist to fill downtime** with interaction that is not
   learning, and learning and reviewing, when available, dominate them
   (11-26 18:58, 19:00).
2. **Coins are a real-time currency, not harvested.** They grow steadily
   and buy things outright (11-26 19:26, 19:45).
3. **Coins are not paid for lessons or reviews** and must not work like the
   main currency (11-26 19:46, 19:47; 12-01 20:24). Learning bounds and
   amplifies them instead: every coin upgrade path bottoms out at a
   threshold only learning or reviewing passes (11-26 19:00, 19:26), and
   review interval may amplify what upgrades produce (11-26 19:49).
4. **Coins buy upgrades to buildings and the monuments.** Most purchases are
   small aesthetic flourishes on what learning built; new buildings and
   essential infrastructure belong to learning (11-26 19:29). Upgrades raise
   coin income (11-26 19:26). About a dozen per building, his suggestion
   phrased as a question (11-27 00:33); the player picks their order,
   and only how many are bought matters mechanically (11-27 00:36). Every
   upgrade has its own art (12-01 17:43, 17:55).
5. **Each upgrade costs exponentially more based on everything already
   bought, town-wide, with one uniform multiplier** (11-26 22:07). Upgrades
   of a new, little-upgraded building are cheaper, so a new building's first
   few upgrades are affordable at once; the penalty falls more on
   buildings already upgraded (11-26 22:20). Prices are not fixed and not
   by level number (12-01 20:51; 12-03 01:56).
6. **Puzzles are open-ended optimization problems** in a drag-interface
   slot, built from the same skill components, scored on several
   measures; the better the solution, the higher the coin return (11-26
   19:26, 19:38). Income from several solutions combines like a convex
   hull, or the area of a radial chart, so improving one measure never
   undoes another (11-26 19:38; 12-01 20:02).
7. **Every puzzle contributes a boost of the same nature, scaled by how well
   it was solved**, so old puzzles stay worth revisiting (11-26 22:07).
   The boosts add together and the sum multiplies coin income; puzzles are
   the best upgrades possible (11-26 22:10).
8. **One puzzle per monument; a monument is the puzzle's diegetic place**
   (11-27 00:43). Monuments are bought only with coins (11-26 19:29), cost
   more than a basic upgrade, are saved for but not excessively, and a
   player can afford one per session if they want; a meaningful cost (11-27
   01:09).
9. **Puzzles are made after the skill graph, from its components,
   Zachtronics style:** generate different puzzles until there are enough
   distinct, high-quality ones, then pick the best and most unique set; the
   set is judged as a whole (11-26 19:35; 12-03 01:26, 01:38). No cap and
   no batch size (12-03 01:38). Far fewer puzzles than skills; his 1-to-10
   is explicitly not a target (11-26 19:32).
10. **Always an incentive to build up**, whatever state the player is in
    (11-26 21:42).
11. **Everything is bought about when the content ends.** Rewards are set by
    the curve that makes everything bought roughly as the content finishes,
    and not before without waiting an exceptionally long time (11-26 22:20;
    11-27 00:20). **Leave one out:** every puzzle but one and every skill but
    one is not enough to buy everything without waiting an unreasonable time
    (11-27 00:31). The last few upgrades may contribute marginally (11-27
    00:33). In the limit the minor upgrades matter as much as the puzzles
    (11-27 00:20).
12. **The wall is an unreasonable wait, not a hard wall.** A player who
    waits an extreme time, such as a month, and then buys everything has
    hit the wall; no player would rather wait than take the next lesson
    (12-03 01:59). The month is his example; the wall's length comes from
    a well-defined method, not from it (12-07 00:06).
13. **How long a player plays each day does not matter.** He took the
    question as answered by the study-funded harvest (11-24 17:35), asked
    for it on coins (11-27 01:26, re-sent 11-30 00:25), restated it (12-01
    20:18), said daily play time is not a meaningful input because what
    matters is set by harvest and reviews (12-02 00:56), and refused to be
    asked again (12-03 02:02). Performing well should pay: a faster player earns at
    a higher rate (11-24 16:47); "three times" was an illustration, and the
    multiplier's size comes from other constraints (12-07 00:06).
14. **Seven days away is served**, and is more than he would ask (11-27
    00:12).
15. **Numbers are calculated from constraints, never typed, simulated or
    put to him as values** (11-26 22:10, 23:08; 11-27 01:16; 11-30 18:03;
    12-01 20:54; 12-02 00:30). There is no reference player (12-02 00:25).
    Exponential growth must stay sane for courses of hundreds or thousands
    of buildings (12-02 00:49).

---

## What we added, and whether it contradicts him

Everything below is ours: Claude's notes, asks, code or readings. None of
it is his goal. Items marked **contradicts** are to be fixed to agree with
his words above.

| What we added | Where | Against his words |
|---|---|---|
| The **reference player** (one simulated learner, 15 minutes a day, passes everything) on which every coin price, gate, k, F_max, puzzle bonus step and monument price was computed | notes 85, 88 §4–4c, 90 Rule R; `game/src/core/coin-schedule.ts`, `coins.ts`; stages `game/reference-path`, `game/coin-schedule` | **Contradicts** 12-02 00:25 ("there is no reference anywhere") and his 11-27 01:16 question. design.md Part B and Part C item 5 already list it; the code still uses it. |
| **Rule S**: a level's price is one day of the reference player's income at that level, by level index | note 85; `coin-schedule.ts` | **Contradicts** 11-26 22:07 (price by everything already bought, town-wide, one multiplier) and 12-01 20:51. Rule II.19's θ·g^U·b_ℓ form agrees with 22:07 and 22:20; its θ and g, computed from the reference, do not. |
| **Daily study minutes** (15 minutes, 3 hours) as an input that classes players for the coin rules | the game's `TUNING.standardDayMin` | **Contradicts** 11-27 01:26, 12-02 00:56 and 12-03 02:02 (section 9). Ask 126 no longer uses it (rewritten 12-03). |
| **The walls from each player's last lesson**: completion within 7 days and a month's leave-one-out wall, both measured from the player's own last lesson | note 138 (rewritten 12-07); ask 126 | Ours, derived from 11-26 22:07, 22:20, 11-27 00:20, 00:31, 12-03 01:59 and 12-06 23:30. With income that keeps growing after the lessons, they allow at most (T + 30)/23 puzzles for a player whose lessons take T days, against his 12-06 23:09 (count set by the skills): a contradiction among his goals, put to him as a choice (note 138 §5). |
| **Hiding the coin side** until a level past the opening exists | game screen; design.md Part B | No goal. **May contradict** 11-25 15:01 ("The player *should* be told beforehand which rewards they will get"); unchecked. |
| The **memory amplifier** U·log(1 + S)·min(1, R/0.9) and **level gates on knowledge held** | note 76; `coins.ts` | Agrees in kind with 11-26 19:00, 19:26 and 19:49. The exact formula and gate rule are ours (note 76's derivation). |
| **12 levels per building** | design.md Part B; town content | From his question "a dozen ... reasonable? What do you think?" (11-27 00:33); adopted, not ruled. |
| **Dominated area** in place of the convex hull for a puzzle's score | note 82, A9 | Agrees: he accepted it (12-01 20:02). |
| A puzzle's bonus step **ε**, the budget **F_max**, the level factor **k**, the balance rule k^(ℓ_max − 1) = F_max | notes 85, 88, 119 | Ours, derived from his 11-27 00:20 rules; every value computed on the reference player falls under the first row. |
| **Monument price** Rule M″ (the reference's base coins over the return after opening) | note 88 §4c | Built on the reference player (first row). His rule is 11-27 01:09. |
| The **puzzle count**: the most the leave-one-out wall allows | note 142; note 138 §3 | Ours, from his 12-06 23:09 and 23:11 and his month's wall (12-03 01:59). The bound in note 138 §3 makes it small unless income falls when the lessons end; see the row above. |
| **Generation batch of 120%** of the puzzle count | note 116 "Puzzle design and quality" for a few minutes on 12-03 | His own words (01:30), replaced by him at 01:38: no batch size. Already fixed. |

**Readings of ours he rejected** (listed so nobody repeats them): coin
production following review interval the way the main currency does (11-26
19:46, 19:47); "timber" or coins as the learning currency (11-26 19:45,
19:52); monuments and upgrades each taking half of coin spending (11-27
00:42); monuments as mere aesthetic purchases with the puzzle link our
invention (11-27 00:43); monuments opening free (11-27 01:09); puzzle
bonuses multiplying each other (11-26 22:10); constants listed instead of
calculated (11-26 23:08); a simulator run as the basis for prices (11-27
01:16; 12-02 00:25); fixed prices (12-03 01:56); idling as a broken wall
(12-03 01:59).
