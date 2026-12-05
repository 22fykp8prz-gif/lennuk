# Worked example: a London crime-caper RPG

A complete small design that applies files 01 to 04 to one game, so the
abstract mechanics can be seen fitting together. It is a starting skeleton to
change, not a finished game, and it has not been playtested.

**How to read it for a video game.** The rules are written the way you would
play them on paper, because a paper prototype is the cheapest way to find out
whether a video-game RPG's systems are fun before any code exists. Sections 4
to 10 are the systems; section 14 maps each one to its digital form with a
data sketch and code; section 15 is the order to build in. File 07 has the
implementation detail for each system.

Working title: **A Bit of Business**. Everything here is original: the
characters, places and jobs are invented. The film characters in
`data/guy_ritchie_characters.json` belong to their owners; use that data to
study archetypes, then build your own people (see section 12).

The rules chassis is in the family of dice-pool, take-the-highest crime games
popularised by *Blades in the Dark*, whose system reference is openly licensed
(verify the current licence text before publishing anything based on it). The
register, debt and collision rules below are additions for this setting.

---

## 1. The pitch

Small-time operators in present-day London get one job that is slightly too
big for them. So do two other crews. All three are after the same thing, none
of them knows about the others, and the thing is currently in a country house
whose owner cannot afford to keep it.

Players are one crew. The game is about talking your way in, the plan going
wrong, and what you owe afterwards.

## 2. Pillars

Every rule should serve at least one of these. If a rule serves none, cut it.

| Pillar | What it means at the table | Rules that carry it |
| --- | --- | --- |
| **The plan never survives** | Planning is short; improvising is the game | Flashbacks, success-at-a-cost, the collision clock |
| **Talk is a weapon** | How you speak decides which doors open | The three Tongues, the Room, slips |
| **Everyone owes someone** | No job is free; favours come back | The ledger of debts, Respect, Heat |
| **Three worlds collide** | Street, establishment and countryside each have their own rules, and comedy lives where they meet | Rooms, Respect tracks, fish-out-of-water bonus |
| **It's funny until it isn't** | Banter and farce, with real consequences underneath | Harm levels, bottling it, debts called in |

## 3. The loop

| Scale | What happens | Takes |
| --- | --- | --- |
| **Moment** | Say what you do, roll if it is risky, take the result and its cost | Seconds |
| **Scene** | One location, one aim: get in, get it, get out, get away with it | 10 to 20 minutes |
| **Job** | Hook, approach, the job itself, the collision, the getaway | One session |
| **Fallout** | Count the money, the Heat, the debts and who is upset | 15 minutes |
| **Downtime** | Lie low, pay people, patch up, set up the next thing | 15 minutes |
| **Campaign** | Six to ten jobs; the crew climbs, or owes too much to too many | Weeks |

---

## 4. Characters

### 4.1 Six stats

Each rated 0 to 4. A starting character has 7 points, none above 3.

| Stat | Covers | Typical use |
| --- | --- | --- |
| **Bottle** | Nerve under pressure | Holding a stare, not running, lying to police |
| **Front** | Bluff, charm, presence | Selling a story, walking in as if you belong |
| **Nous** | Wits, noticing, planning | Spotting the tail, reading a room, knowing who to ask |
| **Graft** | Skilled work with hands and tools | Locks, engines, driving, forging, cooking the books |
| **Muscle** | Violence and physical effort | Fights, doors, carrying the safe |
| **Legs** | Speed, stealth, getting away | Running, hiding, climbing, tailing |

### 4.2 Three Tongues

Each rated 0 to 3. A starting character has 3 points. These measure how well
you pass in each social world. The dialect reference in `docs/dialect/` is the
source for how each sounds.

| Tongue | Passes among | Reference |
| --- | --- | --- |
| **Street** | Firms, markets, pubs, estates, the young | `docs/dialect/01` to `03` |
| **Drawing Room** | Aristocrats, officers, Whitehall, the City, lawyers | `docs/dialect/04` |
| **Country** | Farmers, keepers, village pubs, the hunt | `docs/dialect/05` |

| Rating | Meaning |
| --- | --- |
| 0 | You are obviously not from here and it counts against you |
| 1 | You can get by if you keep it short |
| 2 | Native. Nobody notices how you talk |
| 3 | You can perform it: do the voices, set the tone of the room, spot a fake |

### 4.3 Playbooks

A playbook is a ready-made role with a starting spread and one special trick.
Ten are sketched here; a first version needs only four or five.

| Playbook | Role | Strong in | Trick |
| --- | --- | --- | --- |
| **The Face** | Talker, front man | Front, Street | *Patter*: once a job, turn a failed Front roll into a success-at-a-cost by keeping talking |
| **The Fixer** | Knows everyone | Nous, any two Tongues | *I know a man*: once a job, name a contact who can supply one thing; add a debt |
| **The Muscle** | Enforcer | Muscle, Bottle | *A quiet word*: a threat delivered politely counts as one level more effective |
| **The Wheels** | Driver, mechanic | Graft, Legs | *Had it serviced*: one free flashback per job about the vehicle |
| **The Brief** | Bent solicitor | Nous, Drawing Room | *My client has no comment*: once a job, cancel 2 Heat as it is gained |
| **The Toff** | Skint aristocrat | Front, Drawing Room | *One of us*: establishment doors open without a roll; the crew's Street Respect cannot rise above yours |
| **The Keeper** | Poacher, gamekeeper, farm hand | Legs, Country | *Knows the ground*: outdoors at night, the crew's position is one step safer |
| **The Trader** | Market stall, fence | Graft, Street | *Price for everything*: can turn any object into Wedge in one scene, at a loss |
| **The Kid** | Young, fast, online | Legs, Street | *On it*: phones, cameras and mopeds; one free flashback per job about information |
| **The Old Hand** | Retired, pulled back in | Bottle, Nous | *Seen it before*: once a job, ask the GM "what is about to go wrong?" and get a straight answer |

### 4.4 Finishing a character

| Step | Choose |
| --- | --- |
| Name and nickname | Use the patterns in `docs/dialect/03`, section 2 |
| Look | Three details |
| Trade | The legitimate or semi-legitimate thing you do. Gives +1 die when directly relevant |
| Someone you owe | One name, one reason. Goes on the ledger |
| Someone who owes you | One name, one reason |
| Your Tell | What you do when rattled (talk too much, go quiet, get formal, laugh) |
| Line you won't cross | One thing. Crossing it costs 2 Bottle |
| Voice sheet | Fill in the sheet from `docs/dialect/06`, section 5.1 |

---

## 5. Rolling dice

### 5.1 The roll

Roll only when the outcome is uncertain **and** failure would be interesting.

1. Say what you do and which stat it uses. The GM can suggest another.
2. Build a pool of six-sided dice: the stat rating, **+1** if your Trade
   applies, **+1** if someone helps (they share the consequences), **+1** if
   you push (spend 2 Bottle).
3. Roll and read the single highest die.

| Highest die | Result |
| --- | --- |
| **6** | You do it cleanly |
| **4 or 5** | You do it, at a cost: a complication, lost time, Heat, harm, a debt, or reduced effect |
| **1 to 3** | It goes wrong. Things get worse; the GM says how |
| **Two or more 6s** | You do it with style: extra effect, or an advantage for later |

With zero dice, roll two and read the **lower**.

### 5.2 The odds

| Dice | Goes wrong (1 to 3) | At a cost (4 to 5) | Clean (6) |
| --- | --- | --- | --- |
| 0 (two dice, take lower) | 75% | 22% | 3% |
| 1 | 50% | 33% | 17% |
| 2 | 25% | 44% | 31% |
| 3 | 13% | 45% | 42% |
| 4 | 6% | 42% | 52% |
| 5 | 3% | 37% | 60% |

The shape is the point. With two or three dice, the usual case, the most
likely result is success with a cost. That is what keeps a caper moving:
you get what you wanted and a new problem.

### 5.3 Position and effect

Before the roll, the GM states two things.

| Position | Meaning | If it goes wrong |
| --- | --- | --- |
| **Sweet** | You have the upper hand | A minor setback; you can try another way |
| **Dicey** | Could go either way (the default) | Real trouble: harm, Heat, a lost chance |
| **Desperate** | You are out on a limb | Serious harm, capture, or the job blown. Mark 1 experience for trying |

| Effect | Meaning |
| --- | --- |
| **Limited** | You get part of it |
| **Standard** | You get what you were after |
| **Great** | You get more than you hoped |

Players can trade one for the other: take a worse position for better effect,
or play safe for less.

---

## 6. What you can run out of

### 6.1 Bottle (nerve)

A track from 0 to 8. This is the meta-currency of the game.

| Spend | To |
| --- | --- |
| 2 | Push yourself: +1 die, or +1 effect |
| 1 to 3 | Resist a consequence: the GM reduces or cancels it; you pay the amount the dice say (6 minus your highest die on a roll of the relevant stat) |
| 0 to 2 | Call a flashback (section 7) |
| 1 | Switch Tongue for a scene (section 8) |

When the track fills, **you bottle it**: you leave the scene in the way your
Tell suggests, and you gain a permanent **Wobble** (a lasting nervous habit,
such as "won't go in lifts" or "can't lie to women"). Four Wobbles and the
character retires.

Bottle comes back in downtime by indulging a **Comfort**: mum's cooking, the
dogs, the gym, a drink, church. Over-indulging causes its own trouble.

### 6.2 Harm

| Level | Called | Effect |
| --- | --- | --- |
| 1 | **A slap** | Cosmetic. −1 effect on one kind of action |
| 2 | **A hiding** | −1 die until treated |
| 3 | **Hospital** | Out of action without help; needs downtime |
| 4 | **Brown bread** | Dead. Rare, and always a player's choice to risk |

### 6.3 Crew resources

| Resource | Scale | What it does |
| --- | --- | --- |
| **Wedge** | 0 to 4 per person, plus a crew Stash | Abstract money. Spend 1 for a normal expense, 2 for a serious one. Level 0 means borrowing |
| **Heat** | 0 to 9 | Police and press attention. At 3, uniforms ask questions; at 6, a named detective; at 9, a raid, and Heat resets with a lasting problem |
| **Respect** | −3 to +3 in each of three worlds: Street, Establishment, Country | Sets the starting position of social scenes there, and who will deal with you |
| **The Ledger** | A list | Who you owe, who owes you, and for what |

### 6.4 The Ledger

Debts are the engine of the campaign.

- Taking a favour, a loan, a tool or a tip-off writes a **debt** in the ledger.
- Once per job, the GM may **call in** one debt as a complication: the
  creditor turns up, wants something, or has sold the debt to someone worse.
- Refusing a called debt drops Respect by 1 in that creditor's world.
- A debt **owed to you** can be spent like a flashback: "He owes me, so he
  left the gate open."
- Debts can be **sold, inherited and consolidated**. The worst thing that can
  happen to a crew is that one person ends up holding all its paper.

---

## 7. Planning and flashbacks

Planning at the table is kept to two questions.

1. **What's the approach?** Pick one: *the blag* (talk your way in), *the
   creep* (stealth), *the steam-in* (force), *the switch* (deception and
   substitution), *the inside man*, *the long game* (a con over days).
2. **What's the one detail?** The door, the driver, the uniform, the distraction.

Then cut straight to the first obstacle. Anything else the crew "would have
prepared" is established later by **flashback**:

| Cost in Bottle | The flashback is |
| --- | --- |
| 0 | Something any sensible crew would have done |
| 1 | Clever, or needing a bit of luck |
| 2 | Elaborate, or needing somebody else to have cooperated |

The flashback is played as a short scene and may need its own roll. It cannot
undo what has already been shown, only reveal what was arranged.

---

## 8. Talk is a weapon: the Room

Every social scene takes place in a **Room** that belongs to one Tongue: a
market caff is Street, a club in St James's is Drawing Room, a beaters' wagon
is Country. Mixed rooms take the Tongue of whoever holds power in them.

| Your Tongue for this Room | Effect on social rolls |
| --- | --- |
| 0 | −1 die. You are marked as an outsider the moment you speak |
| 1 | No penalty if you say little. Speeches and lies take −1 die |
| 2 | Normal |
| 3 | +1 effect. You may also ask the GM whether anyone else in the room is faking |

**Switching.** If you have at least 1 in a Tongue you can spend 1 Bottle to
play it at one rating higher for the scene. That is an act, and it can fail.

**Slips.** On a result of 1 to 3 while performing a Tongue that is not your
strongest, your accent slips. Someone in the room now knows where you are
really from. The GM decides who, and when they use it.

**Fish out of water.** Not belonging can be a tool. If you play your
difference openly (the Cockney being blunt at a shooting lunch, the peer being
vague in a lock-up), take one step worse position and one step better effect.
People underestimate you, or are charmed, or are too startled to object.

**Reading a voice.** With Nous and a matching Tongue of 2 or more, a player can
ask one question about an NPC from how they talk: where they grew up, whether
they went to the school they claim, whether the accent is put on.

**At the table.** Players are not required to do accents. They say which
Tongue they are using and give the gist. The dialect files are there for the
GM's NPCs and for anyone who wants to perform.

---

## 9. Three crews, one object

This is the rule that makes the game a caper and not just a heist.

### 9.1 Setup

Each job has an **Object**: something small, valuable and awkward. At least
three parties want it.

| Party | Example |
| --- | --- |
| The players' crew | Hired to collect it |
| A rival crew | Hired by someone else, or stealing it for themselves |
| The owner's side | Wants it insured, hidden, sold or back |
| A wild card | Someone who has it by accident and does not know what it is |

The GM writes each party one line: *who, what they want it for, what they will
do next if nobody stops them*.

### 9.2 Meanwhile

After every second scene, the GM cuts away for thirty seconds and narrates
what one other party has just done, in the voice of a storyteller in a pub.
The players hear it; their characters do not. Each cutaway ticks the
collision clock.

### 9.3 The collision clock

A six-segment clock. It ticks on each *Meanwhile*, on any result of 1 to 3
during the job, and whenever the Object changes hands.

| Segments | State |
| --- | --- |
| 1 to 2 | Near misses. Parties pass in a corridor, share a car park, use the same fence |
| 3 to 4 | Crossed wires. Someone has the wrong bag, the wrong address, the wrong man |
| 5 | Everyone knows there is someone else |
| 6 | **Collision.** All parties are in the same place with the Object. Run it as one big scene |

### 9.4 The collision scene

- Everyone arrives with a different idea of what is going on.
- Each player gets **one free flashback**.
- The Object changes hands at least twice.
- It ends when one party leaves with the Object, or the Object is destroyed,
  or the police arrive.

### 9.5 The telling

At the end of the session, one player narrates in thirty seconds how the crew
will tell this story in the pub in a year. If the table laughs, everyone
recovers 1 Bottle. This costs nothing and reliably produces the right tone.

---

## 10. After the job

**Fallout.** In order:

1. **Payout.** Wedge for the job, minus cuts and expenses.
2. **Heat.** +1 for a quiet job, +2 if noticed, +3 if violent, +4 if someone
   important was embarrassed.
3. **Respect.** Up or down by 1 in each world the job touched.
4. **Ledger.** Write in every favour taken and every promise made.
5. **Loose ends.** The GM names one thing left behind: a witness, a phone, a
   dog, a grudge.

**Downtime.** Each character takes two actions:

| Action | Effect |
| --- | --- |
| Lie low | −1 Heat |
| Pay someone | Clear a debt with Wedge or a favour |
| Patch up | Reduce harm by one level |
| Comfort | Recover Bottle |
| Graft | Earn 1 Wedge at your Trade |
| Put the word out | Gather information for the next job |
| Mend fences | +1 Respect in one world, with a roll |
| Train | Mark experience toward a stat |

**Advancement.** Mark 1 experience when you: roll from a Desperate position;
get into trouble because of your Tell or your debt; make the table laugh in
character; cross into a world where your Tongue is 0 and get what you came
for. Eight marks buys +1 to a stat or Tongue.

---

## 11. A sample job

**"A Matched Pair."**

| | |
| --- | --- |
| **The Object** | A matched pair of 1920s sidelock shotguns by the (invented) London maker Wetherby & Crane, in a leather case. Worth six figures together, almost nothing apart |
| **Where** | Harcombe Park, a damp Cotswold manor near the (invented) village of Upper Slatterby |
| **The owner** | Lord Harcombe, 68, who has pledged the guns as security to two different lenders |
| **The players' hook** | An East End lender wants his security collected, quietly, before Saturday's shoot |

| Party | Wants | Will do next |
| --- | --- | --- |
| Players' crew | To collect the guns for the lender | Whatever they plan |
| A rival firm from south London | The same guns, for the *other* lender | Arrive as caterers for the shoot lunch |
| A weekender collector | To buy them privately and cheaply | Has bribed the estate manager to "lose" one gun |
| Two village lads | Nothing; they took one gun from the gun room on Thursday for lamping rabbits | Try to put it back before anyone notices |

**Scenes, in likely order**

| Scene | Room | Obstacle | Likely rolls |
| --- | --- | --- | --- |
| The village pub the night before | Country | Finding out who works at the house without being remembered | Nous, Front; Country Tongue |
| Getting onto the shoot | Drawing Room or Country | As guests, beaters, or staff | Front; flashback for kit and invitations |
| The gun room | None | Locked cabinet; one gun is missing | Graft; then Nous |
| The shoot lunch | Drawing Room | The caterers are not caterers | Bottle, Front; reading voices |
| The beaters' wagon | Country | The lads know where the other gun is and are terrified | Front, Muscle; Country Tongue |
| The collision | Mixed | Stable yard, in the rain, with the hunt's hounds loose | Everything |
| The getaway | None | One road out, and a tractor | Graft, Legs |

**Complications to hand**

- The lender's nephew has been sent along "to learn the business".
- The estate manager recognises one of the crew from a previous job.
- Lord Harcombe is entirely aware of everything and is hoping that somebody,
  anybody, steals the guns so he can claim on the insurance.
- A debt from a player's ledger is a gun on the shoot.

**Ways it can end**

| Ending | Fallout |
| --- | --- |
| Crew leaves with both guns | Full payout; Country Respect −1; the collector becomes a recurring enemy |
| Crew leaves with one gun | Half payout and a debt to the lender; next job is finding the other |
| The guns are destroyed or separated | No payout; Lord Harcombe is delighted; Establishment Respect +1 |
| The police arrive | Heat +4; everyone needs a brief |

---

## 12. Sample characters

All invented.

### Denny "Receipts" Okafor, the Fixer

| | |
| --- | --- |
| Age, from | 44, Leyton |
| Stats | Bottle 1, Front 2, Nous 3, Graft 1, Muscle 0, Legs 0 |
| Tongues | Street 2, Drawing Room 1, Country 0 |
| Trade | Runs a minicab office |
| Owes | His sister-in-law, for the deposit on the office |
| Is owed by | A customs officer at Tilbury |
| Tell | Starts listing figures |
| Won't | Involve his drivers |
| Voice | Estuary, density 2. Tag: "...as it goes." Never swears on the phone |

> "Right, so that's forty for the van, as it goes, sixty for the lad, and
> whatever Terry's had out the petty cash, which I'm not even asking. So when
> you say it's a nice earner, I'm saying: for who?"

### The Hon. Araminta "Minty" Vane-Tarrant, the Toff

| | |
| --- | --- |
| Age, from | 31, a rectory in Gloucestershire and a series of schools |
| Stats | Bottle 2, Front 3, Nous 1, Graft 0, Muscle 0, Legs 1 |
| Tongues | Street 0, Drawing Room 3, Country 0 |
| Trade | "Events" |
| Owes | A bookmaker, considerably |
| Is owed by | Half of Fulham, socially |
| Tell | Becomes extremely polite |
| Won't | Admit she needs the money |
| Voice | Contemporary RP with Sloane vocabulary, density 3. Tag: "...which is fine." |

> "No, it's fine, it's completely fine. I'll simply ring Tolly, he was at
> school with the son, and we'll be asked to lunch. You'll need a tie. Not that
> tie."

### Col Yarrow, the Keeper

| | |
| --- | --- |
| Age, from | 57, a tied cottage outside the village |
| Stats | Bottle 2, Front 0, Nous 2, Graft 1, Muscle 1, Legs 1 |
| Tongues | Street 0, Drawing Room 0, Country 3 |
| Trade | Under-keeper, until the estate let him go |
| Owes | The pub, a slate going back to spring |
| Is owed by | Every farmer whose foxes he has dealt with |
| Tell | Stops talking and looks at the sky |
| Won't | Harm a dog |
| Voice | Cotswold rural, density 3. Tag: "...I reckon." Uses trade words, few others |

> "You'll not go in by the drive. There's a camera on the lodge, I put 'un up
> meself. Come up through the Twelve Acre, keep agen the hedge, and mind the
> ram. He ent friendly."

---

## 13. A minute of play

> **GM:** The gun room. Oak cabinet, old lock, and a much newer alarm sensor on
> the door you've just come through. It hasn't gone off.
>
> **Denny's player:** Because Col sorted it Thursday. Flashback?
>
> **GM:** He doesn't work here any more. That's a clever one. One Bottle.
>
> **Col's player:** I never gave the keys back. Nobody asked.
>
> **GM:** Lovely. Roll Nous to have remembered the code.
>
> **Col's player:** Two dice... four.
>
> **GM:** It worked, at a cost. The panel logged your old staff number. That's
> a loose end for later. Cabinet's open. There is one gun in it.
>
> **Minty's player:** One.
>
> **GM:** One. And through the window, you can see the caterers' van, and the
> caterers aren't unloading any food. *Meanwhile...*

---

## 14. Building it as a video game

The same design maps onto a small digital game. File 04 covers the build
process; this is how the pieces translate.

| Tabletop rule | Digital form |
| --- | --- |
| Stats and Tongues | Numeric fields on a character record |
| The roll | A function returning *fail / cost / clean / style*; show the odds before the player commits |
| Position and effect | Shown on each choice as a risk icon and a reward icon |
| Bottle | A visible meter; spending it is a button on any check |
| Flashbacks | A "We planned for this" option that appears on obstacles, opening a short playable cutback |
| The Room | A tag on each scene; dialogue options are labelled with the Tongue they use and greyed or penalised by rating |
| Slips | A flag set on an NPC ("knows where you're from") that unlocks later dialogue |
| Ledger | A journal screen; debts are data objects with creditor, size and a trigger |
| Heat and Respect | Global variables that gate scenes and change prices |
| Meanwhile | Short non-interactive cutaways between scenes |
| Collision clock | A hidden counter; show it as a visual motif (a clock, a kettle, a queue) |
| The telling | An end-of-job summary narrated in voice-over, assembled from flags |

**Smallest version worth building**

| | |
| --- | --- |
| Form | Text-first, choice-based, with portraits. A narrative scripting tool plus a thin stats layer |
| Content | One job (section 11), three playable characters, about 15 scenes, 15,000 to 25,000 words |
| Systems | The roll, Bottle, flashbacks, Tongues and Rooms, a ledger with two debts, three endings |
| Left out | Combat as a separate mode, inventory, open world, levelling |
| Proves | Whether register as a mechanic is fun, and whether the collision structure works |

**Data sketch**

```json
{
  "id": "denny_okafor",
  "name": "Denny Okafor",
  "nickname": "Receipts",
  "playbook": "fixer",
  "stats": {"bottle": 1, "front": 2, "nous": 3, "graft": 1, "muscle": 0, "legs": 0},
  "tongues": {"street": 2, "drawing_room": 1, "country": 0},
  "trade": "minicab office",
  "tell": "lists figures",
  "wont": "involve his drivers",
  "voice": {"variety": "estuary", "density": 2, "tag": "as it goes"},
  "ledger": [
    {"direction": "owes", "who": "sister_in_law", "for": "office deposit", "size": 2},
    {"direction": "owed", "who": "customs_officer", "for": "a blind eye", "size": 1}
  ]
}
```

```python
import random

def check(dice: int) -> str:
    """Roll a pool of d6 and read the highest. Zero dice: roll two, take the lower."""
    if dice <= 0:
        top = min(random.randint(1, 6), random.randint(1, 6))
        sixes = 0
    else:
        rolls = [random.randint(1, 6) for _ in range(dice)]
        top, sixes = max(rolls), rolls.count(6)
    if sixes >= 2:
        return "style"
    if top == 6:
        return "clean"
    if top >= 4:
        return "cost"
    return "wrong"

def social_pool(character: dict, stat: str, room: str, speech: bool) -> tuple[int, int]:
    """Return (dice, effect bonus) for a social action in a Room."""
    dice = character["stats"][stat]
    tongue = character["tongues"][room]
    effect = 0
    if tongue == 0 or (tongue == 1 and speech):
        dice -= 1
    elif tongue == 3:
        effect += 1
    return dice, effect
```

---

## 15. Build order

Do these in order. Stop and playtest after each.

| Step | Produce | Time |
| --- | --- | --- |
| 1 | One page: pitch, pillars, the roll, the six stats | An evening |
| 2 | Four playbooks and a one-page character sheet | A weekend |
| 3 | The sample job, written as scenes and parties, not a plot | A weekend |
| 4 | Solo test: run two characters through three scenes, rolling everything | An evening |
| 5 | Table test with three or four players. Watch for where they stop having fun | One session |
| 6 | Fix the roll, the Bottle economy and the Room rule before adding anything | A week |
| 7 | Add the ledger and the collision clock; test again | Two sessions |
| 8 | Add downtime and advancement; run three linked jobs | Three sessions |
| 9 | Only then: more playbooks, more jobs, layout, or a digital prototype | Open |

**Questions the first playtests must answer**

1. Do two or three dice feel right, or do players fail too often to enjoy it?
2. Does Bottle run out at a dramatic moment, or never, or immediately?
3. Do players use the Tongues, or ignore them? Is the wrong-Room penalty fun or
   just a tax?
4. Does *Meanwhile* build anticipation, or does it feel like the GM playing
   alone?
5. Does the collision scene arrive at the right time in a three-hour session?
6. Are debts called in often enough to matter and rarely enough to bear?

---

## 16. Using the scraped character data

`data/guy_ritchie_characters.json` is useful as a study of how ensemble crime
stories are cast. It should not be used as the game's cast.

| Use it for | How |
| --- | --- |
| Archetype coverage | Tag each character with a playbook from section 4.3 and see which roles a caper needs and in what proportion |
| Naming patterns | Read the `nicknames` field against `docs/dialect/03`, section 2 |
| Party structure | For each film, group characters into crews and note how many parties converge and on what |
| Minor-role texture | The `hints` for bit parts (bouncer, auctioneer, security guard) show what small roles a setting needs |
| Voice calibration | Use `quotes` to hear rhythm, then write original lines with the dialect reference |

| Do not | Why |
| --- | --- |
| Put the film characters, names or plots in a game you distribute | They are someone else's property |
| Copy quoted dialogue into your script | Same reason |
| Treat `description` text as your own writing | It is scraped from Wikipedia and Rotten Tomatoes |

Build original people from the archetypes instead, as in section 12.
