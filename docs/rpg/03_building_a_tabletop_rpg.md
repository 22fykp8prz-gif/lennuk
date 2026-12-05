# Building a tabletop RPG, step by step

The order of work for making a pen-and-paper roleplaying game, from a one-line
idea to a released PDF: what to decide, what to produce at each stage, how to
test it, and how to publish it.

This file is the build process. For the catalogue of mechanics and the dice
maths see file 01; for story, setting and character design see file 02; for
computer RPGs see file 04; for a worked crime-caper game see file 05.

**How far to trust it.** Written from general knowledge of how tabletop games
are designed and published, not checked against current sources. The process
advice is stable. Licence terms, platform fees and store policies change, so
every such statement is marked **(verify)**: read the current text yourself
before you publish anything. Small examples use an invented London
crime-caper game with the working title *Tea Leaves*; it exists only in this
file.

---

## 1. Decide what you are making

"An RPG" covers projects that differ in size by a factor of a hundred. Choose
the size first, because it fixes everything else.

| Form | What it is | Length | Honest effort for a first-timer | Good first project? |
| --- | --- | --- | --- | --- |
| **Scenario for an existing game** | An adventure, heist or mystery that uses someone else's rules | 5 to 40 pages | 2 to 6 weeks of evenings | Yes. You learn structure and playtesting without designing rules |
| **One-page game** | Complete rules on one or two sides of a sheet | 300 to 1,000 words | A weekend to draft, 2 to 4 weeks to make good | Yes. The best training in cutting |
| **Hack** | An existing engine re-themed, with new character options and procedures | 20 to 80 pages | 2 to 4 months | Yes, if you know the parent game well |
| **Zine game** | A small complete game, usually A5, with its own or borrowed core | 16 to 48 pages | 3 to 6 months | Yes, after one of the above |
| **Full original system** | New core rules, character options, GM chapter, setting, starter adventure | 150 to 350 pages | 1 to 3 years, usually with collaborators | No. Do it third or fourth |
| **Setting or sourcebook** | World material, factions, tables, few new rules | 30 to 200 pages | 2 to 12 months | Yes, if writing is your strength |

Three rules of thumb:

1. **Halve the scope, then halve it again.** A finished 12-page game teaches
   more than an unfinished 200-page one, and it is the only kind anyone plays.
2. **If your idea is a setting, write a scenario or a hack.** New rules are
   only worth making when existing ones cannot give the experience you want.
3. **If your idea is a feeling at the table** ("the plan always goes wrong and
   that is the fun"), you may need your own rules, but probably small ones.

For character-led crime material, the natural progression is: a one-shot
scenario for an existing heist engine, then a hack with your own crew and
character types, then (only if the hack strains) your own system.

---

## 2. Set the design goals

Write these down before any rule. They are the test every later decision is
checked against.

### 2.1 The concept sentence

One sentence in this shape:

> *A game about* **who** *doing* **what**, *where the fun is* **which tension**.

> *Tea Leaves is a game about small-time London crooks pulling one job too big
> for them, where the fun is watching a confident plan come apart and talking
> your way out.*

If the sentence needs "and also", there are two games in it. Pick one.

### 2.2 Pillars

Three or four things the game must deliver every session. Each pillar should
be something a rule can serve, and should exclude something.

| Pillar (example) | What it demands of the rules | What it rules out |
| --- | --- | --- |
| **Plans fall apart** | Partial success is the commonest result; complications are generated, not improvised from nothing | Long planning phases; reliable success |
| **Talk is a weapon** | Persuasion, threat and bluff resolved with as much texture as violence | A combat system five times the size of everything else |
| **Everybody owes somebody** | Debts and favours tracked on the sheet and called in by the GM | Lone-wolf characters with no ties |
| **Fast and funny** | A session finishes a job in three hours; resolution takes one roll | Hit points, initiative order, long lists of modifiers |

When a proposed rule serves no pillar, cut it. When two pillars conflict,
decide now which wins.

### 2.3 The table experience

Answer each of these in a line. They are design constraints as real as any
dice mechanic.

| Question | Typical options | Why it matters |
| --- | --- | --- |
| Who is it for? | New players; experienced players; a specific group you know | Sets how much you can assume and how long the rules can be |
| How many players? | 2; 3 to 5 plus a GM; large groups | Spotlight time. Each added player lengthens every scene |
| One game master, or none? | GM; rotating GM; GM-less; solo | A GM-less game must put scene-framing and opposition into procedures |
| Session length? | 1 to 2 hours; 3 to 4 hours | Fixes how many scenes fit, and so how long resolution may take |
| One-shot or campaign? | Single session; 3 to 6 sessions; open-ended | Decides whether you need advancement at all |
| Preparation by the GM? | None; 30 minutes; hours | Low-prep games need generators and procedures in the book |
| Tone? | Comic, tense, bleak, pulpy | Lethality, how failure is described, what the examples sound like |
| How much reading before play? | One page; a chapter; the whole book | Fixes character creation time and the size of the player-facing rules |
| What do players physically do? | Roll dice, draw cards, spend tokens, draw maps | Component cost and the rhythm at the table |
| What happens when a character dies or is caught? | New character; play continues as a contact; game ends | Needs a rule before the first playtest, because it will happen |

### 2.4 The three questions

A widely used check (usually credited to designer Jared Sorensen):

1. What is the game about?
2. How is the game about that?
3. What behaviour does the game reward?

The third is the one designers get wrong. Players do what earns advancement,
resources or spotlight. If *Tea Leaves* gives experience for money stolen,
players will be careful and greedy. If it gives experience for getting into
trouble because of a flaw or a debt, players will make the mess the game is
about. Decide the reward first and the rest follows.

---

## 3. Build on an existing engine, or start fresh

Most good small games are built on someone else's core. That is normal,
respected practice when the licence allows it.

### 3.1 Engines compared

Licence notes are my understanding and may be out of date. **For every row:
verify the current licence text before publishing.** Open licences generally
cover the rules text in a system reference document (SRD), not the original
game's setting, art, trademarks or logos.

| Engine | Core in one line | Good at | Weak at | Licence as I understand it (verify) |
| --- | --- | --- | --- | --- |
| **d20 / D&D 5th edition SRD** | d20 plus modifier against a target number; classes and levels | Heroic fantasy, tactical combat, long campaigns, the largest audience | Anything not about fighting; fragile characters; fast play | SRD 5.1 was released under Creative Commons Attribution 4.0 in 2023 and remains under the older Open Game License; a newer SRD for the 2024 rules followed under Creative Commons. Brand and compatibility wording has its own rules |
| **Pathfinder (2nd edition)** | d20 with degrees of success and a three-action turn | Deep tactical play and character building | Heavy; a big job to hack | Paizo moved to the ORC (Open RPG Creative) licence in 2023; older material was under the Open Game License. A separate compatibility licence covers logos |
| **Fate (Core, Accelerated, Condensed)** | Four Fudge dice plus skill; "aspects" (short phrases) invoked with fate points | Character-driven pulp, any genre, players shaping the story | Gritty resource play; players who dislike narrative currency | SRDs released under Creative Commons Attribution and the Open Game License |
| **Powered by the Apocalypse (PbtA)** | 2d6 plus stat: 10+ success, 7 to 9 success at a cost, 6 or less trouble; playbooks and "moves" | Genre emulation, relationships, GM procedure, low prep | Tactical detail; needs well-written moves, which is hard | No formal licence. The original designers' stated policy has been that you may use the approach and the label without payment; you may not copy text. Read their current statement |
| **Forged in the Dark (from Blades in the Dark)** | Pool of d6s, read the highest: 6 success, 4 to 5 success with a consequence, 1 to 3 failure; position and effect; stress; clocks; flashbacks; crew sheet; downtime | **Crime, heists and gangs.** Skips planning, gets straight to the job, makes complications routine. The strongest fit for caper material | More moving parts than it first looks; the GM must judge position and effect constantly | The Blades in the Dark SRD is under a Creative Commons Attribution licence; the "Forged in the Dark" logo has usage terms |
| **Year Zero Engine** | Pool of d6s, sixes succeed; "push" a roll at a cost; stress or conditions | Survival, horror, tense resource play; easy to teach | High-competence characters; long skill lists | Free League publishes an SRD under its own Free Tabletop License |
| **GUMSHOE** | Investigative abilities find core clues without a roll; general abilities spend points on a d6 | **Mysteries.** Players never stall for lack of a clue. Useful for detective or con-unravelling stories | Action scenes feel thin; point-spending is not to all tastes | An SRD has been available under the Open Game License and Creative Commons Attribution |
| **Basic Roleplaying / d100** | Percentile skills: roll at or under your score | Grounded, lethal, intuitive play; historical and investigative games | Cinematic action; whiffing at low skill | Chaosium released the Basic Roleplaying engine under the ORC licence in 2023. *Call of Cthulhu* and other settings are not included |
| **Cortex (Cortex Prime)** | Build a pool of mixed dice from several traits, keep two for the total | Modular toolkit; relationship and values-driven drama; licensed-property style play | Slow to read results; needs assembly before play | Not openly licensed in the Creative Commons sense. There have been community (non-commercial) and commercial licence routes, and ownership has changed hands. Check the current owner's terms |
| **Savage Worlds** | Trait die against 4, plus a "wild die"; exploding dice; bennies | Fast pulp action with miniatures; many genres | Swingy; a distinct feel that does not disappear when re-themed | Not open. Publishing goes through the publisher's licensee programmes or its community content store, each with terms |
| **Into the Odd, Cairn and similar rules-light games** | Three stats, roll under on a d20 for saves; attacks hit automatically and roll damage; inventory matters | Quick, dangerous, exploratory play; character creation in two minutes; easy to hack | Social and character-drama support is left to the table | *Cairn* is under a Creative Commons share-alike licence; *Into the Odd* has its own third-party "Mark of the Odd" terms; *Knave* is also Creative Commons. Share-alike affects how you may license your own text |
| **Fiasco-style GM-less play** | No GM; a setup of relationships, needs, objects and locations; scenes established or resolved in turn; a "tilt" halfway; an aftermath | **Capers that go disastrously wrong**, in one evening, with no preparation | Campaigns; players who want to win; anyone uncomfortable improvising | *Fiasco* itself is a commercial game. The publisher has had a programme for third-party playsets. Using the general structure is a matter of not copying text; check their terms before using the name |
| **Lasers and Feelings-style one-pagers** | One number between 2 and 5; roll d6s under it for one kind of action, over it for the other; a few tables generate the adventure | One-shots, jam games, teaching yourself to finish | Depth, advancement, long play | Released under a Creative Commons licence. I believe it carries non-commercial and share-alike conditions, which would matter if you plan to sell a hack; check |
| **24XX and other micro-SRDs** | Skill dice from d6 to d12, read on a simple three-band result | Tiny genre games with strong tables | Mechanical depth | 24XX is under Creative Commons Attribution, as I understand it |

### 3.2 Choosing

| If your game is mostly about... | Start from |
| --- | --- |
| A crew doing jobs, heat building, factions pushing back | Forged in the Dark |
| One disastrous caper in an evening, no GM | Fiasco-style structure |
| Relationships and genre beats, GM improvising | Powered by the Apocalypse |
| Solving a mystery | GUMSHOE, or a d100 investigation game |
| Colourful characters defined by phrases, pulp tone | Fate |
| Grounded danger, ordinary people | d100 or Year Zero |
| Exploring dangerous places with fragile characters | Into the Odd or Cairn family |
| Tactical fights and character builds | d20 or Pathfinder |
| A two-hour one-shot or a first finished game | A one-page engine |

### 3.3 Hack or original: the trade

| | Hacking an engine | Original system |
| --- | --- | --- |
| Time to first playtest | Days | Weeks to months |
| Risk the core does not work | Low: it is already tested | High |
| Audience | Existing players of the engine can pick it up | You must teach everything |
| Distinctiveness | Depends on your additions | Can be exactly what you want |
| Legal care needed | Follow the licence, credit correctly | None beyond not copying |
| Usual failure | Re-skin with no reason to exist | Never finished |

Even if you intend an original system, **prototype on an existing engine
first**. Running your setting and characters for three sessions on a borrowed
core shows you exactly which parts of that core fight your idea. Those parts
are your design brief.

### 3.4 What a hack actually changes

A hack that only renames things is not worth releasing. A good hack changes,
roughly in this order of value:

1. **The reward.** What earns advancement.
2. **The character options.** Playbooks, backgrounds or classes written for
   your subject.
3. **The list of actions or skills.** The verbs of your game. A caper game
   wants *Blag*, *Graft*, *Front*; it does not want *Arcana*.
4. **The consequences.** What goes wrong and how it is tracked (heat, debt,
   reputation, injury).
5. **The loop.** What happens between jobs.
6. **The GM tools.** Tables, factions, starting situation.
7. **The dice.** Last, and often not at all.

### 3.5 Licence practice

- Find the SRD or licence page on the publisher's own site and save a dated
  copy of what you relied on.
- Use only the text the licence covers. Paraphrase the rest in your own words
  or leave it out.
- Put the required attribution and licence notice in your book exactly as
  specified.
- Do not use the original game's name, logo or trade dress except as its
  compatibility terms allow.
- Rules mechanics as such are generally not protected by copyright in many
  jurisdictions, but the written expression of them is, and names can be trade
  marks. That is a general observation, not legal advice. If money is
  involved, get proper advice.

---

## 4. The build sequence

Do these in order. The commonest way to fail is to do step 8 first.

| # | Step | You produce | Time (small game) | Done when |
| --- | --- | --- | --- | --- |
| 1 | Concept sheet | One page: sentence, pillars, table facts, touchstones | An evening | A stranger can say what a session looks like |
| 2 | Core resolution | Half a page: when to roll, what to roll, what results mean | 1 to 3 evenings | You can resolve any action in under a minute |
| 3 | Character sheet first | A draft sheet and three filled-in characters | 1 to 2 evenings | A character can be made in the time you set |
| 4 | One playable situation | A single scene or job with a goal, opposition and complications | An evening | It fits on one page |
| 5 | Playtest zero (solo) | Notes from playing all the parts yourself | An evening | You have rolled every kind of roll at least five times |
| 6 | First table playtest | A session with friends; a notes sheet | One session | Somebody did something you did not expect |
| 7 | Iteration loop | Changed rules, re-tested, change log | 3 to 6 sessions | The same problems stop appearing |
| 8 | The rest of the rules | Advancement, harm and recovery, gear, downtime, edge cases | 2 to 4 weeks | Nothing needed mid-session is missing |
| 9 | GM procedures and tools | How to run it; tables; prep sheet | 1 to 3 weeks | Someone else can run it without you |
| 10 | Starting scenario | A ready-to-run first session | 1 to 2 weeks | A blind tester runs it from the text |
| 11 | Examples of play | Short annotated exchanges for each core rule | A few evenings | Every procedure has one |
| 12 | Editing | Structural edit, rules edit, copy-edit, proofread | 1 to 3 weeks | A fresh reader finds no ambiguity |
| 13 | Layout | A laid-out PDF and a printer-friendly version | 1 to 3 weeks | Every rule can be found in ten seconds |
| 14 | Art | Cover, spot art or none; all licences recorded | Parallel with 13 | You can prove the right to use every image |
| 15 | Release | Store page, files, price, a short pitch | A few days | Someone you do not know downloads it |

### Step 1. Concept sheet

One page, kept in front of you throughout:

- The concept sentence (2.1).
- Three or four pillars (2.2).
- Table facts: players, GM or not, session length, one-shot or campaign.
- **Touchstones:** three to five films, books or games that give the tone.
  These are for you and for the back cover, not to be reproduced.
- **What a session looks like,** as a five-line sequence: "The crew hear about
  a job. They take it for bad reasons. They go in with half a plan. It goes
  wrong in a specific way. They get out owing more than they made."
- **What the characters do,** as five to eight verbs.
- **What the game is not.** Three things you are deliberately leaving out.

### Step 2. Core resolution

Decide only this much at first:

| Question | Example answer for *Tea Leaves* |
| --- | --- |
| When do we roll? | Only when the outcome is uncertain *and* failure would be interesting |
| Who rolls? | Players only; the GM never rolls |
| What do we roll? | A pool of d6s equal to the action rating, plus one for help, plus one for accepting a debt |
| How do we read it? | Highest die: 6 clean; 4 or 5 it works but something goes wrong; 1 to 3 it goes wrong |
| What does failure do? | The situation changes: a complication from a short list, never "nothing happens" |
| What can a player spend to do better? | Nerve (a small pool) and favours |
| What is at stake by default? | Heat, time, harm, or a debt |

Rules for this step:

- **One core mechanic.** Everything else should be a variation of it.
- **Failure must move the story.** "You fail, try again" is the most common
  design flaw in the hobby.
- **Count the steps.** Say what you do, gather dice, roll, read, narrate.
  More than five steps per roll will drag.
- **Borrow shamelessly at this stage.** You are testing your game's subject,
  not your originality.

File 01 has the catalogue of resolution mechanics and the probabilities.

### Step 3. Character sheet first

Design the sheet before the character rules. The sheet is the list of things
the game cares about; anything not on it will be forgotten in play.

Write three sample characters by hand. If filling one in takes longer than
your target (10 minutes for a one-shot game, 30 for a campaign game), cut
fields. If two of the three look mechanically the same, your options are not
distinct enough. Section 6 covers the sheet in detail.

### Step 4. One playable situation

Not an adventure. One situation that exercises the core rule:

> **The lock-up.** A van full of somebody else's cigarettes is in a lock-up
> under the arches. The owner is at a christening until four. A lad is
> minding it. The crew have ninety minutes and a borrowed Transit.
> *Complications:* the lad knows one of them; the Transit is recognisable;
> the cigarettes are not cigarettes.

It needs a clear goal, a time pressure, a person in the way, and three things
that can go wrong. One page at most.

### Step 5. Playtest zero (solo)

Play it alone, taking every part. It feels foolish and it is the cheapest
test you will ever run. You are looking for:

- Rolls where you did not know what to roll.
- Results where you did not know what happens next.
- Numbers that never matter, and numbers you kept wishing you had.
- How often each result came up, against what you intended.
- Anything you had to invent on the spot. Each of those is a missing rule or a
  rule you do not need.

Roll every type of roll at least five times. Fix the obvious, then stop: do
not polish before real people have touched it.

### Step 6. First table playtest

Two to four friends, ninety minutes to two hours, pre-made characters.

- Explain the rules in five minutes or less. If you cannot, that is the first
  finding.
- Run the one situation. Let it go wherever it goes.
- **Do not fix rules mid-session** unless play stops. Note it and move on.
- Keep a sheet with three columns: *confused*, *slow*, *lit up*. Tick as you
  go.
- Stop with fifteen minutes left and ask the questions in section 9.3.

The purpose of this session is not to find out whether the game is good. It
is to find out what the game is: what players reach for, what they ignore,
where the laughter and the tension come from.

### Step 7. The iteration loop

```
play  ->  note problems  ->  rank them  ->  change ONE or TWO things  ->  play again
```

- **Change little each time.** If you change five rules and the session is
  better, you do not know why.
- **Keep a change log** with dates and reasons. You will otherwise re-try
  ideas you already rejected.
- **Version your document** (v0.1, v0.2). Playtesters must know which they have.
- **Fix in this order:** confusion, then slowness, then flat results, then
  balance. Balance last, because fixes to the first three change the numbers
  anyway.
- **Protect what lit up.** When a rule produces the moment players retell
  afterwards, build the game around it and cut what competes with it.

You leave the loop when two consecutive sessions with different players turn
up no new structural problem.

### Step 8. The rest of the rules

Only now write everything else, and only what play has shown you need.

| Subsystem | Question it answers | Smallest version that works |
| --- | --- | --- |
| Harm and recovery | What happens when you are hurt, and how long does it last? | Three levels of injury written as words, each giving a penalty |
| Stress or nerve | What do players spend to push their luck? | One track of 6 to 9 boxes; filling it takes you out of the scene |
| Advancement | How do characters change? | Mark experience when a trigger happens; every few marks, raise one thing |
| Gear | What do you have on you? | A load limit and "you have what a person like you would have" |
| Money | How rich are you? | An abstract rating from 0 to 4, not pounds and pence |
| Heat or consequences | What follows you home? | One shared track that the GM spends to bring trouble |
| Downtime | What happens between jobs? | Each player chooses two activities from a short list |
| Relationships | Who do you know and owe? | Three named contacts per character, one of them a debt |
| Factions | Who else wants things? | A list of names, each with a goal and a clock |
| Edge cases | Player against player; group actions; helping | One line each |

For each, ask: does it serve a pillar? Did a playtest need it? If both
answers are no, leave it out of the first release.

### Step 9. GM procedures and tools

Advice ("keep the pace up") is nearly useless. Procedures ("when the table
goes quiet, tick the nearest clock and say what the players see") are what
make a game runnable by someone who is not you. Write:

- **What the GM does in a turn of conversation:** describe, ask "what do you
  do?", decide whether to roll, set the stakes, narrate the result.
- **How to set difficulty or position,** with three worked examples.
- **A list of complications** to pick from when a roll goes wrong.
- **How to start a session and how to end one.**
- **How to prepare,** as a fill-in sheet that takes the time you promised.
- **The tables** (section 7).

### Step 10. The starting scenario

Almost everyone's first session of your game will be the scenario in the back
of the book, so it is the most important chapter. It should:

- Be runnable after one read, with twenty minutes' preparation.
- Teach the rules in order: an easy roll first, a risky one, then the whole
  machinery.
- Come with pre-made characters who have reasons to be there and reasons to
  disagree.
- Fit your stated session length, tested with a clock.
- Show off the pillars. If the game is about plans falling apart, the
  scenario must have a plan that falls apart.

### Step 11. Examples of play

For every procedure, a short example with named players and characters,
showing the dice and the reasoning:

> Priya says Dolores walks up to the lad minding the lock-up and tells him
> his uncle sent her for the van. The GM says that is a Blag, risky because
> the lad has met the uncle. Priya has Blag 2 and takes a third die by saying
> Dolores uses her brother's name, which puts her in his debt. She rolls 5, 3,
> 2. Highest is 5: it works, with a cost. The GM says the lad hands over the
> keys and then gets his phone out "just to check".

Good examples include a mistake being corrected, a judgement call, and a
result the players did not want.

### Step 12. Editing

Four separate passes, ideally not all by you:

1. **Structural.** Is everything in the order a reader needs it? Is anything
   said twice, or differently in two places?
2. **Rules.** Hunt ambiguity. Every "may", "can" and "should" is checked.
   Every term is used for one thing only.
3. **Copy.** Plain sentences, consistent capitalisation of game terms,
   consistent numbers.
4. **Proof.** After layout, on paper, read aloud or backwards.

A blind playtest (section 9.4) is the best rules edit there is.

### Step 13. Layout

See section 11.2. Lay out only when the text is final; re-flowing a book for
late rule changes costs days.

### Step 14. Art

See section 11.3. A clean, readable book with no art is better than a
cluttered one with poor or unlicensed art.

### Step 15. Release

See section 11.5. Release a "version 1.0" you are content with, and accept
that you will issue a corrected file within a month.

---

## 5. Writing rules text

### 5.1 Order of presentation

Readers need to know what the game is before how to do anything. A reliable
order:

1. What this game is, in half a page. What you need to play.
2. An example of play, one page, before any rules.
3. The core rule.
4. Making a character.
5. The rest of the player-facing rules.
6. Running the game.
7. Tools and tables.
8. The starting scenario.
9. Reference: summary sheet, glossary, index, character sheet.

Put **player material before GM material**, and mark clearly where the
players can stop reading.

### 5.2 Procedures over advice

| Advice (weak) | Procedure (strong) |
| --- | --- |
| "Make failure interesting." | "On a 1 to 3, choose one: a new person arrives; something is lost or broken; time runs out; someone gets hurt." |
| "Keep the spotlight moving." | "After each roll, turn to the player who has spoken least and ask what their character is doing." |
| "Prepare a memorable villain." | "Write the name, what they want from the crew, what they will do if refused, and one habit of speech." |
| "The world should feel alive." | "At the end of each session, advance two faction clocks by one segment and say what changed." |

Write rules as numbered steps wherever there is a sequence. Use "you" for the
player and name the GM consistently.

### 5.3 Language

- **One term, one meaning.** If "scene" is a rules term, never use it loosely.
- **Mark game terms** the same way every time (capital or bold, not both).
- **Short sentences, active verbs.** "Roll two dice", not "two dice are rolled".
- **State the default, then exceptions.**
- **Say why,** briefly, when a rule looks odd. Readers follow rules they
  understand.
- **Cut flavour out of rules paragraphs.** Put it in sidebars and examples.
- **Write for the table as well as the armchair.** People look things up in
  the middle of a session, standing up, with a drink in the other hand.

### 5.4 Reference material

- **Tables** for anything looked up during play. Each on one page, never
  split across a page turn.
- **A one-page rules summary** for players.
- **A one-page GM summary.**
- **A glossary** of every game term with its page.
- **An index** for anything over about 40 pages; a detailed contents list
  below that.
- **Cross-references** with page numbers, added last.

### 5.5 The two-page test

Before writing the full text, write the whole game on two sides of paper:
what it is, the core rule, how to make a character, what the GM does, how a
session runs. Then hand it to someone and see whether they can start playing.

If you cannot fit it, you do not yet know what the core of your game is. If
you can, those two pages become your quick-start, your summary sheet and the
skeleton of the book. Repeat the test whenever the rules change.

---

## 6. The character sheet as the interface

The sheet is the thing players look at for the whole session. It teaches the
game, tells players what they can do, and tells them what matters.

### 6.1 What goes on it

| Block | Purpose | Notes |
| --- | --- | --- |
| Identity | Name, alias, look, one-line background | Short. Prompts for roleplay, not biography |
| Type | Playbook, class or role | Gives a niche so players do not overlap |
| Ratings | The numbers used in rolls | Few. Six to twelve is plenty |
| Special abilities | What only this character can do | Full rule text on the sheet if it fits |
| Resources that go up and down | Stress, nerve, health, luck | Boxes to tick, placed where a pencil reaches |
| Harm | Current injuries | Written as words, with the effect beside them |
| Relationships | Contacts, rivals, debts | Named people. This is where character work lives |
| Drive and flaw | What they want; what gets them in trouble | Should connect to the reward |
| Gear | What they carry | A short list or load boxes |
| Advancement | Experience track and triggers | Print the triggers on the sheet |
| Rules reminder | The core roll in three lines | Saves a book look-up every time |

### 6.2 Layout principles

1. **Most-used things largest and nearest the writing hand's edge.**
2. **Group by when it is used:** in a roll, when hurt, between jobs.
3. **Boxes for anything that changes;** lines for things written once.
4. **Print the rule next to the thing it governs.**
5. **Leave white space.** Players write notes.
6. **One side for play, the other for background and advancement.**
7. **Works in black and white on a home printer.**
8. **Test it:** hand it to someone who has not read the rules and ask what
   they think the game is about. The sheet should answer.

### 6.3 A text mock-up

```
+------------------------------------------------------------------+
| TEA LEAVES                                        crew: ________ |
| Name ______________  Known as "__________"   Type: THE FRONT     |
| Look ____________________________________________________________|
| I'm in this because _____________________________________________|
+-------------------------------+----------------------------------+
| ACTIONS (dice you roll)       | NERVE  [ ][ ][ ][ ][ ][ ][ ][ ]  |
|                               |  spend 2: +1 die                 |
|  TALK        MOVE             |  spend to resist a consequence   |
|  Blag  ( )   Leg it  ( )      |  full: you lose it. Out of scene |
|  Front ( )   Drive   ( )      +----------------------------------+
|  Lean  ( )   Sneak   ( )      | HARM                             |
|                               |  3 Out of it _______ (need help) |
|  THINK       DO               |  2 Hurt ___________ (-1 die)     |
|  Clock ( )   Graft   ( )      |  1 Shaken ____ ____ (less effect)|
|  Plan  ( )   Fix     ( )      +----------------------------------+
|  Know  ( )   Scrap   ( )      | HEAT ON ME  [ ][ ][ ][ ]         |
+-------------------------------+----------------------------------+
| THE ROLL: dice = action (+1 help, +1 take a debt). Read highest. |
|   6 = clean   4-5 = works, at a cost   1-3 = it goes wrong       |
+------------------------------------------------------------------+
| WHAT ONLY I DO                                                   |
|  [x] Butter Wouldn't Melt: when you lie to someone who wants to  |
|      believe you, a 4-5 counts as a 6.                           |
|  [ ] ___________________________________________________________ |
+-------------------------------+----------------------------------+
| PEOPLE                        | ON ME (pick up to 5)             |
|  Owes me: __________________  |  [ ] decent suit   [ ] burner    |
|  I owe:   __________________  |  [ ] van keys      [ ] tools     |
|  Family:  __________________  |  [ ] a few quid    [ ] something |
|  Hates me:__________________  |                        I shouldn't|
+-------------------------------+----------------------------------+
| EXPERIENCE [ ][ ][ ][ ][ ][ ]   mark one at session end if:      |
|  - my flaw (_____________) made things worse                     |
|  - I paid a debt or took one on    - the crew got away with it   |
+------------------------------------------------------------------+
```

Things this mock-up does on purpose: the roll is printed on the sheet; debts
are named people; experience comes from trouble and from getting away with
it, which is the behaviour the game wants.

---

## 7. GM-side tools

A game is as easy to run as its tools make it. These are worth more pages
than extra rules.

### 7.1 Random tables

| Table | Use | Tips |
| --- | --- | --- |
| Names | Instant NPCs | 30 to 50 first names, surnames and nicknames suited to the setting |
| Job or hook generator | Starts a session | Three or four columns rolled separately: who wants it, what, where, the catch |
| Complications | When a roll goes wrong | Grouped by scene type; specific, not "something bad happens" |
| NPC traits | Gives a voice quickly | Want, manner, one physical detail |
| Locations | Somewhere to set a scene | Each with one useful feature and one hazard |
| Rumours | Leads and red herrings | Mark which are true |
| Encounters | The world intruding | Tie to factions and heat |
| Loot | What was actually in the bag | Include trouble: marked notes, somebody's ledger |

Good tables have **specific, usable entries**, each of which suggests a scene.
Use d6, d66 (two d6 read as tens and units, giving 36 results) or d20; avoid
tables so long that no entry gets tested.

A small job generator, as an example of format:

| d6 | Who wants it done | The job | Where | The catch |
| --- | --- | --- | --- | --- |
| 1 | A bookie with a grudge | Lift a ledger | A snooker hall | It is being watched already |
| 2 | Somebody's mum | Get a lad out of a debt | A car auction | The lad does not want out |
| 3 | A solicitor, off the record | Swap one van for another | A wedding at a golf club | The client lied about the contents |
| 4 | An old face, just out | Recover what was buried | A building site | A rival crew has the same tip |
| 5 | A bent copper | Make evidence vanish | A storage unit | He intends to nick you after |
| 6 | Nobody. It was your idea | Rob the wrong person | Their own front room | They are delighted to meet you |

### 7.2 NPC and location stat blocks

Keep them to what a GM reads in three seconds:

```
MAUREEN "THE BANK" DOYLE - moneylender, sixties
Wants: her money, and to be asked nicely.
If crossed: sends her nephews, then stops speaking to your mum.
Voice: never raises it. Calls everyone "sweetheart".
Clock: [ ][ ][ ][ ] patience
```

### 7.3 Faction sheets

For each group that matters: name, what it wants, what it has, who leads it,
how it feels about the player characters (a number from -3 to +3 works), and
a clock for its current project. Between sessions, advance one or two
clocks. This single procedure makes the setting move without preparation.

### 7.4 Clocks

A circle divided into four, six or eight segments, filled in as something
approaches: an alarm, a rival's scheme, a long job. Clocks turn "the GM
decides when" into something players can see and race. Decide and write down
what happens when each fills.

### 7.5 The session prep sheet

One page, to be filled in within the preparation time you promised:

```
SESSION PREP
What happened last time (3 lines): ________________________________
Loose ends the players care about: ________________________________
Clocks to advance: _________________  What that looks like: ________
Opening scene (in the middle of something): _______________________
Three people who want something from the crew:
  1 ____________ wants ____________
  2 ____________ wants ____________
  3 ____________ wants ____________
Two places likely to come up: _____________ / _____________
One thing that will happen if the crew do nothing: ________________
A question I want answered by the end: ____________________________
```

### 7.6 Session zero and safety tools

Include a short section on setting up a game together. A page is enough.

**Session zero** is a first meeting, or the first half-hour, where the group
agrees what they are playing: tone, content, how characters know each other,
scheduling, house rules.

**Safety tools** are simple agreed methods for handling content people do not
want at the table. Crime stories can go to violence, abuse, slurs and
exploitation very quickly, so a caper game should name them.

| Tool | How it works, briefly |
| --- | --- |
| **Lines and veils** | Before play, the group lists *lines* (content that will not appear at all) and *veils* (content that may happen but is not described: "fade to black") |
| **X-card** | A card on the table. Anyone may tap it to have the current content dropped or changed, with no explanation required. The GM uses it too, to make it normal |
| **Script change** | Borrowed from video controls: call "pause", "rewind" or "fast-forward" to stop, redo or skip a scene |
| **Open table** | Anyone may leave or take a break at any time without giving a reason |
| **Stars and wishes** | At the end, each person names something they liked (a star) and something they would like more of (a wish). Doubles as feedback |
| **CATS** | A quick pitch before play covering concept, aim, tone and subject matter |

Describe them in your own words, credit their originators by name where you
know them (check the names and current versions), and say which your game
recommends. Also state your own game's default content: what it is and is not
about.

---

## 8. Scenario and adventure design for the table

### 8.1 Situations, not plots

A plot is a sequence of events that must happen. Players will break it in the
first ten minutes, and the GM is then forced either to push them back
(railroading) or to throw the preparation away.

A situation is a set of people who want things, places where things are,
and pressures that will act if nobody interferes. Whatever the players do,
the situation responds. Prepare:

- **The goal** and why the characters want it.
- **The people:** what each wants, knows, and will do.
- **The places:** what is there, how to get in, what goes wrong there.
- **The clocks:** what happens, and when, if the characters do nothing.
- **The twist:** one fact that changes what the job means once discovered.

### 8.2 Node-based design

Think of a scenario as nodes (places, people, events) joined by leads. Each
node contains information or opportunity pointing to others. Players may
visit them in any order.

- **Give every important conclusion at least three ways to be reached.**
  Players miss, forget or misread single clues. This is often called the
  three-clue rule, a term from the GM writer Justin Alexander, who also
  popularised node-based design.
- **No node should be a dead end.** Each points onward to at least two others.
- **No node should be compulsory** unless it is the finale, and even then
  allow more than one way in.

A small caper as nodes:

```
            [The Fixer's caff]  -- who hired you, and why they lied
               /          \
   [The lock-up]  ------  [The christening]  -- the owner, and his real business
        |      \            /        |
   [The lad]   [The van's contents]  [The rival crew]
         \           |              /
              [The hand-over on the marshes]
```

### 8.3 Prep-light formats

| Format | What it is | Fits |
| --- | --- | --- |
| **One-page scenario** | Goal, map or node diagram, six NPCs, a complications table | One-shots |
| **Five-scene outline** | Hook, obstacle, twist, crisis, aftermath, each a few lines | Convention games |
| **Location with a timetable** | A place, the people in it, and what happens hour by hour | Heists, mysteries |
| **Faction web** | Groups, their goals and clocks; no set events | Campaigns |
| **Table-driven** | The players and GM roll the job at the table | Low-prep games, GM-less play |
| **Heist frame** | Target, three layers of security, the prize, the thing nobody mentioned, the exit | Capers |

For heists, two structures are well established: plan in detail and then
watch it break; or skip the planning, start at the first obstacle, and let
players use **flashbacks** to reveal what their characters prepared. The
second keeps the table moving and is the main reason heist games changed in
the last decade.

### 8.4 One-shot versus campaign

| | One-shot | Campaign |
| --- | --- | --- |
| Characters | Pre-made, with built-in conflicts | Player-made, with room to grow |
| Stakes | Everything, tonight; characters may be ruined | Sustainable; consequences accumulate |
| Rules needed | Core roll and harm | Plus advancement, downtime, factions |
| Structure | One situation with a hard clock | A web that reacts over time |
| Ending | Designed in: an aftermath for each character | Emergent; plan for seasons of 6 to 10 sessions |
| Risk | Running out of time | Losing momentum |

Design the one-shot first. A campaign game is a one-shot game with a loop
around it.

### 8.5 A one-shot template with timing

For a three-and-a-half-hour slot with four players:

| Clock | Phase | What happens | Tips |
| --- | --- | --- | --- |
| 0:00 to 0:15 | Welcome | Pitch, tone, safety tools, hand out characters | Use the two-page summary |
| 0:15 to 0:30 | Characters | Players choose from pre-mades and answer two questions each: how do you know the person on your left; what do you need the money for | These answers are your material |
| 0:30 to 0:45 | The hook | Start in a scene with something already happening. The job is offered; teach the roll on something low-stakes | First roll within ten minutes of starting play |
| 0:45 to 1:30 | Legwork | Two or three short scenes gathering what they need: a contact, a look at the place, a problem with the plan | One scene per pair of players; cut hard |
| 1:30 to 1:40 | Break | | Use it to decide which complications to bring |
| 1:40 to 2:40 | The job | It starts going to plan; then the twist | Bring in the twist no later than 2:10 |
| 2:40 to 3:10 | The getaway | Everything at once; clocks fill; debts called in | Split the party and cut between them |
| 3:10 to 3:25 | Aftermath | Each player narrates where their character is a month later | One sentence from the GM, then theirs |
| 3:25 to 3:30 | Close | Stars and wishes | Write the answers down |

If time is short, cut legwork, never the aftermath. An ending is what makes
people want to play again.

---

## 9. Playtesting properly

### 9.1 What to test at each stage

| Stage | Who | You run it? | You are testing | Ignore for now |
| --- | --- | --- | --- | --- |
| Solo | You | Yes | Does the core roll produce results you can narrate? | Everything else |
| Friendly | Friends | Yes | Is it fun? What do players reach for? Where is it confusing? | Balance, wording |
| Focused | Mixed group | Yes | One subsystem at a time: advancement, downtime, the scenario's timing | Unrelated complaints |
| Stranger | People you do not know | Yes | Does your pitch match the experience? Does it survive different play styles? | Requests to become a different game |
| Blind | Another group and GM | **No** | Can it be learned and run from the text alone? | Your wish to explain |
| Long | A group, 4 or more sessions | Either | Does advancement work? Does it stay interesting? Do numbers break? | |

### 9.2 Running a test

- State what you are testing before you start, to yourself and the players.
- Play the rules as written, including the bad ones.
- Time things: character creation, the first roll, the longest single
  resolution, the whole session.
- Watch faces and posture, not just what people say. Phones coming out is
  data.
- Record audio if everyone agrees; you will not remember the detail.

### 9.3 Questions to ask

Ask about experience, not about fixes.

| Ask | Because |
| --- | --- |
| What was the best moment? | Tells you what to protect |
| When were you bored or waiting? | Finds the slow parts |
| Was there a time you did not know what you could do? | Finds gaps in the sheet and the rules |
| Was there a rule you forgot existed? | Candidates for cutting |
| What did you think the game wanted you to do? | Tests whether the reward is working |
| Did your character feel different from the others? | Tests the options |
| How would you describe this game to a friend? | Tests the pitch |
| Would you play again? What would you do differently? | The honest summary |

Avoid "Did you like it?" (people are polite) and "How would you fix it?"
(players are good at finding problems and poor at solving them).

### 9.4 Blind playtests

Send the document to a group you will not be present with. Ask the GM to note
every time they had to guess, look something up twice, or make a ruling. Ask
for:

- How long preparation took.
- Any rule they got wrong, discovered afterwards.
- Questions the players asked that the text did not answer.
- What they changed or skipped.

A blind test is unpleasant and is the single most valuable test. Most of what
it finds are things you have been explaining aloud without realising.

### 9.5 Reading feedback

- **Problems are real; proposed solutions are optional.** "The fight dragged"
  is a fact about the session. "Add armour rules" is one guess at a cause.
- **Count, do not weigh.** One loud objection is one data point. The same
  quiet confusion at three tables is a defect.
- **Separate taste from fault.** A player who wanted tactical combat in a
  talking game is telling you about themselves, unless your pitch promised it.
- **Check against the pillars.** Feedback pushing the game away from them is
  usually to be declined, politely.
- **Look for what was not said.** A subsystem nobody mentions is not working.

### 9.6 When to stop

Stop testing and release when:

1. Two sessions running with different groups reveal no new structural
   problem.
2. A blind test has run without the GM needing to contact you.
3. Session length and character creation time match what the cover says.
4. The changes you are making are getting smaller and are matters of taste.

There will be errors after release. Publish errata and move on; a game that
is never released teaches nobody anything.

---

## 10. Probability and balance, briefly

File 01 has the full treatment. At the table you need only this:

- **Know your three numbers:** how often a typical character succeeds
  cleanly, succeeds at a cost, and fails, at the commonest roll. Write them
  on your concept sheet.
- **Players enjoy succeeding around two times in three** at things their
  character is meant to be good at. Much lower feels incompetent; much higher
  makes rolling pointless.
- **In mixed-result systems, the middle band is the game.** If "success at a
  cost" comes up about half the time, the GM needs a deep supply of costs.
  That is a writing task (complication lists), not a maths one.
- **Bonuses matter more than they look.** In a 2d6 system each +1 moves the
  odds by roughly 8 to 14 percentage points near the middle. In a
  highest-of-pool d6 system, going from one die to two takes the chance of a
  clean 6 from about 17% to about 31%, and the chance of at least a 4 from
  50% to 75%.
- **Balance means spotlight, not equal numbers.** Each character type needs a
  situation where it is the obvious person to act, roughly once a session.
  Check by listing scene types down a page and character types across; no
  empty rows or columns.
- **Test the extremes.** Build the strongest and weakest legal starting
  characters and run the same scene with each. If one never fails or the
  other never succeeds, narrow the range.
- **Fix by removing, not adding.** A counter-rule to patch a broken rule
  doubles what players must remember.

---

## 11. Production and publishing

### 11.1 Writing tools

Anything that keeps versions and exports cleanly. Common choices: a word
processor with shared comments for playtesters; plain text or Markdown under
version control; a notes tool for tables. Keep the manuscript free of layout
until the text is final, and keep a single master copy.

### 11.2 Layout

| Tool | Cost | Notes |
| --- | --- | --- |
| Word processor with styles | Free or already owned | Perfectly good for a one-page game or simple zine |
| Affinity Publisher | Paid once (pricing has changed over time; verify) | Popular with small publishers |
| Adobe InDesign | Subscription | Industry standard; most printers' guides assume it |
| Scribus | Free, open source | Capable, less polished |
| Canva and similar | Free tier and subscription | Quick for one-pagers; weak for long text |
| Markdown or Typst pipelines | Free | Good for text-heavy books if you are comfortable with them |
| Browser tools styled after popular games | Free | Fast results; check the terms for the look and fonts they imitate |

Layout principles for rules:

- **A5 or digest size** for zines; A4 or US Letter for home printing. Decide
  early: it sets how long every table can be.
- **One topic per spread** where you can, so the book lies open at what is
  needed.
- **Two typefaces at most:** one for text, one for headings.
- **Body text 9.5 to 11 point** with generous line spacing.
- **Headings that describe content** ("Getting hurt"), not atmosphere.
- **Tables never split across pages.**
- **Page references** checked after the last change.
- **A printer-friendly version:** no background textures, minimal ink.

### 11.3 Fonts and art

**Fonts.** Use typefaces whose licence allows commercial use and embedding in
PDFs. Many freely available fonts are under the SIL Open Font License, which
generally permits this (verify for each font). Fonts that came with your
computer or a design programme may have restrictions on embedding or
commercial use.

**Art.** Your options, cheapest first:

| Source | Cost | Care needed |
| --- | --- | --- |
| No art; typography and diagrams | Free | None. Often the best-looking choice for a small game |
| Public domain images | Free | Confirm public-domain status in your country and where you sell |
| Creative Commons images | Free | Follow the exact terms: attribution, share-alike, non-commercial |
| Stock art packs sold for RPG publishers | Low | Read each pack's licence; some limit print runs or need credit |
| Your own drawings, photographs or collage | Free | Collage from others' images raises its own rights questions |
| Commissioned illustration | From tens to hundreds of pounds per piece, more for covers (very variable) | Written agreement: what you may use it for, credit, fee, deadline. Pay promptly |

Keep a spreadsheet of every image and font: source, licence, date, proof.

**Machine-generated images.** Stores and crowdfunding platforms have adopted
policies on these, ranging from labelling requirements to restrictions, and
many buyers in this hobby will not buy books that use them. Policies are
changing; check each platform's current rules (verify) and think about your
audience.

### 11.4 Print or PDF

| | PDF only | Print on demand | Print run |
| --- | --- | --- | --- |
| Up-front cost | None | None or a proof copy | Hundreds to thousands |
| Risk | None | Low | You hold unsold stock |
| Unit cost | Zero | High per copy | Low per copy at volume |
| Quality control | Total | Variable; always order a proof | High, with a good printer |
| Fulfilment | Automatic | Handled by the service | You post parcels, or pay someone |
| Fits | First releases, one-pagers | Zines and books with steady small sales | Crowdfunded projects with known demand |

Release the PDF first. Add print when people ask for it.

### 11.5 Accessibility

- Real text in the PDF, not images of text, so it can be searched and read
  aloud.
- Bookmarks and a linked contents list.
- A plain, single-column, no-background version alongside the designed one.
- High contrast; do not rely on colour alone to carry meaning.
- Character sheets that are form-fillable, and a text-only version.
- Alternative text for images where your tool supports it.
- Plain language, and a glossary.

### 11.6 Where to publish

Fees and terms below are from memory and **must be verified**; they change.

| Route | What it is | Typical terms as I recall them (verify) | Good for |
| --- | --- | --- | --- |
| **itch.io** | Open storefront for independent games | You choose the platform's share, with a default around a tenth; pay-what-you-want and free pricing supported; hosts game jams | First releases, small games, experiments, community copies |
| **DriveThruRPG** | The largest dedicated RPG PDF store, with print on demand | Takes roughly a third of the sale price, slightly less if you sell there exclusively; has community-content programmes for some publishers' games with their own terms | Reaching existing RPG buyers; print on demand |
| **Your own site or shop** | A simple storefront | Payment-processor fees only; you bring all the traffic | Established audiences |
| **Crowdfunding** (Kickstarter, BackerKit, Gamefound and others) | Pre-orders to fund a print run or art | A platform fee of around a twentieth plus payment processing; you must budget for printing, postage, tax and fulfilment | Projects with a finished, tested draft and an existing audience. Not a first step |
| **Zine-focused crowdfunding events** | An annual season, usually around February, for small RPG zines | Varies by platform and year | Small print projects |
| **Game jams** | Time-limited themed events, mostly on itch.io | Free to enter | Deadlines, feedback, finding collaborators, finishing something |
| **Community content programmes** | Publisher-run schemes for selling material for their game | The publisher takes a larger share and sets content rules | Scenarios and supplements for an established game |

A sensible path: release a free or pay-what-you-want playtest version; enter
a jam; release a paid 1.0 as a PDF; add print on demand; consider
crowdfunding only for a later, larger edition.

### 11.7 Pricing

Prices vary widely and these are rough impressions, not data:

- One-page games: free or pay-what-you-want.
- Zines as PDF: a few pounds or dollars up to around ten.
- Full books as PDF: often ten to twenty-five.
- Print: cost of manufacture plus postage sets a floor.

Do not price at nothing by default; a small price signals a finished thing.
"Community copies" (free copies for those who cannot pay, often funded by
those who pay extra) are a well-liked convention on itch.io.

Other practicalities: income is taxable; stores handle sales tax or VAT
differently (verify for your country); keep records from the first sale.

### 11.8 The store page

- One sentence saying what the game is.
- What you need to play: players, time, dice.
- Three bullet points on what is distinctive.
- Page count and file formats.
- Content notes.
- A preview: the two-page summary or the character sheet.
- Credits and licence notices.

### 11.9 Community

- Share work in progress where designers gather: forums, chat servers, jam
  pages. Give feedback on others' drafts; it is how you get readers for yours.
- Run your game online and at conventions; a designer running a table is the
  best marketing a small game has.
- Make it easy for others to make things for your game: state clearly what
  they may do, and consider releasing your own rules text under an open
  licence.
- Credit everyone: playtesters by name (with permission), editors, artists,
  and the designers whose work you built on.

---

## 12. Realistic timelines

| Project | Evenings-and-weekends time | Sessions of playtesting |
| --- | --- | --- |
| One-page game | 2 to 4 weeks | 3 to 5 |
| Scenario for an existing game | 3 to 6 weeks | 3 to 4, one of them blind |
| Hack, 30 to 60 pages | 3 to 5 months | 8 to 12 |
| Zine game | 4 to 6 months | 8 to 15 |
| Full original system | 1 to 3 years | Dozens, across many groups |

Writing is usually a third of the time. Testing and revising is another
third. Editing, layout and release is the last third, and is the part
first-time designers leave out of the plan.

### 12.1 A twelve-week plan for a small game

For a 16 to 24 page caper game built on an existing engine, working roughly
six to eight hours a week.

| Week | Goal | Output | Check |
| --- | --- | --- | --- |
| 1 | Concept | Concept sheet; choice of engine; licence read and saved | The concept sentence has no "and also" |
| 2 | Core and sheet | Half-page of core rules; draft character sheet; three sample characters | A character takes under ten minutes |
| 3 | First situation; solo test | One-page situation; playtest-zero notes; v0.1 | Every roll type rolled five times |
| 4 | First table test | Session with friends; notes; ranked problem list | You know what lit up |
| 5 | Iterate | v0.2 with one or two changes; second session | The top problem is gone |
| 6 | Iterate; add what is missing | v0.3: harm, advancement, downtime in minimum form; third session | Nothing was missing mid-session |
| 7 | GM tools | Complication lists, job generator, NPC and faction sheets, prep sheet | You can prepare in the time promised |
| 8 | Starting scenario | Ready-to-run one-shot with pre-made characters; timed run | Finishes inside the session length |
| 9 | Full draft; blind test out | Complete text in final order; examples of play; sent to a blind tester | The two-page test passes |
| 10 | Revise from blind test; edit | v0.9; rules edit and copy-edit | No unanswered question from the blind GM |
| 11 | Layout and art | Laid-out PDF; printer-friendly version; character sheet; licence and credits page | Any rule found in ten seconds |
| 12 | Proof and release | Proofread; store page; release; errata file started | A stranger downloads it |

Slippage is normal. Protect weeks 4 to 6 and week 9; they are the ones that
make the game work. If you fall behind, cut content, not testing.

---

## 13. Common mistakes and fixes

| Mistake | What it looks like | Fix |
| --- | --- | --- |
| Starting with the setting bible | Forty pages of history, no playable rule | Write the concept sheet and one situation; put setting into tables and NPCs |
| Starting with character creation | Ten classes, no idea what a session is | Build one situation and three pre-made characters first |
| No stated experience | Rules that work but serve nothing | Pillars, then cut what serves none |
| The whiff | "You miss. Next." | Failure changes the situation; add a cost band |
| Rewarding the wrong thing | Experience for killing in a game about talking | Reward the behaviour the pillars describe |
| One big subsystem | Combat is sixty pages, everything else six | Give page count in proportion to play time |
| Too many stats | Twelve attributes and thirty skills | Cut any number not rolled in the last two sessions |
| Rules that need the designer | "It works when I run it" | Blind playtest; turn your spoken explanations into text |
| Advice instead of procedure | "Be fair but challenging" | Numbered steps and pick-lists |
| Polishing before testing | A beautiful PDF of untested rules | No layout until the loop in step 7 is done |
| Changing everything at once | Cannot tell what helped | One or two changes per session; keep a log |
| Arguing with playtesters | Explaining why they are wrong | Write it down, thank them, decide later |
| Designing by request | Every suggestion added | Check against pillars; decline most |
| Scope creep | "And a magic system, and vehicles" | A "second edition" list; add nothing to version one |
| Planning phases that eat the session | An hour deciding how to open a door | Start at the first obstacle; use flashbacks |
| Scenario as a plot | The GM steers players back to the script | Situations, nodes, clocks |
| A single clue | Play stops when it is missed | Three routes to every necessary conclusion |
| No ending | One-shots that stop when time runs out | A timed template and an aftermath round |
| Borrowed text | Copying rules wording from another game | Paraphrase; use only licensed SRD text, with the notice |
| Unlicensed art or fonts | Images found by search | A rights spreadsheet; when in doubt, leave it out |
| Never releasing | Version 0.14 after three years | The stopping rules in 9.6; ship and issue errata |

---

## 14. Final checklist

**Design**
- [ ] Concept sentence written, with no "and also".
- [ ] Three or four pillars, each served by at least one rule.
- [ ] Players, GM or not, session length, one-shot or campaign all stated.
- [ ] The reward matches the behaviour the game is about.
- [ ] One core mechanic; failure always changes the situation.
- [ ] Clean-success, cost and failure odds known for a typical roll.
- [ ] Each character type has a moment to shine each session.

**Text**
- [ ] The two-page test passes.
- [ ] Player material comes before GM material.
- [ ] Every procedure is in numbered steps, with an example of play.
- [ ] Each game term means one thing, everywhere.
- [ ] Glossary, summary sheets and contents or index are present.
- [ ] Character sheet carries the core roll and the experience triggers.

**Running it**
- [ ] GM procedure for a turn of conversation.
- [ ] Complication lists for the commonest scene types.
- [ ] Name, job, NPC and location tables.
- [ ] Faction sheets and clocks.
- [ ] One-page prep sheet that fits the promised preparation time.
- [ ] Session-zero and safety-tools section, with the game's content stated.
- [ ] A starting scenario with pre-made characters, timed.

**Testing**
- [ ] Solo test done.
- [ ] At least three table tests with a change log.
- [ ] At least one test with strangers.
- [ ] At least one blind test, run without you.
- [ ] Character creation and session length match the cover.
- [ ] Two consecutive sessions with no new structural problem.

**Production**
- [ ] Four editing passes done; proofread after layout.
- [ ] Laid-out PDF with bookmarks, plus a printer-friendly version.
- [ ] Fillable and plain-text character sheets.
- [ ] Every font and image recorded with its licence.
- [ ] Engine licence re-read on the day; required notices and credits in place.
- [ ] No names, logos or text used beyond what the licence allows.

**Release**
- [ ] Store page with pitch, requirements, page count, content notes, preview.
- [ ] Price decided; community copies considered.
- [ ] Playtesters, editors, artists and source designers credited.
- [ ] Errata file started and a place for questions named.
- [ ] A date in the diary to run it for new people.
