# Applying check levels and strategy

File 08 says what check levels and strategy are. This file shows how to apply
them to an actual game: a repeatable procedure, a runnable audit tool, and a
worked pass over the sample job from file 05 with the real results, including
the problems it found.

Everything here was run. The tool is `tools/check_audit.py`; the data files
are in `docs/rpg/examples/`. The numbers in the tables are the tool's output.

---

## 1. The procedure in one page

Do these in order for every job, mission or chapter.

| Step | Do | Output |
| --- | --- | --- |
| 1 | **List every check** as data: where, which stat, which level, which Room, what failure does | A checks file |
| 2 | **Group checks into routes**, one per approach the mission supports | Route lists |
| 3 | **Audit the spread**: levels overall, checks per stat, per Room, per route | A report; fix anything lopsided |
| 4 | **Define test crews**: your intended party, a balanced party, and each specialist alone | Character records |
| 5 | **Simulate** every crew down every route, many times | A crew-by-route table |
| 6 | **Read the table** for the five failures in section 4 | A list of problems |
| 7 | **Change one thing at a time** and rerun | A tuned checks file |
| 8 | **Playtest with people** and compare with the simulation | What the numbers missed |

Steps 1 to 7 take an afternoon per mission once the tool exists. Step 8 is
where you find out whether the result is fun, which no simulation can tell you.

---

## 2. Writing checks as data

Each check is one record. This is the same record a video game would load.

```json
{
  "id": "invite_blag",
  "scene": "Getting onto the shoot",
  "room": "drawing_room",
  "stat": "front",
  "level": "hard",
  "speech": true,
  "critical": true,
  "on_wrong": "watched all day"
}
```

| Field | Meaning |
| --- | --- |
| `id` | Unique name |
| `scene` | Where it happens |
| `room` | Which Tongue the scene belongs to: `street`, `drawing_room`, `country` or `none` |
| `stat` | Which stat is rolled |
| `level` | Ladder level from file 08: `easy`, `medium`, `hard`, `very_hard`, `heroic` |
| `speech` | Whether it needs sustained talking (a Tongue of 1 is penalised) |
| `critical` | Whether the route cannot continue without it |
| `on_wrong` | What failure does. If you cannot fill this in, the check should not exist |

A **route** is an ordered list of check ids for one approach:

```json
"routes": {
  "blag":     ["pub_ask", "invite_blag", "lunch_read", "lunch_cover", "gunroom_lock", "wagon_talk", "yard_talk", "getaway_drive"],
  "creep":    ["pub_listen", "grounds_creep", "house_creep", "gunroom_lock", "wagon_shadow", "yard_slip", "getaway_foot"],
  "steam_in": ["pub_lean", "gate_force", "gunroom_force", "wagon_lean", "yard_fight", "getaway_drive"],
  "switch":   ["pub_ask", "replica_make", "invite_blag", "gunroom_swap", "lunch_cover", "yard_slip", "getaway_drive"]
}
```

The full first draft is `docs/rpg/examples/matched_pair_checks.json`: 21
checks, four routes, seven characters.

---

## 3. How levels become numbers in this system

The file 05 rules have no target numbers, so the ladder is applied through
position, effect and dice. The tool uses this table (from file 08, 1.11):

| Level | Position | Rolls needed | Dice change |
| --- | --- | --- | --- |
| Easy | Sweet | 1 | 0 |
| Medium | Dicey | 1 | 0 |
| Hard | Dicey | 2 (limited effect: one success is not enough) | 0 |
| Very hard | Desperate | 2 | 0 |
| Heroic | Desperate | 2 | −1 |

How bad a result is depends on position. The tool adds this up as a single
tuning number called **trouble**, standing for harm, heat, lost time and
collision-clock ticks together:

| Position | Goes wrong | At a cost | Clean |
| --- | --- | --- | --- |
| Sweet | 1 | 0 | 0 |
| Dicey | 2 | 1 | 0 |
| Desperate | 3 | 1 | 0 |

A job counts as **rough** when total trouble reaches 10. That threshold is a
design choice; change `ROUGH_AT` in the tool to suit your game.

Other rules the tool applies:

- **Who rolls:** the crew member with the biggest pool.
- **The Room:** −1 die if the roller's Tongue for that Room is 0, or is 1 and
  the check needs speech.
- **Help:** on a check that is hard or above, a crew of two or more adds 1 die.
- **Pushing:** if the pool is 1 or less and the position is not Sweet, the
  roller spends 2 Bottle for +1 die while they have it.

If your game uses target numbers instead, replace the `pool`, `roll` and
`odds` functions with the formula for your dice; the audit and simulation
structure stay the same.

---

## 4. What to look for

| Failure | Sign in the report | Usual fix |
| --- | --- | --- |
| **Dominant route** | One route has much lower trouble for most crews | Add its natural cost (heat, witnesses), raise its easy checks, or add an obstacle it handles badly |
| **Dead route** | One route is rough for every crew | Lower its hardest checks; cut a check; let preparation be safer than execution |
| **Trap stat** | A stat with fewer than two checks | Add checks that use it, or cut the stat |
| **Mandatory stat** | One stat appears on most routes | Give other stats a way through |
| **Flat ladder** | Nearly everything is one level | Force a spread; push optional content up |
| **Specialist cruise** | A specialist is under 10% rough on their own route | Add one check from outside their speciality |
| **Party irrelevance** | The intended party does no better than a random one | Check who is actually taking each check |
| **Resource never spent, or always exhausted** | Bottle spent near 0, or at the cap, on every route | Change the cost of pushing or the number of thin-pool checks |

---

## 5. First pass on the sample job

```
python tools/check_audit.py docs/rpg/examples/matched_pair_checks.json
```

**Spread**

| Level | Checks | Share |
| --- | --- | --- |
| Easy | 3 | 14% |
| Medium | 9 | 43% |
| Hard | 6 | 29% |
| Very hard | 3 | 14% |

| Stat | Checks | Finding |
| --- | --- | --- |
| Bottle | 1 | **Trap stat.** A stat with one use in the whole job |
| Nous | 2 | Thin, and both are easy or medium |
| Front | 4 | Fine |
| Graft | 4 | Fine |
| Legs | 5 | Fine |
| Muscle | 5 | Two of the five are easy |

| Route | Checks | Hard or above | Leans on |
| --- | --- | --- | --- |
| Blag | 8 | 4 | Front (4 of 8) |
| Creep | 7 | 2 | Legs (5 of 7) |
| Steam-in | 6 | 1 | Muscle (5 of 6) |
| Switch | 7 | 5 | Graft (3 of 7) |

**Simulation** (20,000 runs per cell; "rough" is the share of runs that
reached 10 trouble)

| Crew | Blag | Creep | Steam-in | Switch |
| --- | --- | --- | --- | --- |
| Sample crew (Denny, Minty, Col) | 35% | 22% | **7%** | 64% |
| Balanced crew (talker, sneak, muscle) | 51% | 2% | **0%** | 57% |
| Talker alone | 92% | 67% | 66% | 100% |
| Sneak alone | 100% | 5% | 59% | 100% |
| Muscle alone | 100% | 96% | 2% | 100% |
| Generalist alone | 100% | 92% | 16% | 100% |

**What this shows**

1. **Steam-in is a dominant route.** It is the safest route for five of the
   six crews, including the sample crew, whose best Muscle is 1. It has the
   fewest checks, two of them easy, and nothing in the data charges it for
   being loud. Violence is the best answer to a caper: the opposite of the
   design's pillars.
2. **Switch is a dead route.** Five of its seven checks are hard or above and
   each of those needs two rolls. Even the sample crew fails it two times in
   three.
3. **Blag is too costly for a talker.** The specialist it is built for goes
   rough 92% of the time alone.
4. **Bottle is a trap stat** with a single check.
5. **Working alone is hopeless** off your own route. That is intended for a
   crew game, but it means a solo video-game mode would need its own tuning.

---

## 6. Second pass: the changes

One reason for each change. The tuned file is
`docs/rpg/examples/matched_pair_checks_tuned.json`.

| Change | Why |
| --- | --- |
| Gate and gun-room forcing: easy to medium | Breaking in should not be the safe option |
| Steam-in gains two checks: keeping the staff quiet (Bottle, hard) and holding nerve in the yard (Bottle, medium) | Charges the loud route for witnesses; gives Bottle a use |
| Routes carry a heat cost: blag +1, creep +1, steam-in +4, switch 0 | The cost of force arrives after the job, where a per-check number cannot show it |
| Making the replica: hard to medium | Preparation in safety should be easier than execution under pressure |
| The gun-room swap: very hard to hard | Still the crux of the route, no longer a wall |
| Talking down the yard: very hard to hard | The talker's finale should be possible |
| Switch drops the lunch and second pub scene, gains a haggle with the fence (Nous) and reading the beaters (Nous) | Shorter; uses Nous, which was thin |
| Creep gains the nerve check in the yard | One check outside the sneak's speciality |

**Spread after**

| Stat | Before | After |
| --- | --- | --- |
| Bottle | 1 | 3 |
| Nous | 2 | 4 |
| Front | 4 | 4 |
| Graft | 4 | 4 |
| Legs | 5 | 5 |
| Muscle | 5 | 5 |

**Simulation after** (share of runs that went rough, and heat taken)

| Crew | Blag (heat +1) | Creep (heat +1) | Steam-in (heat +4) | Switch (heat 0) |
| --- | --- | --- | --- | --- |
| Sample crew | 33% | 37% | 49% | 31% |
| Balanced crew | 48% | 5% | 19% | 27% |
| Talker alone | 90% | 84% | 100% | 87% |
| Sneak alone | 100% | 13% | 100% | 79% |
| Muscle alone | 100% | 98% | 39% | 100% |
| Generalist alone | 100% | 96% | 91% | 94% |

**What improved**

- For the sample crew the four routes now sit between 31% and 49%. There is a
  real choice, and the loud route is the worst of the four before its heat.
- Switch went from 64% to 31% rough for the sample crew: a live option that
  also leaves no heat.
- Steam-in is no longer safest for anyone but the muscle, and costs four heat.
- Every stat has at least three checks.

**What is still wrong**

- **Creep is too safe for any crew with a strong sneak** (5% for the balanced
  crew, 13% for the sneak alone). The next change would be a check on the
  creep route that needs talking, such as being found by a child or a dog
  walker.
- **Blag is still harsh for a lone talker** (90%). Four hard checks at two
  rolls each is a lot of exposure for one person. Either the hard-means-two-
  rolls rule is too severe, or the talker's route needs one hard check fewer.
- **The ladder is now flat**: 60% medium, one easy check, one very hard, no
  heroic. Tuning for balance squeezed the spread. Optional heroic checks with
  outsized rewards would restore it without touching the routes.
- **Generalists fail everywhere alone.** Acceptable in a crew game; a problem
  if a single-character mode is planned.

These are left unfixed on purpose: tuning is repeated passes, and each pass
should end with a list like this one.

---

## 7. A rule problem the audit exposed

The table of who takes each check showed something the totals hid.

| Check | Room | Taken by | Their Tongue | Why |
| --- | --- | --- | --- | --- |
| Asking around in the village pub | Country | Minty | Country 0 | Front 3 minus 1 still beats everyone |
| Talking the lads round in the beaters' wagon | Country | Minty | Country 0 | Same |

Col is the crew's countryman, with Country 3 and Front 0. Under the rules as
written in file 05 he is **never** the right person to talk in a Country
room, because a Tongue of 3 adds effect, not dice, and his Front is 0. The
aristocrat does all the talking to farmers, at a penalty, and still does it
better. That contradicts the pillar "talk is a weapon".

Options, in order of how much they change:

| Fix | Effect |
| --- | --- |
| A Tongue of 3 gives +1 die in its own Room, as well as the effect bonus | Col rolls 1 die, still loses to Minty's 2. Not enough alone |
| In your native Room (Tongue 2 or more) you may roll the Tongue rating in place of Front for plain talk | Col rolls 3 dice in the pub. Natives are the best talkers at home; Front still matters for lies and performance |
| Raise the outsider penalty to −2 dice at Tongue 0 | Minty drops to 1 die in the pub. Outsiders are reliably bad; natives with no Front are still bad |

The second is the cleanest: it makes the three Tongues real skills and gives
every crew a reason to bring someone from each world. It has not been applied
to file 05 or to the tool; it is a decision for the designer.

This is the main reason to run an audit. The dominant route could have been
guessed. A core rule that does the opposite of its purpose could not.

---

## 8. Applying the strategy layer

The same data answers the strategy questions from file 08, Part 2.

| Question | How to check it | Sample job, after tuning |
| --- | --- | --- |
| **Are several approaches viable?** | Compare a crew's row across routes; viable means within about 20 points of the best | Sample crew: all four within 18 points |
| **Does each approach have a cost?** | Each route should lose on something: trouble, heat, Bottle or length | Blag: most rolls. Creep: thin pools for a crew with no sneak. Steam-in: heat +4 and the most Bottle. Switch: needs preparation |
| **Does party choice matter?** | Compare crews on one route | Yes: on creep, 37% for the sample crew against 5% for the balanced crew |
| **Does build matter?** | Compare specialists on and off their route | Strongly: 13% against 79% to 100% for the sneak |
| **Is a resource under pressure?** | Bottle spent per route | Sample crew spends 4 to 10 of 24; balanced crew 2 to 4. Too little pressure on a balanced crew |
| **Is there a dominant strategy?** | One route best for most crews | Not after tuning, though creep is close for crews with a sneak |
| **Is there a trap option?** | A stat with few checks; a route nobody survives | None after tuning |

**Turning the table into player-facing strategy.** In a video game, the same
numbers become the planning screen:

| Planning screen element | Source |
| --- | --- |
| Risk rating per approach for the chosen crew | The rough percentage, shown as a word (Steady, Risky, Reckless) |
| "Leans on" hint per approach | The route's main stat |
| Expected heat | The route's heat cost |
| Who is suited | The crew member who would take most checks on that route |
| Weak point | The check with the worst odds on the route |
| What preparation would help | The checks where a flashback or a favour would add a die |

Do not show the simulation's numbers to the player directly. Show enough to
plan with, and leave the weak point for scouting to reveal.

---

## 9. Using the tool on your own missions

```
python tools/check_audit.py path/to/job.json
python tools/check_audit.py path/to/job.json --runs 50000 --seed 7
```

The job file needs five things: `characters` (stats and tongues), `crews`
(lists of character ids), `checks`, `routes`, and optionally `route_heat`.
Copy `docs/rpg/examples/matched_pair_checks.json` and edit it.

The report has four blocks:

| Block | Use |
| --- | --- |
| Level spread | Is the ladder used? |
| Checks per stat, per Room, per route | Trap stats, missing Rooms, lopsided routes |
| Who takes each check | Whether the intended character is actually the one rolling |
| Simulation | Crew by route: average wrong, cost and clean results, trouble, rough rate, Bottle spent, heat |

**Limits of the tool**

- It plays one fixed policy: best pool rolls, help on hard checks, push when
  thin. Real players are cleverer and stupider.
- It does not model flashbacks, debts, effect levels, harm to a specific
  character, or switching route mid-job.
- "Trouble" and the rough threshold are invented tuning numbers. They rank
  routes against each other; they do not predict how a session feels.
- It follows the rules of file 05. A different dice system needs the three
  dice functions replaced.

---

## 10. Checklist for each mission

- [ ] Every check is in the data file with a level and a failure result.
- [ ] Every approach the mission claims to support has a route.
- [ ] No stat has fewer than two checks; no stat is on every route.
- [ ] Each Room that matters has at least two checks.
- [ ] The intended crew's routes are within about 20 points of each other.
- [ ] Each route has a visible cost the others do not.
- [ ] A specialist is between roughly 10% and 40% rough on their own route.
- [ ] The crew member meant to shine in a scene is the one the tool picks.
- [ ] A carried resource is spent, but not exhausted, on most routes.
- [ ] The list of what is still wrong has been written down.
- [ ] The tuned version has been played by people.
