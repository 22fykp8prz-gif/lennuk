# Core mechanics of a role-playing game

The mechanical anatomy of an RPG: how actions are resolved, what a character is
made of, how characters grow, and the systems that surround them. Computer RPGs
are the main case; tabletop games are covered as the source of most of the ideas.

**Video games first.** Each section opens with how the mechanic works when a
computer runs it, then gives the wider range of options, most of which began
at the table. Where a table of options mixes both, the note says which suits
a screen.

**How to read this file.** Mechanics are described in my own words. Published
games are named only as well-known examples of a technique; no rules text is
reproduced. The probability tables were calculated for this file and can be
relied on. Statements about what a particular published game does are from
general knowledge; treat details marked *(from memory)* as unverified. Examples
are invented and themed to a London crime caper, to sit alongside the character
data and dialect reference in this repository.

**Related files.** Story, world and quest design are in `02`. Assembling a
tabletop game is in `03`, a computer game in `04`. A worked crime-caper system
is in `05`.

---

## 1. What an RPG is, mechanically

### 1.1 The four ingredients

A game reads as an RPG when it has all four of these. Remove one and it becomes
something else.

| Ingredient | Meaning | Without it |
| --- | --- | --- |
| **A persistent character** | The player acts through one figure (or a small crew) who continues from scene to scene | A strategy or puzzle game |
| **The character is data** | Numbers and labels on a sheet decide what that character can do, separately from the player's own skill | An action game |
| **Choice with consequence** | The player decides what the character attempts, and the world answers | A film with pauses |
| **Change over time** | The character and the world are different at the end from the beginning | An arcade game |

Everything else (dice, levels, loot, dialogue trees, a referee) is a way of
delivering those four.

### 1.2 The core loop

Every RPG repeats one small cycle. Get this right before anything else.

1. **The world presents a situation.** "The lock-up is padlocked and there is
   a dog."
2. **The player chooses an action.** "I distract the dog with the kebab."
3. **The system resolves it.** A rule, a roll, or a ruling says what happens.
4. **The world changes, and so may the character.** The dog is busy; the kebab
   is gone; a neighbour's light comes on.
5. **Back to step 1** with a new situation.

In a computer RPG the machine does steps 1, 3 and 4, many times a second, and
can only offer the actions someone built: a verb with no button does not
exist. At a table a referee does them and can rule on anything. So a computer
game needs fewer, deeper systems that combine in ways the designers did not
script (fire spreads, guards hear noise, shopkeepers remember theft), while a
tabletop game can lean on judgement.

The quality of an RPG is mostly the quality of step 4. If the outcome of an
action does not change the next situation, the player learns that choices do
not matter.

### 1.3 Nested loops

The core loop sits inside larger loops. Each needs its own reward and its own
decision.

| Loop | Length | Decision | Reward | Example |
| --- | --- | --- | --- | --- |
| **Moment** | Seconds | Which action now | Immediate result | Pick the lock or kick the door |
| **Encounter / scene** | Minutes | Which approach, which resources to spend | Scene resolved, loot, information | Get past the dog and the neighbour |
| **Mission / session** | An evening, or 20 to 60 minutes of a video game | Which job, which plan, which crew | Money, experience, reputation, story beat | Empty the lock-up before the owner returns |
| **Arc** | Several missions | Which faction to back, what to build | New abilities, new territory, a rival removed | Take over the Hackney lock-ups |
| **Campaign** | The whole game | Who the character becomes | An ending | Go straight, go to prison, or run the manor |

A common failure is a strong moment loop with nothing above it (fights are fun
but pointless), or a strong campaign idea with a dull moment loop.

### 1.4 Design pillars

Pick three or four statements of what the game is about and test every
mechanic against them. A mechanic that serves no pillar is cut.

Example pillars for a crime caper:

1. **Plans go wrong.** The fun is in the recovery.
2. **Everyone knows everyone.** Reputation and favours matter more than gear.
3. **Talk first.** Violence is short, costly and a sign something failed.
4. **The clock is running.** Heat and debt always rise.

### 1.5 Mechanics express theme

What a rule rewards is what the game is about, whatever the cover says.

| If you want players to feel | Give them | Avoid |
| --- | --- | --- |
| Heroic power | Rising numbers, big damage, enemies that fall | Random instant death |
| Vulnerability | Few hit points, lasting wounds, scarce healing | Full recovery after every fight |
| Cleverness | Information as a reward, many routes, rules for preparation | Problems only solvable by a damage roll |
| Greed | Loot that tempts risk, debts, upkeep | Money with nothing to buy |
| Pressure | Clocks, countdowns, limited rests | Unlimited time to prepare |
| Swagger | Rules that reward style: flashbacks, banter bonuses, reputation | Penalties for anything not optimal |
| Moral weight | Costs that cannot be undone; choices between two goods or two harms | A karma meter with a best answer |

**Experience points are the loudest signal.** If the game awards experience
for kills, players kill. If it awards it for recovered loot, they steal and
avoid fights. If it awards it for acting on a character's flaw, they get
themselves into trouble on purpose.

---

## 2. Resolution systems

### 2.1 The anatomy of a check

Every resolution mechanic has the same five parts.

| Part | Question | Typical options |
| --- | --- | --- |
| **Trigger** | When do we use the rules at all? | When the outcome is uncertain and both results are interesting |
| **Inputs** | What does the character bring? | Attribute, skill, gear, situation, help |
| **Randomiser** | Where does uncertainty come from? | Dice, cards, hidden information, player skill, none |
| **Target** | What must be beaten? | Fixed number, difficulty set by the referee, an opponent's result |
| **Output** | What comes back? | Yes/no, degrees of success, a cost, an amount |

**When not to roll.** If failure would be dull ("you don't find the clue, so
nothing happens"), or success is certain, or nothing is at stake, do not
resolve; narrate. Each roll should be able to change the situation.

### 2.2 Resolution on a computer

A computer RPG answers three questions before it picks any dice.

**1. Whose skill decides: the player's or the character's?**

| Mode | What decides a hit | Role of statistics |
| --- | --- | --- |
| **Turn-based** | A hidden or shown roll against the character's numbers | Everything |
| **Real time with pause** | Rolls on a timer; the player sets orders | Nearly everything |
| **Action** | The player's aim and timing; the hit box either connects or not | Size of the effect: damage, stamina cost, cooldown |
| **Hybrid** | Player aims, then a roll or spread cone adjusts | Shared; easy to get wrong |

A visible hit that the dice then call a miss is the classic complaint about
early first-person RPGs. If the player aims, let aim decide whether, and
statistics decide how much.

**2. Is the roll shown or hidden?**

| Choice | Effect | Example *(from memory)* |
| --- | --- | --- |
| **Shown dice** | Drama, a tabletop feel, clear blame on luck; slower | *Baldur's Gate 3* animates the d20 |
| **Shown percentage** | Informed decisions; invites complaint when 95% misses | *XCOM*, *Fallout*'s targeting mode, *Disco Elysium* (2d6 under the hood) |
| **Hidden roll, visible result** | Fast; the player learns by feel | Most action RPGs' critical hits |
| **Fully hidden** | The world seems to react naturally; players cannot plan | Background detection and persuasion checks |

Show the odds wherever the player is choosing between risks. Keep a combat log
or tooltip so a curious player can see how a number was reached.

**3. Should the randomness be honest?**

People judge luck badly: a 90% shot that misses twice feels like a bug.
Computers can quietly correct for it, which dice cannot.

| Technique | How it works |
| --- | --- |
| **Streak protection** | Each miss raises the next chance a little; each hit resets it. Sometimes called pseudo-random distribution; *Dota 2* uses it for some effects *(from memory)* |
| **Averaged rolls** | Roll twice and average, so high chances succeed more often than stated and low ones less. Associated with *Fire Emblem* *(from memory)* |
| **Hidden help** | Lower difficulties add unseen bonuses after misses. Reported of *XCOM 2* *(from memory)* |
| **Pity timer** | A rare drop becomes certain after enough failures |
| **Shuffled bag** | Outcomes are drawn from a fixed set without replacement, so results cannot cluster |
| **Fixed seed** | The roll is decided in advance, so reloading gives the same result |

**What the machine makes possible.** Fractions and percentages nobody would
track by hand; damage per second; cooldowns in tenths of a second; dozens of
stacking modifiers; per-enemy threat tables; distance, light and noise
measured continuously; statistics that rise by use. The risk is opacity:
every hidden number needs somewhere in the interface where it can be read.

**Save-scumming and fail-forward.** If a player can reload, any failed roll
they dislike will be rerolled, and the game becomes a patience test. Options:

| Approach | How |
| --- | --- |
| **Make failure worth keeping** | A failed check opens a different scene, line or route of equal interest. *Disco Elysium* is the usual example |
| **Fix the seed** | Reloading repeats the result; the player must change approach |
| **Decide early** | Roll when the area loads, not when the chest is opened |
| **Restrict saving** | Single autosave, checkpoints, or an optional "honour" mode |
| **Retry at a cost** | Failed checks can be retried only after raising the skill or spending a resource |
| **Remove the roll** | Use thresholds: skill 5 opens the lock, skill 4 does not |

The best defence is the first. A player who is curious about what failure
looks like does not reload.

The dice systems below come from tabletop play; computer RPGs use them
directly (licensed games), disguise them as percentages, or replace them with
player skill. The maths is the same wherever it runs.

### 2.3 Single die, roll over: the d20

Roll one twenty-sided die, add a bonus, meet or beat a target number.
Popularised by *Dungeons & Dragons*.

- Every result is equally likely (a flat distribution).
- **Each +1 is worth exactly 5 percentage points**, wherever you are on the scale.
- The swing is large: a novice can beat an expert fairly often.

| Needed on the die | Chance |
| --- | --- |
| 2+ | 95% |
| 5+ | 80% |
| 8+ | 65% |
| 11+ | 50% |
| 14+ | 35% |
| 17+ | 20% |
| 20 | 5% |

Formula: chance = (21 − number needed) × 5%, capped between 5% and 95% if a
natural 1 always fails and a natural 20 always succeeds.

**Good for:** heroic games, fast arithmetic, easy tuning. **Weak at:** making
skill feel reliable; a +3 expert still fails often.

### 2.4 Single die, roll under: percentile (d100)

Skills are percentages; roll two ten-sided dice as tens and units and get equal
to or under the skill. Popularised by *RuneQuest* and *Call of Cthulhu*.

- The chance is printed on the sheet: Locksmith 62% means 62%.
- Modifiers are usually big steps (plus or minus 10 or 20), or a division
  (half skill for hard, a fifth for extreme).
- Degrees are easy to bolt on: roll under a tenth of the skill for a critical;
  doubles (11, 22, 33) as special results.

**Good for:** transparency, gritty and investigative games, skill-use
advancement. **Weak at:** long skill lists and fiddly modifiers.

### 2.5 Two dice added: 2d6

Adding dice makes a triangle: middle results are common, extremes rare.

| Roll at least | Chance |
| --- | --- |
| 2 | 100% |
| 3 | 97.2% |
| 4 | 91.7% |
| 5 | 83.3% |
| 6 | 72.2% |
| 7 | 58.3% |
| 8 | 41.7% |
| 9 | 27.8% |
| 10 | 16.7% |
| 11 | 8.3% |
| 12 | 2.8% |

A +1 is worth about 14 to 17 points near the middle and under 6 at the edges,
so **small bonuses matter a great deal** and the bonus range must stay narrow
(roughly −1 to +3).

**The three-band version.** *Apocalypse World* and its descendants read 2d6 +
stat as: 6 or less, a miss; 7 to 9, success with a cost; 10 or more, full
success.

| Stat | Miss (6−) | Success with cost (7–9) | Full success (10+) |
| --- | --- | --- | --- |
| −1 | 58.3% | 33.3% | 8.3% |
| 0 | 41.7% | 41.7% | 16.7% |
| +1 | 27.8% | 44.4% | 27.8% |
| +2 | 16.7% | 41.7% | 41.7% |
| +3 | 8.3% | 33.3% | 58.3% |

Notice the middle band stays near 40% across the whole range. That is the
point: most rolls produce a complication, which keeps the story moving.

### 2.6 Three dice added: 3d6

A true bell curve. Used roll-under by *GURPS* and roll-over in several others.

| Roll this or less | Chance | | Roll this or less | Chance |
| --- | --- | --- | --- | --- |
| 3 | 0.5% | | 11 | 62.5% |
| 4 | 1.9% | | 12 | 74.1% |
| 5 | 4.6% | | 13 | 83.8% |
| 6 | 9.3% | | 14 | 90.7% |
| 7 | 16.2% | | 15 | 95.4% |
| 8 | 25.9% | | 16 | 98.1% |
| 9 | 37.5% | | 17 | 99.5% |
| 10 | 50.0% | | 18 | 100% |

A skill of 10 succeeds half the time; 13 succeeds five times in six; 16 almost
never fails. Experts are reliable, and a −4 penalty is crushing for an average
character but survivable for a master. **Good for:** realism and competence.
**Weak at:** drama from wild swings.

### 2.7 Dice pools: count successes

Roll a handful of dice equal to attribute plus skill; each die that meets a
threshold is a success. Popularised by *Shadowrun* and the *World of Darkness*
games.

Six-sided dice, success on 5 or 6 (one chance in three per die):

| Dice | At least 1 success | At least 2 | At least 3 | At least 4 | Average successes |
| --- | --- | --- | --- | --- | --- |
| 1 | 33.3% | – | – | – | 0.33 |
| 2 | 55.6% | 11.1% | – | – | 0.67 |
| 3 | 70.4% | 25.9% | 3.7% | – | 1.00 |
| 4 | 80.2% | 40.7% | 11.1% | 1.2% | 1.33 |
| 6 | 91.2% | 64.9% | 32.0% | 10.0% | 2.00 |
| 8 | 96.1% | 80.5% | 53.2% | 25.9% | 2.67 |

Ten-sided dice, success on 8 or more (30% per die): at least one success with
1 to 6 dice is 30%, 51%, 65.7%, 76%, 83.2%, 88.2%.

- Two dials: the number of dice (ability) and the number of successes needed
  (difficulty). Change the die threshold as well and it becomes hard to judge;
  use two dials at most.
- Each extra die helps less than the one before (diminishing returns).
- The count of successes gives degrees of success for free.
- Players enjoy rolling a fistful of dice. Probabilities are hard to see at
  the table.

### 2.8 Dice pools: keep the highest

Roll a pool of six-sided dice and read only the best die: 1 to 3 fails, 4 or 5
succeeds with a consequence, 6 succeeds cleanly, two or more sixes is a
critical. Popularised by *Blades in the Dark*.

| Dice | Fail (1–3) | Success with consequence (4–5) | Clean success (one 6) | Critical (two or more 6s) |
| --- | --- | --- | --- | --- |
| 0 (roll two, keep lowest) | 75.0% | 22.2% | 2.8% | – |
| 1 | 50.0% | 33.3% | 16.7% | – |
| 2 | 25.0% | 44.4% | 27.8% | 2.8% |
| 3 | 12.5% | 45.4% | 34.7% | 7.4% |
| 4 | 6.2% | 42.0% | 38.6% | 13.2% |
| 5 | 3.1% | 37.1% | 40.2% | 19.6% |
| 6 | 1.6% | 31.9% | 40.2% | 26.3% |

Outright failure vanishes quickly, but trouble stays common. That suits
competent rogues whose plans always snag. There is no target number; difficulty
is expressed by how bad the consequence is and how much the success achieves.

### 2.9 Step dice

The size of the die is the rating: a weak skill rolls a four-sided die, a
strong one a twelve-sided die. Popularised by *Savage Worlds* and the *Cortex*
family.

| Die | Average | Chance of 4 or more | With a spare d6 rolled alongside, best one counts |
| --- | --- | --- | --- |
| d4 | 2.5 | 25% | 62.5% |
| d6 | 3.5 | 50% | 75% |
| d8 | 4.5 | 62.5% | 81.3% |
| d10 | 5.5 | 70% | 85% |
| d12 | 6.5 | 75% | 87.5% |

Growth is tangible but coarse: five steps. The spare-die column shows how a
"hero die" flattens the gap between novice and expert.

### 2.10 Opposed rolls

Both sides roll and the higher total wins. On a d20 each:

| Bonus advantage | Win | Tie | Lose |
| --- | --- | --- | --- |
| 0 | 47.5% | 5.0% | 47.5% |
| +2 | 57.3% | 4.5% | 38.3% |
| +5 | 70.0% | 3.8% | 26.3% |
| +10 | 86.3% | 2.5% | 11.3% |

Two dice double the randomness: a +5 expert still loses one contest in four.
If skill should count, have only one side roll against the other's fixed score
(score = 10 + bonus is the usual conversion). Always state who wins ties.

### 2.11 Advantage and disadvantage

Roll twice and take the better (or worse) result. Popularised by the fifth
edition of *Dungeons & Dragons*.

| Base chance | With advantage | With disadvantage |
| --- | --- | --- |
| 5% | 9.8% | 0.3% |
| 25% | 43.8% | 6.3% |
| 50% | 75.0% | 25.0% |
| 75% | 93.8% | 56.3% |
| 95% | 99.8% | 90.3% |

Worth about +5 on a d20 in the middle of the range and about +1 at the
extremes. It replaces a pile of small modifiers with one question ("is this
going your way or not?"), does not stack, and never makes the impossible
possible. The average of the better of two d20s is 13.8, against 10.5.

### 2.12 Exploding dice

When a die shows its maximum, roll it again and add. An exploding six-sided
die averages 4.2 instead of 3.5; an exploding ten-sided die 6.1 instead of 5.5.
The average barely moves, but the ceiling disappears, so a bottle over the head
can occasionally fell a heavyweight. Use it when rare shocks suit the tone.

### 2.13 Cards

A deck is a randomiser with memory.

| Property | Effect |
| --- | --- |
| Drawing without replacement | Luck evens out; after a run of low cards, high ones are due |
| A hand of cards | The player chooses when to spend good results: luck becomes a resource |
| Suits and faces | Extra information per draw: suit can pick the kind of complication |
| Jokers | Built-in rare events |
| Reshuffle trigger | A natural pacing beat |

Deck-building computer RPGs use exactly these properties: the hand is the
action menu and the draw is the dice.

### 2.14 Diceless and bidding systems

| Method | How it works | Known from |
| --- | --- | --- |
| **Ranked comparison** | Higher rating wins unless the fiction changes the terms | *Amber Diceless* |
| **Resource bid** | Spend points from a limited pool to succeed; the question is when, not whether | *Gumshoe* general abilities (with a small die), *Nobilis* |
| **Token economy** | Accept a setback to earn a token; spend one to take control | *Fate*, many story games |

Most action RPGs are "diceless" in this sense: the player's aim and timing
supply the uncertainty, and stamina or cooldowns are the bid.

### 2.15 Degrees of success

A plain pass or fail wastes information. Options, from least to most detailed:

| Scheme | How | Example |
| --- | --- | --- |
| **Binary** | Pass or fail | The safe opens, or not |
| **Critical ends** | The best and worst results do something extra | Natural 20 doubles damage |
| **Margin** | Each few points over the target is a step | Beat it by 5: also quietly |
| **Three bands** | Fail, success at a cost, clean success | Open, but the alarm trips |
| **Counted successes** | Each success buys one effect | Open, quick, quiet: pick two |

**Success at a cost** is the most useful single idea in modern design. Typical
costs: time, noise, a resource, harm, a worse position, a new threat, owing a
favour, leaving evidence.

**Fail forward.** A failure should change the situation, never merely stop
play. The lock does not open *and* the patrol turns the corner. The player now
has a new decision.

**Position and effect.** Before a roll, agree two things: how bad it gets if
it goes wrong (position) and how much is gained if it goes right (effect).
*Blades in the Dark* makes this explicit. It lets one roll cover very different
gambles without changing the dice.

### 2.16 Choosing a system

| You want | Consider |
| --- | --- |
| A computer game where the player aims | Player skill for whether; statistics for how much; thresholds for locks and dialogue |
| A turn-based computer game | Percentages the interface can show, with streak protection |
| Swingy heroics, simple maths | d20 roll-over |
| Transparent odds, gritty feel | Percentile roll-under |
| Reliable experts, realism | 3d6 |
| A complication on most rolls | 2d6 in three bands, or keep-highest pool |
| The pleasure of many dice | Success-counting pool |
| Visible growth in the hand | Step dice |
| Luck as something to manage | Cards or bidding |
| Tension without numbers | A physical mechanism such as a tower |

Three tests for whatever you choose:

1. **Can a player estimate their chance in two seconds?**
2. **Does a typical character succeed at their speciality about two times in
   three?** Much lower feels incompetent; much higher makes rolling pointless.
3. **How many steps of improvement fit before the system breaks?** A 2d6 game
   has perhaps four; a percentile game has dozens.

---

## 3. Characters as data

**On a computer.** The character sheet is a database the game reads every
frame, so it can hold far more than a paper sheet: hidden values, dozens of
derived numbers, per-skill experience. Three consequences. First, the
**character creator** is the player's first hour: offer presets, explain each
number in a tooltip, and preview what a choice does. Second, players cannot
judge a build before playing it, so allow **respecialisation** (free early,
costly later) or accept that some will restart. Third, every statistic needs a
visible effect in play; a number that only changes another number goes unread.

### 3.1 The layers of a character sheet

| Layer | What it is | Examples |
| --- | --- | --- |
| **Attributes** | Broad innate capacities, few in number | Strength, Wits, Nerve, Charm |
| **Skills** | Learned, narrower abilities | Locks, Driving, Brawling, Fast Talk |
| **Derived statistics** | Calculated from the above | Hit points, carrying capacity, initiative |
| **Traits** | Descriptive labels with mechanical weight | "Ex-boxer", "Owes the Greek", "Never forgets a face" |
| **Special abilities** | Rule-breaking permissions | Reroll a failed getaway; always has a tool for the job |
| **Gear** | External capability | Van, crowbar, a bent constable |
| **Bonds** | Ties to other characters | Loyal to his mum; distrusts the new lad |
| **Drives and flaws** | What pulls the character into trouble | Greedy, proud, in debt, soft on a sibling |
| **Trackers** | Things that go up and down | Health, stress, cash, heat |

### 3.2 Attributes

- **Count.** Three to six is typical. Fewer is faster; more gives finer
  distinctions.
- **Split by what the game is about.** A dungeon game needs physical detail. A
  caper needs several kinds of social and mental ability and perhaps one
  physical one.
- **Two styles.** *What you are* (Strength, Intelligence) or *how you act*
  (Forceful, Sneaky, Clever, as in *Fate Accelerated*; or action ratings such
  as Prowl, Sway, Wreck in *Blades in the Dark*).
- **Test.** Every attribute should be the best choice for some viable
  character. If one is always the least useful (a "dump stat"), merge or cut
  it.

Example set for a caper: **Graft** (physical work and violence), **Nous**
(perception, planning, technical skill), **Front** (confidence, lies,
intimidation), **Bottle** (nerve under pressure), **Connections** (who you
know).

### 3.3 Skills

| Decision | Options | Note |
| --- | --- | --- |
| How many | 8 to 12 broad; 20 to 30 medium; 50+ granular | Each skill must come up at least once a session or it is a trap |
| Link to attributes | Fixed pairing; free pairing; none | Free pairing ("Front + Driving to look like a cabbie") rewards invention |
| Rating scale | 0 to 5 dots; percentages; die sizes; bonus | Match the resolution system's headroom |
| Untrained use | Allowed at a penalty; forbidden for technical skills | State it once, clearly |
| Specialities | Narrow bonus inside a broad skill | Cheap way to make characters differ |

Beware of **skill taxes** (things every character must buy, such as
perception) and **overlap** (Stealth, Sneak and Hide as three skills).

### 3.4 Derived statistics

Calculated values tie the sheet together but hide dependencies. Keep them few
and show the formula on the sheet. Typical ones: health (from toughness),
defence (from agility and armour), initiative, carrying capacity, starting
money, number of contacts.

### 3.5 Traits, tags and aspects

Short phrases instead of numbers.

| Type | Function | Known from |
| --- | --- | --- |
| **Tag** | Present or absent; grants permission or a fixed bonus | *Apocalypse World* gear tags |
| **Aspect** | A phrase that can be invoked for a bonus or compelled against the character in return for a reward | *Fate* |
| **Distinction** | A phrase rolled as a die, at a smaller size when it is a hindrance | *Cortex* |
| **Perk / feat / talent** | A discrete rule exception | Many |

A good trait is **double-edged**. "Known Face" opens doors in Bethnal Green
and gets you recognised at the scene. A trait that is only ever good is a
bonus with extra words.

### 3.6 Classes, classless and playbooks

| Approach | How it works | Strength | Cost |
| --- | --- | --- | --- |
| **Classes** | Pick an archetype that fixes abilities and progression | Clear roles; fast creation; easy balance | Less freedom; odd concepts do not fit |
| **Classless (point-buy)** | Spend points on anything | Any concept possible | Slow; easy to build badly; specialists dominate |
| **Playbooks** | A class that also carries story questions, relationships and its own advancement | Characters arrive with drama built in | One of each per group; narrow |
| **Backgrounds / careers** | Past jobs grant skill packages | Characters feel lived-in | Needs many lists |

Roles for a crime crew, usable as classes or playbooks: **the Face** (talker),
**the Brains** (planner), **the Muscle**, **the Wheels** (driver), **the Peterman**
(safes and locks), **the Fence** (goods and money), **the Inside Man**, **the
Fixer** (contacts). Each should have one thing only they can do.

### 3.7 Drives, flaws and bonds

Numbers say what a character can do. These say what they *will* do.

| Element | Mechanical hook |
| --- | --- |
| **Drive / goal** | Experience when pursued or achieved |
| **Flaw / vice / trouble** | A reward when it causes a problem; a way to recover stress by indulging it |
| **Belief / code** | Bonus when acting on it; penalty or stress when breaking it |
| **Bond** | Bonus when helping or protecting that person; a lever for enemies |
| **Debt / obligation** | A recurring cost or demand |
| **Secret** | A clock that fills when it is risked |

Pay the player at the moment the flaw bites (a token, experience, a stress
reduction), so playing the flaw is a good move, not a sacrifice.

### 3.8 Character creation methods

| Method | How | Good for | Risk |
| --- | --- | --- | --- |
| **Random roll** | Dice decide attributes | Speed, surprise, old-school play | Unequal characters |
| **Standard array** | A fixed set of numbers to assign | Fairness, speed | Samey characters |
| **Point-buy** | Spend a budget, usually with rising costs | Control | Optimisation, slow |
| **Pick lists** | "Choose two of these six" | Speed with identity | Limited range |
| **Lifepath** | Step through childhood, jobs and events, each granting abilities | Rich history; hooks | Long; needs many tables |
| **Template / pregenerated** | Take a finished package and tweak | Beginners, one-off games | Less ownership |

**Group creation.** Whatever the method, add steps that tie characters
together: a shared job that went wrong, one thing each owes another, who they
would not grass up. For a crew game, create the crew as a character too (its
patch, its boss, its debts).

---

## 4. Progression

**On a computer.** Progression is the main reward loop of most computer RPGs:
a steady drip of numbers, unlocks and loot. The machine can count anything
(kills, steps, locks picked, lines of dialogue chosen), so the question is
what to count and how often to pay out. Small frequent rewards hold attention;
rare large ones give the game its landmarks. Plan both.

### 4.1 What experience rewards

| Award for | Players will | Suits |
| --- | --- | --- |
| Defeating enemies | Seek fights | Combat games |
| Treasure recovered | Avoid fights, take risks for loot | Old-school dungeon play; capers |
| Completing objectives | Follow the plot | Story-led games |
| Reaching milestones | Stop tracking numbers | Long narrative campaigns |
| Using a skill | Repeat actions; choose risky uses | Simulation |
| Failing | Attempt hard things | Games about learning and struggle |
| Acting on flaws, bonds, beliefs | Create drama | Character-led games |
| Discovery | Explore | Open worlds |
| End-of-session questions | Steer toward what the questions name | Any; cheap and effective |

End-of-session questions for a caper: Did we pull off a job? Did someone's
flaw land us in it? Did we learn something about a rival firm? Did anyone pay
or call in a favour?

### 4.2 Progression structures

| Structure | How it works | Strength | Weakness |
| --- | --- | --- | --- |
| **Levels** | Thresholds grant a bundle of improvements | Clear, exciting moments; easy balance | Lumpy; little choice unless options are added |
| **Point spend** | Experience buys individual improvements | Flexible | Specialists pull ahead; hard to balance |
| **Improve by use** | Skills used (or failed) get a chance to rise | Feels organic | Grinding; bookkeeping |
| **Milestone** | Everyone advances at story beats | No bookkeeping | No link between action and reward |
| **Talent trees** | Unlock nodes with prerequisites | Planning; build identity | False choices; "tax" nodes |
| **Gear** | Power comes from equipment | Tangible; tradeable; can be lost | Characters feel interchangeable |
| **Reputation and assets** | Power is standing, territory, people | Fits crime, politics, business | Abstract; needs faction rules |

Most games combine two or three. A caper suits modest personal growth plus
strong crew and reputation growth: the characters stay mortal while their firm
gets bigger.

### 4.3 Skill trees

The standard advancement interface of computer RPGs.

| Shape | How it works | Effect |
| --- | --- | --- |
| **Linear track** | One path per skill line; spend to move along it | Clear, little choice |
| **Branching tree** | Nodes with prerequisites; branches exclude or delay each other | Build identity; planning |
| **Web / grid** | One large shared graph, entered from a class-specific start | Great freedom; overwhelming; *Path of Exile*, *Final Fantasy X* |
| **Perk list** | Flat list gated by statistics or level | Flexible; *Fallout* |
| **Use-based ranks** | Using a skill levels it and unlocks its perks | Organic; exploitable; *The Elder Scrolls* |

| Node type | Purpose | Warning |
| --- | --- | --- |
| **Passive number** | +5% damage | Dull alone; use as connective tissue |
| **Active ability** | A new button | Limit how many can be equipped |
| **Modifier** | Changes how an ability behaves | The most interesting kind |
| **Keystone** | A large effect with a drawback | Defines a build |
| **Capstone** | End-of-branch reward | Must be worth the journey |
| **Tax node** | A weak node that must be bought to reach a good one | Avoid |

Rules of thumb: every level-up should include one real decision; show the
whole tree from the start so players can plan; give each branch a different
way to play, not a different colour of damage; cap equipped abilities so
choices stay meaningful; price respecialisation so experiments are possible.

### 4.4 Power curves

How fast do numbers grow, and how does the world keep up?

| Curve | Shape | Effect |
| --- | --- | --- |
| **Flat** | Almost no numeric growth | Old enemies stay dangerous; progression is options and assets |
| **Linear** | A fixed amount per level | Steady; easy to tune |
| **Stepped** | Plateaus with jumps at tiers | Clear phases of play |
| **Exponential** | Each level multiplies | Early content becomes trivial; common in video games |
| **Bounded** | Growth capped in a narrow band | A mob of weak foes remains a threat; fifth-edition *D&D* aims for this |

Tuning questions:

1. **How many sessions or hours per advance?** Often one small gain per
   session and a large one every three to five, at the table.
2. **What does one advance change?** Roughly a 5 to 10 percentage point gain
   in a speciality feels noticeable without breaking things.
3. **Does the world scale?** If enemies always match the character's level,
   growth is cosmetic. If nothing scales, content is trivial or impossible.
   Common compromise: regions or factions with fixed tiers.
4. **Is there a cap?** Decide what the end state looks like and work backwards.
5. **Cost growth.** Rising costs per rank (1, 2, 3, 4…) favour breadth; flat
   costs favour specialists.

Decide the intended time per level first, then set experience thresholds and
rewards to produce it.

---

## 5. Resources and attrition

Resources create decisions: spend now or save. A resource with no trade-off is
bookkeeping.

**On a computer.** Bookkeeping is free, so the design question is rhythm.

| Resource | Refills | Rhythm it creates |
| --- | --- | --- |
| **Cooldown** | Seconds, per ability | Rotations; use it or waste it |
| **Stamina** | Seconds, shared by attack and defence | Moment-to-moment risk in action combat |
| **Mana / energy** | Slowly, or by potion | Rationing across a fight |
| **Regenerating health** | Out of combat | Every fight starts fresh; no attrition |
| **Health with limited heals** | At a checkpoint (the refillable flask of the *Souls* games) | Attrition between checkpoints |
| **Consumables** | Bought or found | Hoarding; players save them forever unless capped or refilled |
| **Charges per rest** | At camp or inn | The tabletop day, with a rest button |
| **Durability** | Repair | A money sink; often disliked |

Decide whether the unit of challenge is the single fight (refill everything
after it) or the run between safe points (refill only there).

### 5.1 Health models

| Model | How it works | Feel |
| --- | --- | --- |
| **Hit points** | A pool reduced by damage; fine until zero | Heroic, simple, abstract |
| **Hit points with thresholds** | Penalties at half or below | Adds a turning point |
| **Wound levels** | A short track: bruised, hurt, badly hurt, out; each with a penalty | Gritty; can spiral |
| **Conditions** | Named injuries with specific effects ("Broken Hand: no fine work") | Vivid, low on arithmetic |
| **Harm as tags by severity** | Lesser, moderate, severe boxes holding descriptions | Narrative weight |
| **Stress then consequences** | A buffer that clears quickly, then lasting injuries | Two speeds of harm |

**The death spiral.** If wounds impose penalties, the first hit tends to
decide the fight. That is realistic and discourages brawling, which suits a
gritty caper, but give players a way out (surrender, flight, a bought-off
consequence).

### 5.2 Other tracks

| Track | Represents | Typical recovery |
| --- | --- | --- |
| **Stress / strain** | Effort and nerve spent to push a roll or resist a consequence | Indulging a vice, rest |
| **Sanity / composure** | Mental stability | Slow; sometimes never |
| **Luck / fate / hero points** | Player control over the dice | Per session, or earned by accepting trouble |
| **Ammunition / supplies** | Consumables | Purchase |
| **Time** | The universal resource | None |

### 5.3 Meta-currency

A token the *player* spends, with no direct equivalent in the fiction.

| Use | Effect |
| --- | --- |
| Reroll or add a bonus | Smooths bad luck |
| Declare a fact | "I know the barman here" |
| Soak a consequence | Stay in the scene |
| Act out of turn | Tempo |
| Activate a flashback | Retroactive preparation |

Earning it by accepting complications creates a loop: trouble now buys control
later. Keep the pool small (three to five) so each spend is a decision.

### 5.4 Tracking consumables

| Method | How |
| --- | --- |
| **Exact count** | Tick off each round and each tenner |
| **Usage die** | Roll a die after use; on a low result it steps down a size; at the smallest, a low roll means empty. Popularised by *The Black Hack* |
| **Load slots** | Declare a light, normal or heavy load, then name items as they are needed, up to the limit |

### 5.5 Recovery and the adventuring day

Where resources return decides the rhythm of play.

| Recovery | Consequence |
| --- | --- |
| Per encounter | Every fight at full strength; no attrition; set-piece design |
| Per rest, with rests limited | A run of encounters wears the group down; pacing matters |
| Per mission | Each job is a self-contained resource puzzle |
| Slow (days or weeks) | Injury changes the next several sessions; caution |
| Costly (money, favours, a doctor who asks no questions) | Recovery becomes story |

### 5.6 Death and failure

| Option | How it plays |
| --- | --- |
| **Death at zero** | High stakes; replacement characters needed |
| **Dying track** | A few rounds or rolls in which allies can help |
| **Out of the scene** | Defeated characters are captured, robbed or left for dead |
| **Lasting scar** | Survive, with a permanent mark or lost ability |
| **Player's choice** | The player decides if this is a fitting end |
| **Concession** | Give up before defeat, on your own terms, for a reward |
| **Reload** | Video-game default; failure costs time |

Design failure states other than death. In a caper the interesting failures
are prison, debt, a ruined reputation, a hostage, a partner who talked.

---

## 6. Conflict

### 6.1 Combat modes in computer RPGs

The first decision, because every other number depends on it.

| Mode | How it plays | Depth comes from | Cost |
| --- | --- | --- | --- |
| **Turn-based, grid or free movement** | Time stops for each decision | Positioning, action economy, resource use | Slow; long fights drag |
| **Turn-based, menu** | Parties trade actions in a line-up | Party composition, elemental weaknesses, turn order | Abstract |
| **Real time with pause** | Continuous; orders given while paused | Party tactics, pre-buffing, positioning | Needs good companion behaviour and readable feedback |
| **Cooldown-based real time** | Abilities on timers, targets locked | Rotations, threat, group roles | Many buttons; relies on interface |
| **Action** | Player aims, dodges and times attacks | Enemy patterns, stamina, spacing | Player skill may outweigh the build |
| **Hybrid** | Free movement with slowed-time targeting or a switch between modes | Tries to serve both | Twice the tuning |

**Action combat vocabulary.** *Telegraph*: the wind-up that warns of an
attack. *Invulnerability frames*: the instants of a dodge when hits pass
through. *Stagger / poise*: how much punishment interrupts an action.
*Hit stun*: the moment a struck target cannot act. *Animation commitment*:
whether a swing can be cancelled. These, with stamina, are the "statistics"
the player actually feels.

**What statistics should change in action combat.** Damage numbers alone make
enemies into sponges. Chance to hit makes visible hits miss. New abilities,
shorter cooldowns, more stamina, wider dodge windows and new enemy weaknesses
are usually more satisfying.

**Threat and enemy behaviour.** In real-time group combat, each enemy keeps a
threat score per character (damage and healing raise it; taunts set it) and
attacks the highest. That one table creates the tank, healer and damage-dealer
roles. Simpler games give enemies a few readable states: idle, alert, attack,
flee.

The rest of this section applies to any mode; turn-based systems use it most
directly.

### 6.2 Initiative: who acts when

| System | How it works | Effect |
| --- | --- | --- |
| **Rolled order, fixed** | Everyone rolls once; cycle in that order | Predictable; slow start |
| **Side by side** | All of one side, then the other | Fast; favours whoever goes first |
| **Popcorn** | Whoever just acted picks who goes next | Tactical; engaging |
| **Card draw** | Each actor gets a card; act in card order | Visible, lively; *Savage Worlds* |
| **Tick / timeline** | Each action costs time units; the actor furthest back goes next | Fine-grained; fast weapons matter |
| **Spotlight** | The referee moves attention where the fiction demands; no order | Cinematic; needs a fair referee |

### 6.3 Action economy

What can one character do in a turn? This is the hidden core of tactical
balance.

| Model | Structure |
| --- | --- |
| **One action** | Do one thing, moving included or free |
| **Move plus action** | The common baseline |
| **Typed actions** | Main action, minor action, movement, reaction |
| **Action points** | A budget; each activity has a cost. *Fallout*, *XCOM*-style variants |
| **Three flexible actions** | Any mix, with repeat attacks penalised. *Pathfinder* second edition |
| **Success spend** | The roll produces points to buy effects |

**Numbers of actions beat size of actions.** Four weak enemies with four
actions usually beat one strong enemy with one. A lone boss needs extra
actions, reactions, or effects that happen between turns. Anything that grants
an extra action or removes an enemy's action (stun, summon, haste) is the
strongest effect in the game; price it accordingly.

### 6.4 Positioning

| Model | How | Suits |
| --- | --- | --- |
| **Grid** | Squares or hexes; exact distances | Tactical play; video games |
| **Zones** | A few named areas ("the bar", "the car park"); moving between them costs an action | Fast, descriptive |
| **Range bands** | Close, near, far, relative to each other | Chases, gunfights |
| **Theatre of the mind** | Description only | Small fights; narrative games |

Zones with features work well for brawls: "Behind the bar: cover, bottles to
hand"; "The stairs: narrow, one at a time".

### 6.5 Attack and defence maths

Decide what a hit means and how defence works.

| Scheme | Attack | Defence |
| --- | --- | --- |
| **Static defence** | Roll against a fixed number | Armour or agility sets the number |
| **Active defence** | Attacker rolls to hit; defender rolls to dodge or parry | Two rolls, more agency, slower |
| **Opposed** | Both roll once; difference is the effect | Fast; swingy |
| **Automatic hit** | No attack roll; roll damage only | Very fast; *Into the Odd* |
| **Player-facing** | Players roll to hit and to avoid; the referee never rolls | Keeps attention on players |

**Target hit rate.** About 60 to 70% for player characters against typical
enemies feels good. Below half, turns feel wasted. Enemies can hit less often
but harder.

**Expected damage per attack** = chance to hit × average damage, plus chance
of a critical × the extra critical damage.

### 6.6 Damage and armour

| Armour model | Effect |
| --- | --- |
| **Harder to hit** | Fewer hits, full damage each |
| **Damage reduction** | Every hit lands for less; small weapons become useless against heavy armour |
| **Armour save** | A roll to cancel the hit |
| **Threshold** | Damage under a value is ignored; over it, a wound |

Damage can be rolled, fixed by weapon, or taken from the margin of the attack
roll (one roll does both jobs).

For a caper, keep weapons coarse: unarmed, improvised, blade, firearm. A gun
should change the scene by being drawn, before any roll: surrender, flight or
a stand-off are all more interesting than a damage figure.

### 6.7 Status effects

| Family | Examples | Design note |
| --- | --- | --- |
| **Denial** | Stunned, pinned, disarmed | Strongest; keep short and resistible |
| **Hindrance** | Slowed, blinded, off balance | Gives the other side an opening |
| **Damage over time** | Bleeding, burning | A countdown that demands a response |
| **Control** | Frightened, taunted, charmed | Takes choices away; use sparingly on players |
| **Exposure** | Marked, flanked, shaken | Sets up teamwork |
| **Boosts** | Inspired, in cover, adrenaline | Reward for positioning and support |

State for each: how it is applied, how long it lasts, how it ends. A short
list of clear conditions beats a long one nobody remembers.

### 6.8 Enemy design

Build enemies from roles, not from scratch.

| Role | Profile | Job in the fight |
| --- | --- | --- |
| **Mook / minion** | Falls to one hit; low damage | Numbers; lets players feel capable |
| **Bruiser** | High health, high damage, slow | Demands attention |
| **Skirmisher** | Mobile, modest damage | Threatens the back line |
| **Shooter** | Ranged damage, fragile | Forces movement and cover |
| **Controller** | Imposes conditions, changes terrain | Disrupts plans |
| **Leader** | Improves others; gives orders | Priority target |
| **Boss** | Multiple actions, phases, a weak point | Climax |

Give each enemy a **want** (to get paid, to protect the boss, to save face)
and a **break point** at which they run, surrender or bargain. Fights to the
last man are rare in life and tedious in play.

### 6.9 Encounter budgeting

A budget is a rough promise about difficulty.

1. Give each enemy a cost reflecting its threat.
2. Set a budget per player character for easy, standard and hard encounters.
3. Adjust for numbers: outnumbering the party should cost more than the sum.
4. Adjust for terrain, surprise and objectives.
5. Decide how many encounters fit between recoveries.

Budgets are a starting point. Test, and prefer **objectives other than
elimination**: hold the door for three rounds, get the bag to the van, keep
the witness breathing, leave before the police arrive.

---

## 7. Non-combat systems

A game is about what it has rules for. If only fighting has depth, every
problem becomes a fight.

**On a computer.** Each non-combat system has to be built as its own small
game with an interface: a dialogue screen, a detection meter, a lock-picking
toy, a crafting bench. Budget decides how many a game can afford. Two cheaper
routes: **skill checks inside dialogue and the world** (a number on the sheet
unlocks an option, no minigame needed) and **systems that reuse the combat
engine** (stealth as positioning, persuasion as a card battle).

### 7.1 Social conflict

| Approach | How | Note |
| --- | --- | --- |
| **Single roll** | One check to persuade, lie or threaten | Fast; can feel like mind control |
| **Leverage first** | No roll unless the character has something the target wants or fears | Ties talk to the fiction |
| **Disposition track** | A target's attitude moves step by step | Good for video games |
| **Social hit points** | Arguments wear down resolve; loser concedes | Structured debates; can feel like combat reskinned |
| **Dialogue trees with checks** | Options unlocked by statistics | Standard in computer RPGs |

A useful rule: a successful social roll never dictates what a character
believes or feels. It says what they are *willing to do*, and what it will
cost.

A leverage list for a caper: money, fear, loyalty, shame, a favour owed, a
secret known, a shared enemy, family.

### 7.2 Stealth

| Design | How |
| --- | --- |
| **One roll for the approach** | A single check sets how far the crew gets before trouble |
| **Roll per obstacle** | Each guard or camera is a test; one failure ends it (too harsh without a buffer) |
| **Alert levels** | Failures raise a shared alarm track: unaware, suspicious, searching, alarm |
| **Group check** | Everyone rolls; half must succeed, or the best helps the worst |
| **Detection meters** | Video-game standard: line of sight, light, noise fill a gauge |

Avoid the "one failure ruins everything" trap. Use an alert track so the first
slip raises tension without ending the sneak.

### 7.3 Investigation

The cardinal rule: **never hide an essential clue behind a roll that can
fail.**

| Method | How |
| --- | --- |
| **Automatic core clues** | A character with the right skill in the right place simply gets the clue; points can be spent for more. *Gumshoe* |
| **Three-clue rule** | For every conclusion the players must reach, plant at least three clues in different places |
| **Roll for quality** | Success gives the clue cleanly; failure gives it at a cost (time, exposure, a false lead mixed in) |
| **Question lists** | A success lets the player ask from a fixed list: "What happened here?" "Who is really in charge?" |
| **Nodes** | Scenes linked by clues; any scene points to several others |

### 7.4 Chases

| Model | How |
| --- | --- |
| **Opposed rolls on a gap track** | Each round widens or closes a distance from "caught" to "lost them" |
| **Obstacle sequence** | Each round a hazard appears (market stall, level crossing); each side chooses how to tackle it |
| **Progress clocks** | "Escape" against "Cornered"; first to fill wins |

Give every participant a decision each round, or the chase belongs to the
driver alone.

### 7.5 Heists and planning

The problem: careful planning takes hours at the table and is then wrecked in
ten minutes. Solutions:

| Technique | How |
| --- | --- |
| **Skip the plan** | Choose a type of plan and one key detail, make one roll to see how the opening goes, and start in the middle of the action. *Blades in the Dark* |
| **Flashbacks** | When an obstacle appears, the player pays a cost (stress, a token) to narrate a preparation made earlier, then rolls for whether it worked. Cost rises with how unlikely the preparation was |
| **Preparation points** | The legwork phase earns a pool; spend points during the job to have the right tool, bribe or exit |
| **Roles and beats** | Fix the structure (the hook, the line, the twist, the getaway) and give each role a spotlight beat |

A caper game nearly always wants flashbacks or preparation points. They make
the characters look like professionals who thought of everything, without the
players having to.

### 7.6 Crafting, travel and downtime

**Crafting** earns its place only if made items do things bought ones cannot.
Models: fixed recipes; upgrade slots on base items; a project that fills over
time. **Travel** in a city game is less about distance than about whose patch
you are on; for wilderness, choose between a map of areas each with content, a
network of named places, or a montage with a cost.

What characters do between jobs is where long-term play lives.

| Activity | Effect |
| --- | --- |
| Recover | Heal harm, clear stress |
| Indulge a vice | Clear stress at a risk of overdoing it |
| Train | Progress toward an advance |
| Work a project | Fill a long-term clock |
| Acquire | Get an asset, temporarily or for good |
| Lie low | Reduce heat |
| Cultivate | Improve a relationship or faction standing |
| Gather information | Set up the next job |
| Earn | Legitimate or semi-legitimate income |

Limit the number of activities per downtime so they are choices.

---

## 8. Economy

### 8.1 Faucets and sinks

Money enters through **faucets** and leaves through **sinks**. If faucets
exceed sinks, wealth piles up and stops mattering.

| Faucets | Sinks |
| --- | --- |
| Job payouts | Upkeep and lifestyle |
| Loot and fencing | Bribes and legal fees |
| Wages, rackets, businesses | Gear, vehicles, ammunition |
| Gambling wins | Gambling losses |
| Loans | Interest and debts |
| Selling information | Medical care that asks no questions |
| | Paying the crew; paying up the chain |
| | Training and advancement |
| | Laundering losses |

Always-present sinks (upkeep, a cut to the boss, debt) keep characters hungry,
which is what drives a crime story.

### 8.2 Currency models

| Model | How | Suits |
| --- | --- | --- |
| **Exact money** | Count every pound | Games where budgeting is play |
| **Coarse units** | One "coin" is a meaningful sum | Faster; *Blades in the Dark* |
| **Wealth level** | A rating; anything below it is affordable, at it requires a roll, above it is out of reach | Abstract, low bookkeeping |
| **Favours and credit** | Purchases are debts to people | Social settings |
| **Several currencies** | Cash, reputation, favours, heat | Each buys different things; hard to convert |

### 8.3 Pricing

1. **Anchor to a wage.** Decide what a day's ordinary work earns and price
   everything in days of it.
2. **Price by power.** If a thing makes the character better at the core
   activity, its price is a balance number, not a realism number.
3. **Rising cost curves.** Each step up costs more than the last (often
   doubling) so upgrades stay a long-term goal.
4. **Availability as a second price.** Illegal or rare goods need a contact, a
   roll or a favour as well as cash.
5. **Stolen goods sell at a fraction.** A fence's cut (often a third or less
   of value) is a major sink and a reason to have a good fence.

### 8.4 Itemisation in computer RPGs

In many computer RPGs gear is the main progression, and the loot table is the
reward schedule.

| Element | What it does |
| --- | --- |
| **Base type** | Sets the role: a cosh is fast and weak, a sledgehammer slow and strong |
| **Item level** | Scales base numbers to where it dropped |
| **Rarity tier** | Common, uncommon, rare, epic, legendary; colour-coded. More or better properties per tier |
| **Affixes** | Random prefixes and suffixes drawn from pools ("Weighted", "of the Docker"); the engine of variety in *Diablo*-style games |
| **Unique / named items** | Fixed, hand-made, often rule-changing; give a build its centre |
| **Sets** | Bonuses for wearing several matching pieces |
| **Sockets / mods** | Player-chosen upgrades |
| **Requirements** | Level or statistic needed to equip |
| **Bind rules** | Whether it can be traded or sold |

**Drop tables.** Each source rolls on a weighted list. Controls: weights per
rarity; a level band; guaranteed drops from bosses; "smart loot" biased toward
the player's class; and bad-luck protection so a long dry streak is impossible.

**Hand-placed or random.** Hand-placed loot makes exploration and memory
matter (the pistol is behind the bar, always). Random loot makes repetition
rewarding. Most games place the important items and randomise the rest.

**Known problems.**

| Problem | Fix |
| --- | --- |
| Constant tiny upgrades (+1% over what you have) | Fewer drops, bigger differences, properties that change play |
| Inventory full of junk | Auto-sell, loot filters, a "junk" tag, materials that do not take space |
| Comparing items is homework | Clear comparison tooltips; one summary figure, with the detail a click away |
| Crafted or bought gear always worse than drops | Give each source something the others cannot provide |
| Best gear makes skills irrelevant | Cap how much of total power comes from gear |
| Paid randomised rewards | A regulatory and ethical question, outside this file; decide deliberately |

### 8.5 Loot as story

| Decision | Options |
| --- | --- |
| Form | Cash, goods needing a fence, information, favours, unique items |
| Trouble | Loot with strings: marked notes, recognisable jewellery, an owner who wants it back |

Loot that causes the next problem is worth more to the game than loot that is
only a number.

### 8.6 Inventory and encumbrance

| Model | How |
| --- | --- |
| **Weight** | Sum of weights against a limit; realistic, tedious |
| **Slots** | A fixed number of slots; bulky items take more |
| **Load level** | Light, normal, heavy, each with a speed and stealth effect |
| **Quantum inventory** | Unspecified items declared when needed, up to the load limit |

Restrict inventory only if choosing what to carry is an interesting decision.
In a caper it is: what fits in the bag decides what the job is worth.

---

## 9. World-facing systems

These make the world react, and give the campaign loop its content.

**On a computer.** Reactivity is stored as flags and counters: this person is
dead, that faction is at −20, the player was seen. The machine never forgets,
which is its advantage over a referee, but it can only react in ways someone
wrote. Cheap, high-value reactions: passers-by comment on recent events;
prices and access change with standing; a named pursuer appears at a heat
threshold; the ending tallies what was done. Tell the player when the world
has noticed ("The Greek will remember that"), or the system might as well not
exist.

### 9.1 Factions

Give each faction a small sheet.

| Field | Example |
| --- | --- |
| Name and kind | The Greek's firm (protection, gambling) |
| Tier / strength | 3 of 5 |
| Wants | The dog-track concession |
| Assets | Two pubs, a bent sergeant, a dozen heavies |
| Weakness | The Greek's nephew gambles |
| Attitude to the crew | −1 (wary) |
| Current project | A clock: "Take over the Walthamstow track", 2 of 6 |

Between sessions, advance each faction's project by rolling or by judgement.
The world then moves whether or not the players act.

### 9.2 Reputation and standing

| Model | How |
| --- | --- |
| **Per-faction track** | For example −3 (at war) to +3 (allied); thresholds unlock help or hostility |
| **Reputation as tags** | "Reliable", "Violent", "A grass": words that people react to |
| **Tier** | The crew's overall weight, set against other factions' |

Reputation should cut both ways: being feared stops small trouble and attracts
large trouble.

### 9.3 Heat and wanted levels

A track of official attention.

| Element | Design |
| --- | --- |
| What raises it | Noise, violence, witnesses, bodies, high-profile targets, leaving evidence |
| What lowers it | Time, lying low, bribes, a fall guy, moving patch |
| Thresholds | Extra patrols; a named detective; raids; a task force |
| Overflow | A permanent consequence: a warrant, a grass in the crew, prison |

Heat turns "how" into a question as important as "whether": a quiet job and a
loud one pay the same but cost differently.

### 9.4 Relationships and loyalty

| Model | How |
| --- | --- |
| **Bond ratings** | A number per relationship, spent or rolled for help |
| **Loyalty track** | Non-player characters shift by how they are treated; low loyalty risks betrayal at a stress point |
| **Debts** | Explicit favours owed and owing; can be called in |
| **Approval** | Companions react to choices. Common in computer RPGs |

For a caper, loyalty and debt are the central relationships. Track who owes
whom, and what each crew member would do if lifted by the police.

### 9.5 Clocks and countdowns

A clock is a circle divided into segments (four, six or eight), filled as
events occur. When full, the thing happens. Popularised by *Apocalypse World*
and *Blades in the Dark*.

| Use | Example |
| --- | --- |
| **Danger** | "The police arrive" (4) |
| **Progress on a hard task** | "Crack the safe" (8) |
| **Racing clocks** | "Get the van loaded" against "Owner comes home" |
| **Faction project** | "The rival firm buys the judge" (6) |
| **Countdown to catastrophe** | "Gang war" (6), ticked by each provocation |

Clocks make abstract pressure visible. Show them to players unless secrecy is
the point.

### 9.6 Morality

A single good-and-evil meter becomes a score to maximise and drains choices of
meaning. Alternatives: several separate tracks (honour, compassion, loyalty);
a corruption track that only slides one way; or no track at all, only
consequences remembered by factions and people. For crime stories, a personal
**code** ("no kids, no drugs, never grass") works best: reward the player when
keeping it costs something, and mark the moment it breaks.

---

## 10. Balance

### 10.1 What balance means

Not that everything is equal. It means:

- every option a player can choose is worth choosing for someone;
- every character gets comparable time in the spotlight;
- difficulty lands where intended;
- no single strategy is always best.

### 10.2 Expected value

The workhorse calculation: **probability × outcome**, summed over the possible
results.

- Attack: 65% to hit for an average of 9 damage, plus a 5% critical adding 7
  more. Expected damage = 0.65 × 9 + 0.05 × 7 = **6.2 per attack**.
- Compare options by expected value, then look at **variance**: a reliable 6
  and a one-in-six chance of 36 have the same average and play very
  differently.

### 10.3 Time to kill

Rounds to defeat a target = target's health ÷ expected damage per round from
everyone attacking it.

| Target length | Feels |
| --- | --- |
| Under 1 round | Trivial; fine for mooks |
| 2 to 4 rounds | A standard fight |
| 5 to 7 rounds | A boss, if things change during it |
| 8 or more | A slog, unless phases or objectives break it up |

Calculate it in both directions: how long enemies last and how long the
characters last. The gap between them is the difficulty.

### 10.4 A short worked example

A crew of four against a nightclub doorman who will not move.

**Crew member:** hits 65% of the time; a cosh does 2 to 7 (average 4.5); a
critical on 5% adds 4.5. Expected damage = 0.65 × 4.5 + 0.05 × 4.5 = **3.15**.

**Doorman, first draft:** 40 health; hits 60% for an average of 8; each crew
member has 14 health.

| Question | Calculation | Result |
| --- | --- | --- |
| Crew damage per round | 4 × 3.15 | 12.6 |
| Rounds to drop the doorman | 40 ÷ 12.6 | 3.2 |
| Doorman's damage per round | 0.60 × 8 | 4.8 |
| Damage dealt before he falls | 4.8 × 3.2 | about 15 |
| Crew members floored | 15 ÷ 14 | about one |

**Reading it.** One of four goes down in a three-round fight. For a game where
violence should be costly, that is close. But the doorman is a single target
who acts once: if the crew wins the first move and rolls well he may fall
before acting, and if he focuses one person the outcome is the same every time.

**Second draft.** Give him two actions (a shove that knocks someone down, then
a punch), lower his health to 30 so the fight lasts about two and a half
rounds, and give him a break point: at 10 health he backs off and calls for
help, starting a four-segment clock, "More doormen". The numbers are similar;
the fight now has a turning point and an exit.

### 10.5 Difficulty curves

| Shape | Use |
| --- | --- |
| **Rising steadily** | Simple; risks monotony |
| **Sawtooth** | Rise to a peak, drop when a new tool arrives, rise again. The usual pattern |
| **Flat with spikes** | Routine play with occasional set pieces |
| **Player-set** | The player chooses risk for reward (harder jobs pay more) |

Introduce one new thing at a time, test it in isolation, then combine it with
what the player already knows.

### 10.6 Difficulty settings and scaling

**What a difficulty setting can change.**

| Lever | Effect | Note |
| --- | --- | --- |
| Enemy health and damage | Longer, deadlier fights | Cheapest; makes sponges if overused |
| Player damage taken | Smaller margin for error | Cleaner than raising enemy health |
| Enemy numbers and mix | Different fights | More work; much better |
| Enemy behaviour | Smarter targeting, new moves | Best and most expensive |
| Resources | Fewer heals, dearer shops, limited saves | Changes the pacing |
| Information | Hide enemy health, odds, map markers | Changes the feel, not the numbers |
| Hidden help | Streak protection, aim assistance | Usually only on lower settings |
| Rules | Permanent death, single save, injuries | Opt-in modes |

Offer separate sliders where possible (combat, puzzles, survival) and treat
assistance options (slower timing, skip a minigame, readable text) as
accessibility, apart from difficulty.

**Level scaling.**

| Scheme | How | Result |
| --- | --- | --- |
| **None** | Areas have fixed levels | The world has shape; players can wander into death or outgrow content |
| **Full** | Everything matches the player | Go anywhere; growth feels pointless |
| **Banded** | Each area scales within a range | The usual compromise |
| **Scale up only** | Enemies never drop below a floor | Early areas stay relevant |
| **Scale rewards, not enemies** | Loot matches the player | Keeps old content worth doing |

**Dynamic difficulty.** The game watches deaths, health and time taken and
quietly adjusts. It smooths frustration but can be noticed, and players who
notice feel cheated. If used, keep it gentle and never reward failure.

### 10.7 Dominant strategies

A dominant strategy is an option that is best in every situation. Players find
it and stop choosing. Hunt for:

- one attribute or skill that covers too much;
- an ability with no cost or limit;
- stacking bonuses that multiply;
- a resource that refills too easily;
- a safe, slow method that always works (resting after every fight, retrying
  until success).

Fixes: add a cost, a limit, a counter, or a situation where it fails; or raise
the alternatives. Prefer raising weak options over cutting strong ones, since
players dislike losing things.

### 10.8 Tools

| Tool | Use |
| --- | --- |
| **Spreadsheet** | Tables of chance to hit, expected damage and time to kill across levels; cost curves; experience pacing |
| **Dice calculators** | Exact distributions for odd mechanics |
| **Simulation** | A short script that plays a fight ten thousand times and reports win rate and length; catches what averages miss |
| **Reference characters** | Three or four "typical" builds at each tier to test content against |
| **Play-testing** | The only way to find what feels wrong; watch where people hesitate, argue or go quiet |
| **Telemetry** | In video games, record where players die, quit and what they never use |

Maths finds the errors that are too large to miss. People find the rest.

---

## 11. Checklists

### 11.1 Design checklist

**Resolution**
- [ ] One main mechanic, used the same way everywhere.
- [ ] A player can estimate their odds in seconds.
- [ ] A specialist succeeds at their speciality about two times in three.
- [ ] Failure changes the situation.

**Characters**
- [ ] Every attribute and skill is the best choice for some character.
- [ ] Every role has something only it can do.
- [ ] Characters have a drive and a flaw with a mechanical reward.
- [ ] Characters are tied to each other at the start.

**Progression**
- [ ] Experience rewards the behaviour the pillars call for.
- [ ] The rate of advancement is set in sessions or hours.
- [ ] The end state is known.

**Resources**
- [ ] Each tracked resource creates a decision.
- [ ] Recovery timing matches the intended pacing.
- [ ] There are failure states other than death.

**Conflict**
- [ ] Hit rates, damage and health give fights of the intended length.
- [ ] Lone enemies have a way to cope with being outnumbered.
- [ ] Encounters have objectives other than elimination.

**Beyond combat**
- [ ] The activities the game is about have at least as much mechanical depth as fighting.
- [ ] No essential information sits behind a roll that can fail.
- [ ] Planning does not eat the session.

**Economy and world**
- [ ] Sinks roughly match faucets.
- [ ] Factions act when the players do not.

**Computer RPGs**
- [ ] It is decided whether player skill or character statistics determine a hit.
- [ ] Odds are shown wherever the player chooses between risks.
- [ ] Failure is interesting enough that reloading is not the obvious answer.
- [ ] Every statistic has a visible effect and a tooltip.
- [ ] Each level-up offers a real decision; builds can be changed.
- [ ] Loot differences change how the game is played.
- [ ] Difficulty settings change more than health and damage.

**Balance**
- [ ] Expected values and time to kill are calculated for reference characters.
- [ ] No option is always best.
- [ ] The game has been played by people who did not write it.

### 11.2 Common mechanical failures and fixes

| Failure | Symptom | Fix |
| --- | --- | --- |
| **Whiff factor** | Turn after turn of misses | Raise hit rates; let misses do something; give a partial-success band |
| **Pass or fail dead end** | A failed roll stops the game | Fail forward; success at a cost; let the fiction supply another route |
| **Rolling for everything** | Constant trivial checks | Roll only when both outcomes are interesting |
| **Retry until success** | Failure has no price | Each attempt costs time, noise or a resource; or one roll stands |
| **Dump stat** | An attribute nobody takes | Merge it, or give it a defensive or economic use |
| **Trap options** | Choices that look good and are not | Cut or improve; be honest in the text |
| **One true build** | Every character converges | Add costs and counters; raise alternatives |
| **Death spiral** | First hit decides the fight | Soften penalties; add a comeback resource; or keep it and make withdrawal easy |
| **Hit-point sponge** | Long fights with no decisions | Lower health, raise damage; add phases and objectives |
| **Action starvation** | A boss overwhelmed by numbers | Extra actions, reactions, minions |
| **Five-minute working day** | Players rest after each encounter | Time pressure; recovery that costs; rewards for pressing on |
| **Analysis paralysis** | Slow turns | Fewer options per turn; a default action; a timer |
| **Bookkeeping drag** | Play stops for arithmetic | Coarser units; usage dice; abstraction |
| **Money glut** | Characters rich with nothing to buy | Add sinks; meaningful purchases; upkeep |
| **Spotlight hog** | One player does everything | Niche protection; scenes that need several roles; initiative that passes the turn |
| **Social skill as mind control** | One roll rewrites a character | Require leverage; outcomes are actions, not beliefs |
| **Stealth as coin toss** | One failed roll ends the sneak | Alert tracks; group checks |
| **Clue bottleneck** | Story stalls on a missed roll | Automatic core clues; three clues per conclusion |
| **Planning swamp** | An hour spent arguing over a plan | Flashbacks or preparation points; start in the middle |
| **Mechanics fight theme** | Rules reward the opposite of the pitch | Rewrite the experience triggers and costs to match the pillars |
| **Unused subsystem** | A chapter nobody opens | Cut it, or tie it to the core loop |
| **Save-scumming** | Players reload every failed check | Make failure interesting; fix the seed; thresholds instead of rolls |
| **Visible hit, rolled miss** | Shots that connect on screen do nothing | Let aim decide hits; statistics decide effect |
| **Loot treadmill** | Endless marginal upgrades | Fewer, more distinct items |
| **Consumable hoarding** | Potions never used | Cap stacks; refill at checkpoints; make them strong and plentiful |
| **Opaque numbers** | Players cannot tell why something happened | Combat log, tooltips, shown odds |
| **Hard mode is only bigger numbers** | Fights get longer, not harder | Change enemy mix, behaviour and resources |

### 11.3 The order to build in

1. Pillars and core loop.
2. For a computer game, the combat mode and who decides a hit; then the
   resolution mechanic, tested with a single scene.
3. A minimal character: three or four attributes, a handful of skills, one
   track for harm.
4. One complete mission using those rules.
5. The system for the game's main activity besides fighting (for a caper: the
   job, with flashbacks and heat).
6. Conflict, at the level of detail the pillars justify.
7. Progression, once the base numbers are stable.
8. Economy and downtime.
9. Factions, reputation and clocks.
10. Balance passes with reference characters, then play-testing with
    strangers.

Each step should be playable before the next is added. A small complete game
teaches more than a large unfinished one.
