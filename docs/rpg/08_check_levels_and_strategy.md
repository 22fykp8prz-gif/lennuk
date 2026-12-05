# Check levels and strategy

How to set the difficulty levels of checks in an RPG, with the odds for each
level in the common dice systems, and how to design the strategy layer: the
decisions players make about builds, resources, approach and risk.

Video-game RPGs are the main case. The odds tables were calculated by script;
the tier names and target numbers attributed to particular games are from
memory and should be verified. Examples are invented and use the London
crime-caper design from file 05.

---

## Part 1. Check levels

### 1.1 What a check level is

A **check** is the game asking: does this character manage this? A **check
level** (difficulty class, target number, threshold) is how hard the game says
the task is. Setting levels is where the designer decides three things at once:

| Decision | What it controls |
| --- | --- |
| **How often players succeed** | The feel of competence. Too low and characters seem like fools; too high and choices stop mattering |
| **How much a build matters** | The gap in odds between a specialist and a non-specialist at the same level |
| **Where content is gated** | Which options, areas and outcomes need which investment |

A check has five parts. Decide each one deliberately.

| Part | Options |
| --- | --- |
| **Who is tested** | The character's numbers, the player's execution, or both |
| **What is rolled** | Nothing (threshold), a die or dice, a timing or aim input |
| **Against what** | A fixed level, an opponent's number, a level that scales |
| **What modifies it** | Skill, gear, circumstances, help, earlier choices, spent resources |
| **What comes out** | Pass or fail; graded results; success at a cost; a new situation either way |

### 1.2 The three families

| Family | How it works | Feels like | Typical home |
| --- | --- | --- | --- |
| **Threshold** (no roll) | Skill at or above the level passes, below fails. The option is shown, greyed or hidden | Planning and certainty. Builds are keys to doors | Dialogue and lockpick gates in many first-person and isometric RPGs |
| **Rolled** | Dice plus skill against the level. Odds usually shown | Gambling and drama. Failure is content | Dialogue-first and tabletop-derived RPGs |
| **Hybrid** | Threshold decides whether you may try; a roll or minigame decides the result. Or a roll with a floor ("skill 6 always passes level 8") | Investment guarantees a chance, not an outcome | Lockpicking and hacking minigames gated by skill |

**Choosing.** Use thresholds when the fun is in planning a build and you have
little budget for failure branches. Use rolls when you can afford to write
interesting failures and want tension in conversation. Do not mix them without
telling the player which kind each check is.

### 1.3 A standard ladder

Most games settle on five to eight named levels. Names matter: players learn
them faster than numbers. A workable ladder, with what each level should mean
in play:

| Level | Meaning | A novice | A competent character | A specialist |
| --- | --- | --- | --- | --- |
| **Trivial** | Only failure under pressure is plausible | Usually passes | Passes | Never rolls |
| **Easy** | Routine for anyone trained | Coin flip | Usually passes | Passes |
| **Medium** | Needs skill or luck | Unlikely | Coin flip to likely | Usually passes |
| **Hard** | Needs real investment | Very unlikely | Unlikely | Coin flip to likely |
| **Very hard** | Specialists only | Not offered or near zero | Very unlikely | Unlikely to coin flip |
| **Heroic** | Specialist plus preparation, help or spent resources | No | Near zero | Possible with everything stacked |
| **Impossible** | Shown to mark a boundary, or unlocked later | No | No | No, until the story changes it |

Rule of thumb for the gaps: each step up should cost a competent character
roughly 15 to 25 percentage points. Smaller steps and the names blur; larger
steps and the ladder has only two real levels.

### 1.4 The odds, system by system

In every table, rows are the character's bonus or skill and columns are the
check level. Read across to see how a build fares against the ladder.

**d20 plus bonus, meet or beat the level.** Flat odds: every +1 is five
points. Bonus ranges from memory of the fifth-edition d20 family: about +0
untrained, +5 a trained starting character, +11 or more a high-level
specialist.

| Bonus | Trivial (5) | Easy (10) | Medium (15) | Hard (20) | Very hard (25) | Heroic (30) |
| --- | --- | --- | --- | --- | --- | --- |
| +0 | 80% | 55% | 30% | 5% | 0% | 0% |
| +3 | 95% | 70% | 45% | 20% | 0% | 0% |
| +5 | 100% | 80% | 55% | 30% | 5% | 0% |
| +8 | 100% | 95% | 70% | 45% | 20% | 0% |
| +11 | 100% | 100% | 85% | 60% | 35% | 10% |
| +14 | 100% | 100% | 100% | 75% | 50% | 25% |

**2d6 plus skill, meet or beat the level.** A bell curve: a +1 near the
middle is worth far more than at the edges, so specialists become reliable
quickly and long shots stay long. The level names here follow the kind of
ladder used by dialogue-first RPGs built on 2d6; the exact numbers are an
illustration, not any one game's table.

| Skill | Trivial (6) | Easy (8) | Medium (10) | Hard (12) | Very hard (14) | Heroic (16) | Impossible (18) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 72% | 42% | 17% | 3% | 0% | 0% | 0% |
| 1 | 83% | 58% | 28% | 8% | 0% | 0% | 0% |
| 2 | 92% | 72% | 42% | 17% | 3% | 0% | 0% |
| 3 | 97% | 83% | 58% | 28% | 8% | 0% | 0% |
| 4 | 100% | 92% | 72% | 42% | 17% | 3% | 0% |
| 5 | 100% | 97% | 83% | 58% | 28% | 8% | 0% |
| 6 | 100% | 100% | 92% | 72% | 42% | 17% | 3% |
| 8 | 100% | 100% | 100% | 92% | 72% | 42% | 17% |

**Percentile roll-under.** Roll d100 at or under skill, with the level applied
as a modifier to the skill. The clearest odds of any system: the number on
the sheet is the chance.

| Skill | Trivial (+40) | Easy (+20) | Medium (+0) | Hard (-20) | Very hard (-40) | Heroic (-60) |
| --- | --- | --- | --- | --- | --- | --- |
| 20% | 60% | 40% | 20% | 1% | 1% | 1% |
| 35% | 75% | 55% | 35% | 15% | 1% | 1% |
| 50% | 90% | 70% | 50% | 30% | 10% | 1% |
| 65% | 99% | 85% | 65% | 45% | 25% | 5% |
| 80% | 99% | 99% | 80% | 60% | 40% | 20% |
| 95% | 99% | 99% | 95% | 75% | 55% | 35% |

Values are capped at 1% and 99%, a common convention so that nothing is certain.

**Dice pool, count successes.** Roll a number of six-sided dice equal to the
skill; each 4, 5 or 6 is a success; the level is how many successes are
needed. Extra dice give diminishing returns, and high levels are simply out
of reach for small pools.

| Dice | Easy (1) | Medium (2) | Hard (3) | Very hard (4) | Heroic (5) |
| --- | --- | --- | --- | --- | --- |
| 1 | 50% | 0% | 0% | 0% | 0% |
| 2 | 75% | 25% | 0% | 0% | 0% |
| 3 | 88% | 50% | 12% | 0% | 0% |
| 4 | 94% | 69% | 31% | 6% | 0% |
| 5 | 97% | 81% | 50% | 19% | 3% |
| 6 | 98% | 89% | 66% | 34% | 11% |
| 8 | 100% | 96% | 86% | 64% | 36% |

**Dice pool, read the highest** (the roll used in file 05). There is no
level number. Difficulty is carried by *position* (how bad failure is) and
*effect* (how much success achieves), and by taking dice away.

| Dice | Goes wrong | At a cost | Clean |
| --- | --- | --- | --- |
| 0 (two, take lower) | 75% | 22% | 3% |
| 1 | 50% | 33% | 17% |
| 2 | 25% | 44% | 31% |
| 3 | 12% | 45% | 42% |
| 4 | 6% | 42% | 52% |
| 5 | 3% | 37% | 60% |

**Threshold, no roll.** The table is the design: decide what skill a
character is expected to have at each stage of the game, then set levels
relative to it.

| Stage of game | Expected skill of a specialist | Expected skill of a dabbler | Easy gate | Medium gate | Hard gate |
| --- | --- | --- | --- | --- | --- |
| Opening | 3 | 1 | 1 | 2 | 3 |
| Early | 5 | 2 | 2 | 4 | 5 |
| Middle | 7 | 3 | 3 | 5 | 7 |
| Late | 9 | 4 | 4 | 7 | 9 |
| End | 10 | 5 | 5 | 8 | 10 |

A dabbler should clear easy gates at every stage. A specialist should clear
hard gates only if they have kept investing. Nobody clears everything.

### 1.5 Setting levels: a procedure

1. **Fix the target success rates first**, as a table like the one in 1.3.
   For example: a competent character passes Medium about 60% of the time.
2. **Fix the expected skill at each stage of the game** (as in the threshold
   table above). This is the progression curve seen from the check's side.
3. **Derive the numbers.** For each level, find the target number that gives
   the chosen success rate at the expected skill. Use the tables in 1.4.
4. **Decide what scales.** Either levels are fixed for the world (a good lock
   is always Hard) and the character grows into them, or levels rise with the
   stage of the game so the ladder keeps its meaning. Fixed is more honest;
   scaled is easier to pace. Many games fix the names and scale the numbers
   by region.
5. **Assign a level to every check by fiction, not by convenience.** Ask how
   hard the thing would be for a competent person, then use the ladder.
6. **Audit the distribution.** Count checks per level per skill per chapter.
   A healthy spread for optional checks is roughly: 15% trivial or easy, 35%
   medium, 30% hard, 15% very hard, 5% heroic. Critical-path checks should
   sit at easy to medium or have a no-check alternative.
7. **Simulate three builds** (specialist, generalist, the wrong build) through
   the whole check list and read off how much content each sees.

### 1.6 Modifiers

Keep the list short and visible. Every modifier the player can see is a
decision they can make.

| Source | Typical size | Notes |
| --- | --- | --- |
| Skill or attribute | The main term | Should account for most of the total |
| Gear | One step of the ladder at most | A crowbar turns Hard into Medium; it should not turn it into Trivial |
| Circumstance set by earlier choices | One step either way | "You saw the ledger earlier": the most satisfying modifier, because the player earned it |
| Help from a companion | A small flat bonus or an extra die | Tie to the companion's skill and attitude |
| Preparation or consumable | One step, spent | A drink for nerve, a forged letter |
| Spent meta-currency | One step, limited supply | Bottle in file 05 |
| Condition (hurt, drunk, rattled) | One step down | Show it before the player commits |
| Register or disguise | One step either way | The Room and Tongue rule in file 05 |
| Reputation with the listener | One step either way | Applies to social checks only |

**Stacking rule.** Cap the total swing from modifiers at about two steps of
the ladder. Otherwise players stack everything and the ladder collapses.

### 1.7 Kinds of check

| Kind | What it is | Use for | Watch for |
| --- | --- | --- | --- |
| **Active** | The player chooses to attempt | Persuasion, locks, anything with a visible cost | Players reloading until they pass |
| **Passive** | The game tests silently and reveals something on a pass | Noticing, insight, knowledge, inner voices | Players never knowing what they missed; consider a faint cue |
| **Opposed** | Your total against an NPC's | Lying, haggling, hiding, arm-wrestling | Double variance; consider rolling only one side against a fixed number |
| **Group** | Everyone rolls; pass by majority, or the worst counts | Stealth as a crew, a shared lie | "Worst counts" punishes bringing friends |
| **Assisted** | One rolls, others add | Lifting, research, a two-person con | Automatic help on everything |
| **Extended** | Several successes needed before several failures | Chases, long cons, cracking a safe | Becomes dice-rolling without decisions unless each step offers a choice |
| **Gated attempt** | A threshold to try, then a roll or minigame | Lockpicking, hacking | The minigame ignoring the skill |
| **Retryable** | Can be tried again when something changes | Locks, research | Free retries make the level meaningless |
| **One-shot** | A single attempt, ever | Persuading someone, a leap | Needs a worthwhile failure branch |
| **Saving check** | A reaction to avoid harm | Resisting a threat, keeping nerve | Being called for too often |

**Two retry models worth copying in outline.** Some dialogue-first RPGs mark
checks as either retryable when the character improves or the situation
changes, or one-shot with permanent results. The marking is shown before the
attempt, so the player knows what is at stake. (This is the "white check /
red check" idea associated with *Disco Elysium*; described from memory.)

### 1.8 Outcomes

A check level is only as good as what happens on each side of it.

| Outcome scheme | Results | Cost to write |
| --- | --- | --- |
| Pass or fail | Two | Low |
| Pass, fail, critical each way | Four, two rare | Medium |
| Margin bands | Fail badly, fail, pass at a cost, pass, pass with style | High, but the middle bands can share text |
| Success always, cost varies | The check sets the price, not the result | Low to medium; no content locked |

**Failure must do something.** On a failed check the story should move:
another route opens, a price is paid, someone's attitude changes, time runs
out, or the player learns something. "Nothing happens, try again" is the
failure to avoid.

| Failed check | Dead end | Better |
| --- | --- | --- |
| Pick the gun-room lock | "The lock holds." | The lock holds, and the pick snaps off in it. Someone will notice by morning |
| Bluff the caterer | "He doesn't believe you." | He doesn't believe you, and now wants to know who you really work for |
| Notice the tail | Nothing shown | You notice it two streets later, when losing it costs more |

### 1.9 Showing checks to the player

| Element | Recommendation |
| --- | --- |
| Level name | Always show it once the option is visible |
| Odds | Show a percentage for rolled checks; players misjudge dice |
| What contributes | List the modifiers, with the ones the player earned highlighted |
| What is at stake | Mark retryable versus one-shot, and any cost of trying |
| Locked options | Show greyed with the requirement if you want players to plan builds; hide if you want the world to feel seamless. Pick one policy |
| The roll | A brief animation makes results feel fair; let it be skipped |
| The result | Say why: "Front 3 + Tie 1 + Knows your face −2" |

### 1.10 Save-scumming

Players will reload to retry rolled checks unless the design answers it.

| Approach | Effect | Cost |
| --- | --- | --- |
| Make failure worth seeing | Removes the motive | Writing |
| Fix the result per check when the scene loads | Reloading gives the same roll | Feels rigged if noticed |
| Autosave after the roll, single save slot | Prevents it | Punishing; bugs become fatal |
| Thresholds instead of rolls | Nothing to reroll | Loses tension |
| Accept it | Players set their own difficulty | None |

### 1.11 Check levels for the crime caper

Applied to the design in file 05, which has no target numbers:

| Ladder level | How it is expressed |
| --- | --- |
| Trivial | No roll |
| Easy | Sweet position, standard effect |
| Medium | Dicey position, standard effect |
| Hard | Dicey position, limited effect; or Desperate, standard |
| Very hard | Desperate position, limited effect |
| Heroic | Desperate, limited, and −1 die (wrong Room, hurt, or outnumbered) |
| Impossible | No roll until a flashback, a debt or a change of Room makes it possible |

For a video-game version, show the level name and the three-way odds (goes
wrong, at a cost, clean) on the choice before the player commits.

### 1.12 Common mistakes with check levels

| Mistake | Symptom | Fix |
| --- | --- | --- |
| Levels set by feel, one at a time | The ladder means different things in different chapters | Derive from the target table; audit the spread |
| Everything Medium | Builds do not matter | Force a spread; add Hard optional content |
| Critical path behind a hard check | Players get stuck | Lower it, or add a costlier route with no check |
| One skill has all the checks | That skill is mandatory | Count checks per skill; redistribute |
| A skill has almost none | A trap choice at character creation | Add checks or cut the skill |
| Bonuses stack without limit | Late-game characters pass everything | Cap the swing; scale by region |
| Odds hidden | Players feel cheated | Show them |
| Failure is a dead end | Reloading | Write the failure |
| Too many checks | Rolling becomes noise | Roll only when both outcomes are interesting |
| Level scaling tracks the player exactly | Investment feels pointless | Fix levels by fiction; scale the mix, not each check |

---

## Part 2. Strategy

### 2.1 What strategy means in an RPG

Strategy is the layer of decisions made **before and between** the moments of
action: what to become, what to bring, which way to go in, what to spend and
what to save. Tactics are the decisions made **inside** an encounter. An RPG
with strong strategy lets a player win or lose a situation by how they
prepared for it.

| Layer | Timescale | Player decisions |
| --- | --- | --- |
| **Build** | The whole game | Stats, skills, perks, playbook, what to specialise in |
| **Party** | Chapters | Who to recruit and bring; covering weaknesses |
| **Loadout** | Per mission | Gear, consumables, disguises, vehicle |
| **Approach** | Per mission | Talk, sneak, force, trick; which entrance; when |
| **Resources** | Across missions | Money, health, nerve, favours, heat: spend now or keep |
| **Relationships** | Across the game | Whom to help, owe, betray; which faction to stand with |
| **Tactics** | Inside an encounter | Positioning, target choice, timing, ability use |
| **Information** | Throughout | What to scout, whom to ask, what to believe |

### 2.2 What makes a decision strategic

A choice has strategic weight when all of these hold:

1. **Options differ in kind, not just size.** Faster or stronger is a number;
   quiet or loud is a strategy.
2. **Each option has a cost.** Something else is given up.
3. **The best option depends on the situation.** No option wins everywhere.
4. **The player has some information, but not all.** Enough to reason, not
   enough to be certain.
5. **The result is felt later.** Consequences arrive after the choice, so it
   had to be planned.
6. **It can be read afterwards.** The player can see why it went as it did,
   and do better next time.

### 2.3 Build strategy

| Design element | What it gives the player | Notes |
| --- | --- | --- |
| **Specialist versus generalist** | The first real choice | Specialists should pass hard checks in one field; generalists should always have some option |
| **Opportunity cost** | Points in one thing are not in another | Without scarcity there is no build |
| **Synergies** | Combinations worth more than their parts | Reward discovery; cap the best ones |
| **Break points** | Thresholds where a skill starts unlocking things | Publish them (see 1.4, threshold table) |
| **Archetypes that work** | Several clearly viable builds | Test each through the whole game |
| **No trap options** | Every skill is used | Count checks and uses per skill |
| **Respec** | Recovery from a bad build | Free early, costly late, or none in short games |
| **Build identity** | The build changes what the game is about | A talker plays a different game from a burglar |

**Viable build test.** For each intended build, list how it gets past every
required obstacle. If any build has no route past one, fix the obstacle, not
the build.

### 2.4 Party and crew strategy

| Element | Options |
| --- | --- |
| Role coverage | Talker, sneak, muscle, fixer, driver. Missions should ask for more roles than the party has |
| Party size limit | A limit forces a choice of who to bring; that choice is the strategy |
| Companion opinions | Bringing someone can open or close options; some refuse certain jobs |
| Split-party play | Two teams in two places at once; pick who goes where |
| Shared resources | One purse, one reputation, one heat level; individual nerve and health |
| Substitution | A missing role can be covered by money, a favour or a risk |

### 2.5 Approach strategy

The centre of a caper. Every mission should support at least three approaches
that differ in what they need and what they cost.

| Approach | Needs | Risks | Leaves behind |
| --- | --- | --- | --- |
| **Talk** | Social skills, the right register, a cover | Being recognised; a slip | People who remember your face |
| **Sneak** | Stealth, timing, knowledge of the place | Discovery mid-way with no cover story | Nothing, if it works |
| **Force** | Muscle, numbers, nerve | Harm, heat | Witnesses and grudges |
| **Trick** | Preparation, props, an inside contact | Complexity; one failure unravels it | Confusion, and someone blamed |
| **Buy** | Money or favours | Debt; the seller talks | A paper trail |
| **Wait** | Time, information | The situation changes; a rival moves first | Nothing |

**Design rules.** Give each mission one obstacle that each approach handles
badly, so no approach is free. Let approaches be combined and switched
mid-mission at a cost. Record which approach was used: later content should
react to it.

### 2.6 Resource strategy

Strategy needs resources that carry over. Decide for each one whether it
resets per encounter, per mission, or never.

| Resource | Recovers | Strategic question it poses |
| --- | --- | --- |
| Health or harm | Slowly, between missions | Take the risky job hurt, or lose time? |
| Nerve or stress | With downtime and comforts | Spend it now for a sure thing, or hold it for the finish? |
| Money | By jobs | Better gear now, or pay the debt? |
| Consumables | By buying or finding | Use it, or hoard it for an emergency that never comes? |
| Favours and debts | By doing favours | Who do you want to owe? |
| Heat | By lying low, slowly | Strike while it is hot, or wait and let a rival move? |
| Reputation | By conduct over time | Whose good opinion is worth another's bad one? |
| Time | Never | What do you not do? |

**The hoarding problem.** Players save consumables and never use them. Counter
it with small carry limits, items that expire, clear signals that "this is the
moment", or abilities that recharge instead of running out.

**Push-your-luck.** The strongest simple strategic loop: after a success,
offer more for more risk. "The safe is open. There is a second safe."

### 2.7 Information strategy

| Tool | What the player learns | Cost |
| --- | --- | --- |
| Scouting | Layout, guards, routes | Time; a chance of being noticed |
| Asking around | Who is involved, what they want | Favours; word gets back |
| Reading people | An NPC's weakness or lie | A check; a wrong read misleads |
| Documents and records | Hard facts | Access |
| An inside contact | What is planned | Loyalty; they can be turned |
| Trial and error | Everything, eventually | Consequences |

Give the player enough to form a plan and leave one important thing unknown.
A plan made with full information is a puzzle; a plan made with none is a
guess.

### 2.8 Risk strategy

Players should be able to choose how much risk to carry. Give them the levers.

| Lever | Example |
| --- | --- |
| Odds shown before commitment | The level name and percentage (Part 1) |
| A way to buy better odds | Spend nerve, gear, time or a favour |
| A way to trade odds for reward | Position and effect in file 05 |
| A way to limit the downside | An escape route, a lookout, insurance |
| A way out | Abandon the job and keep what you have |
| A reason to gamble | Rewards that only come from long shots |

**Expected value versus variance.** A safe option with a small sure gain and a
risky option with a larger average gain should both have takers. If one is
better on both average and safety, the other is dead.

### 2.9 Tactics inside an encounter

Whatever the combat or confrontation mode, tactical depth comes from the same
few sources.

| Source | Questions it creates |
| --- | --- |
| **Positioning** | Where to stand; cover, height, flanks, exits |
| **Action economy** | What to do with a limited number of actions; act now or set up |
| **Target priority** | Who first: the dangerous, the weak, the healer, the one about to run |
| **Timing** | Use the big ability now or wait; interrupt or hold |
| **Resource use** | Spend limited abilities in this fight or the next |
| **Counters** | Which tool answers which threat |
| **Synergy** | Setting up a companion's move |
| **Information** | What the enemy can do, and what they know |
| **Objectives other than killing** | Hold, escape, protect, steal, stall, persuade |
| **Terrain and objects** | What in the room can be used |

**Counter relationships.** A simple way to guarantee no single tactic wins:
make three or more approaches that beat each other in a cycle, and enemies
that favour different ones.

| | Beats | Loses to |
| --- | --- | --- |
| Intimidation | The nervous, the hired | The proud, the cornered |
| Charm | The proud, the lonely | The suspicious, the hired |
| Reason and evidence | The suspicious, the careful | The nervous, the stubborn |
| Bribery | The hired, the indebted | The loyal, the rich |

Social encounters can be built on exactly the same structure as fights: read
the opponent, pick the tool, manage a resource, watch for the turn.

### 2.10 The opposition's strategy

Strategy needs an opponent who also makes choices.

| Technique | Effect |
| --- | --- |
| Enemies with distinct plans | Each type demands a different answer |
| Enemies that react to the player's habits | Repeating one tactic stops working; say why in the fiction |
| Rival crews on their own timetable | The world does not wait (the collision clock in file 05) |
| Factions that respond to reputation | Yesterday's choice changes today's opposition |
| Escalation | Success raises attention; the next job is guarded |
| Limited knowledge | Opponents act on what they could know, not on what the player did |

Do not make the opposition cheat invisibly. If guards are more alert because
heat is high, show the heat.

### 2.11 Dominant strategies

A dominant strategy is one that is best in nearly all cases. Once players
find it, the other options die.

| Sign | Cause | Fix |
| --- | --- | --- |
| Every player uses the same build | One stat feeds too many things | Split it; add costs |
| One skill passes most checks | Checks concentrated in one skill | Redistribute; add counters |
| Talking solves everything | Social checks have no cost on failure | Make failure close doors |
| Stealth has no downside | No time pressure, no partial discovery | Add clocks; add "noticed but not caught" |
| Hoard money, buy the best gear | Linear price to power | Diminishing returns; gear with drawbacks |
| Rest after every encounter | Free full recovery | Recovery costs time, and time matters |
| Reload until success | Rolled checks, dull failure | See 1.10 |
| One companion always in the party | Unique utility | Spread utility; give others exclusive content |

**Method.** List every repeatable action and its reward per unit of time and
risk. Anything far above the rest is your dominant strategy. Then playtest
with someone who tries to break the game.

### 2.12 Teaching strategy

| Stage | Give the player |
| --- | --- |
| First mission | One approach that obviously works, and a glimpse of another |
| Second | A situation where the first approach is costly |
| Third | A choice of approach with visible trade-offs |
| After each mission | A summary of what the choice cost and gained |
| Mid-game | A situation that punishes a single-approach build but leaves a way through |
| Late game | A mission that asks for everything, where planning visibly pays off |

Show consequences in a debrief: which doors were opened by which choices, and
what a different approach would have risked. That is how players learn the
game has strategy.

### 2.13 Difficulty and strategy

| Difficulty change | Effect on strategy |
| --- | --- |
| Bigger enemy numbers only | Fights last longer; decisions do not change |
| Scarcer resources | Resource strategy matters more |
| Smarter opposition | Tactics matter more |
| Higher check levels | Builds matter more; generalists suffer |
| Less information | Scouting matters more |
| Harsher consequences | Risk strategy matters more |
| Tighter time | Approach and prioritising matter more |

Offer these as separate settings where possible, so a player who wants
demanding planning but forgiving checks can have it.

### 2.14 Strategy in the crime caper

How the design in file 05 produces strategic decisions:

| Decision | Options | Trade-off |
| --- | --- | --- |
| Who goes on the job | Any three of the crew | Each Room needs a Tongue; no three people cover all of them |
| The approach | Blag, creep, steam-in, switch, inside man, long game | Each leaves different fallout |
| Spending Bottle | Push, resist, flashback, switch register | It does not come back until downtime |
| Taking a favour | Solve a problem now | A debt on the ledger, called in at a bad time |
| Heat | Do the next job now, or lie low | A rival crew moves while you wait |
| Respect | Please one world | Usually at another's expense |
| Fish out of water | Play your difference openly | Worse position, better effect |
| The collision | Arrive early, late, or let others fight first | Whoever holds the object at the end is the target |

### 2.15 Checklist

**Check levels**

- [ ] A named ladder of five to eight levels exists and is used everywhere.
- [ ] Target success rates per level and per kind of character are written down.
- [ ] Expected skill by stage of the game is written down.
- [ ] Every check has a level assigned by fiction.
- [ ] The spread of levels per skill per chapter has been counted.
- [ ] No critical-path check is above Medium without an alternative.
- [ ] Modifier stacking is capped.
- [ ] Every failed check changes something.
- [ ] Odds, contributors and stakes are shown before commitment.
- [ ] Three builds have been simulated through the full check list.

**Strategy**

- [ ] At least three builds are viable to the end.
- [ ] Every mission supports at least three approaches.
- [ ] Each approach has an obstacle it handles badly.
- [ ] At least two resources carry over between missions.
- [ ] The player can scout, and scouting has a cost.
- [ ] The player can adjust risk before committing.
- [ ] The opposition acts on its own plans.
- [ ] No action dominates on reward per time and risk.
- [ ] The game shows the consequences of strategic choices afterwards.
- [ ] A playtester has tried to break it.
