# Building a computer RPG

How to take an RPG from an idea to a released video game: choosing a scope you
can finish, the systems to build and how they fit together, the content
pipeline, the production phases, testing, and release.

Core rules design is in file 01, story and world design in file 02, tabletop
construction in file 03, and a worked crime-caper example in file 05. This file
is about software and production. Examples are invented and themed to an
original London crime caper where that helps.

**Things that change.** Engine licences, store fees, platform rules and tool
features move often. Everything of that kind below is from general knowledge
and is marked **verify**. Check the vendor's own page before committing money
or a schedule to it.

---

## 1. Scope tiers

"An RPG" covers everything from a text game one person writes in a month to a
3D open world made by hundreds. Decide the tier first; everything else follows
from it.

### 1.1 The tiers

| Tier | What the player does | Typical tools | Skills you need | Solo time to a small finished game |
| --- | --- | --- | --- | --- |
| **1. Interactive fiction** | Reads, picks choices; stats tracked in the background | Twine, Ink (with Inky), ChoiceScript | Writing; a little logic | 1 to 4 months |
| **2. Visual novel with stats** | As above, with portraits, backgrounds, music, stat checks, perhaps simple minigames | Ren'Py | Writing; basic Python-like scripting; sourcing art | 3 to 9 months |
| **3. RPG Maker-style** | Walks a tile map, talks, fights menu-based battles | RPG Maker (various versions), similar kits | Mapping and event scripting; little or no code | 6 to 18 months |
| **4. Custom 2D** | Top-down or isometric exploration, bespoke combat and UI | Godot, Unity, GameMaker | Programming; 2D art or an artist; UI design | 1 to 3 years |
| **5. 3D** | Third or first person in a 3D world | Unity, Unreal, Godot | Programming; 3D art, animation, lighting, optimisation | 3 years upward; rarely a solo job |

The times assume part-time work by one competent beginner and a game of two to
six hours. They are rough ranges from common experience, not measured data.
Most first projects take two to three times the first estimate.

### 1.2 Text-first and LLM-assisted games

Two newer shapes sit beside the tiers.

**Text-first with systems.** A game presented mostly as text and menus but
with real simulation underneath: a crew to manage, a city map of nodes, heat
and money ticking each day. It has the reach of tier 4 design at tier 1 or 2
art cost. For a writer-led project this is often the best value.

**LLM-assisted dialogue.** A language model can be used in three ways, in
rising order of risk:

| Use | What it means | Risk |
| --- | --- | --- |
| **Offline drafting** | The model drafts barks or variants during development; a human edits; the shipped game contains fixed text | Low. It is a writing tool. Check the store's disclosure rules for AI-generated content (**verify**) |
| **Constrained runtime flavour** | At run time the model rephrases pre-written lines or fills small talk; all plot facts and state changes come from authored data | Medium. Needs a fallback when the service is unavailable, a cost budget, and content filtering |
| **Free runtime conversation** | The player types anything; the model plays the character | High. The character can contradict the plot, leak secrets, break voice or say something offensive; running costs scale with players; an online dependency can kill the game when a service ends |

If you use a model at run time, keep one rule: **the model never owns game
state.** Authored code decides what the character knows, what flags change and
what the outcome is. The model only words it. Give it the character's voice
sheet (see `docs/dialect/06_comparison_and_craft.md`), the facts it may
reveal, and a short list of permitted actions to return as structured data.

### 1.3 Engines and tools compared

Licence and price notes are a snapshot from memory. **Verify current terms.**

| Tool | Best for | Language | Licence and cost (verify current terms) | Notes |
| --- | --- | --- | --- | --- |
| **Twine** | Branching text in the browser | Its story formats (Harlowe, SugarCube), plus HTML/JS | Free, open source | Fastest way to a playable branch. Gets unwieldy past a few hundred passages |
| **Ink** (with the Inky editor) | Dialogue-heavy narrative, alone or inside an engine | Ink markup | Free, open source | Plugs into Unity and, through community ports, Godot and the web. Good at weaving and tracking state |
| **ChoiceScript** | Long stat-driven text novels | ChoiceScript | Free to write with; commercial release has licence conditions tied to its publisher (uncertain, verify) | Simple, strict format; strong at stats and long branches |
| **Ren'Py** | Visual novels with stats and simple systems | Ren'Py script, Python | Free, open source, commercial use allowed | Mature, well documented; builds for desktop and mobile; web export exists (verify) |
| **Yarn Spinner** | Dialogue inside Unity, Godot and others | Yarn script | Free, open source core; some paid add-ons (verify) | Screenplay-like syntax; you supply the rest of the game |
| **RPG Maker** (MV, MZ and others) | Classic tile-map, menu-combat RPGs | Event editor, JavaScript plugins in recent versions | Paid one-off licence per version; bundled assets have their own terms (verify) | Fast to a familiar shape; hard to make it not look like RPG Maker |
| **GameMaker** | 2D games of many kinds | GML | Free for non-commercial use, paid for commercial release, console tiers extra (terms changed in recent years, verify) | Quick 2D workflow; you build RPG systems yourself |
| **Godot** | 2D first, capable 3D | GDScript, C# | Free, open source (MIT) | No royalties. Light and quick to iterate. Console export needs third-party help (verify) |
| **Unity** | 2D and 3D, widest platform reach | C# | Free tier below a revenue threshold, paid plans above; terms have changed more than once (verify) | Huge asset store and tutorial base |
| **Unreal Engine** | High-end 3D | C++, Blueprints visual scripting | Free to use; royalty on revenue above a lifetime threshold per product (verify) | Heavy for small 2D or text games |
| **Bevy, MonoGame, Love2D, Pygame, plain web** | Programmers who want a framework, not an editor | Rust, C#, Lua, Python, JS | Free, open source | You write everything. Fine for text-first games |

**How to choose.** Pick the lowest tier that can deliver your game's central
experience, then the tool in that tier you or your team already know. Skill
with a tool matters more than the tool's feature list. Do not switch engine
mid-project unless something is truly impossible.

---

## 2. Choosing scope honestly

### 2.1 The constraint

A solo developer with a job has perhaps 8 to 12 useful hours a week: about 500
a year. A typical professional RPG consumes many person-years. So the question
is never "what should my RPG have" but "what is the smallest thing that is
still the game I want".

Rules of thumb:

- **Content is the cost.** Systems take weeks; content to fill them takes
  years. Every quest, map, enemy and line of dialogue is content.
- **Each feature taxes every other.** Adding stealth means stealth in every
  map, quest, enemy and tutorial.
- **Art multiplies.** One more playable character in 3D is models, rigs,
  animations, armour variants. In text it is a paragraph.
- **Your first game should be finishable in under a year.** Finishing teaches
  what no amount of planning does.

### 2.2 The minimum RPG

An RPG, at minimum, has these five things. Build these and nothing else first.

1. **A character with numbers** that differ between playthroughs.
2. **Choices that test those numbers** (a check or a fight).
3. **Consequences that persist** (flags, resources, relationships).
4. **Growth** (the numbers change because of what you did).
5. **A goal with an ending**, ideally more than one.

Everything else (crafting, an open world, party members, romance, day and night,
voice acting) is optional and should earn its place.

### 2.3 Cutting

List every feature. Sort each into one of four bins, and be strict.

| Bin | Test | Example for a crime caper |
| --- | --- | --- |
| **Core** | Remove it and it is a different game | Crew skills, jobs with checks, heat, the cut |
| **Supports core** | Makes the core better and is cheap | A fence who prices loot by heat |
| **Nice** | Fun, separable, costly | A driving minigame |
| **Cut** | Costly, or serves a different game | Open-world London on foot |

Build core. Add "supports" only when core is fun. Treat "nice" as a sequel.

Ways to cut without losing the game:

| Instead of | Do |
| --- | --- |
| A walkable city | A map of nodes you click between |
| Animated combat | Text or card-style resolution with strong sound |
| Twenty quests | Six quests with three approaches each |
| Full voice acting | Voiced barks and a narrator; text for the rest |
| Character creator with sliders | Choose one of four portraits and a background |
| Branching main plot | Linear spine with reactive scenes and several endings |
| Crafting | A fixer who sells kit |
| Party of six | Crew of three, others as one-job specialists |

---

## 3. Architecture

This section is engine-agnostic. The snippets are Python or pseudocode and
JSON for illustration; translate to your tool.

### 3.1 Data-driven design

**The rule: content lives in data files; code reads them.** A quest, item,
character or line of dialogue should be something a writer can add by editing
a file, without touching code.

Why it matters for an RPG in particular:

- There will be hundreds or thousands of content items and a handful of
  systems.
- Writers and designers can work without a programmer.
- Data can be validated, searched, diffed, translated and generated by script.
- Balance changes are edits to a spreadsheet, not a rebuild.

A typical layout:

```
game/
  data/
    characters/       one file per character or one table
    items.json
    skills.json
    quests/           one file per quest
    dialogue/         .ink / .yarn / .json per scene
    locations.json
    encounters.json
    strings/en.json   all player-facing text, by key
  src/                code: systems that read the data
  assets/             art, audio
  tools/              validation and build scripts
  saves/
```

Formats: **JSON** is universal but unfriendly to write by hand. **YAML** or
**TOML** read better. **Spreadsheets** (exported to CSV) are best for
tables of numbers. A dialogue language (Ink, Yarn) is best for conversations.
Mix them; convert all to one runtime format at build time.

Give everything a **stable ID** (`item.crowbar`, `npc.aunt_vi`,
`quest.pawn_shop`). Refer to things by ID, never by display name or list
position. Display names change; IDs must not.

### 3.2 The game state model

Separate three kinds of information:

| Kind | What | Changes at run time? | Saved? |
| --- | --- | --- | --- |
| **Definitions** | What a crowbar is; what the pawn shop quest contains | No | No, shipped with the game |
| **State** | Who has the crowbar; which quest step you are on; flags, money, time | Yes | Yes |
| **Presentation** | What is on screen, which menu is open, animation progress | Yes | Mostly not |

Keep state in one place: a single object (or a small set) that can be
serialised whole. If the entire game state can be written to a file and read
back, saving, loading, debugging and testing all become easy.

```python
state = {
    "version": 3,
    "clock": {"day": 4, "slot": "evening"},
    "money": 1250,
    "heat": 35,                      # police attention, 0-100
    "location": "loc.bethnal_arches",
    "party": ["pc", "npc.dev", "npc.mo"],
    "characters": { ... },           # per-character mutable state
    "inventory": {"item.crowbar": 1, "item.burner_phone": 2},
    "flags": {"met_aunt_vi": True, "pawn_shop.alarm_tripped": False},
    "quests": {"quest.pawn_shop": {"stage": "cased", "objectives": {...}}},
    "reputation": {"faction.old_firm": 12, "faction.met_police": -5},
    "rng_seed": 918273,
}
```

### 3.3 Entities and components

Anything in the world (a person, a door, a safe, a car) is an **entity**: an
ID plus a bag of **components**, each a small block of data for one aspect.

| Component | Data | Used by |
| --- | --- | --- |
| Identity | name key, portrait, description key | UI |
| Stats | attributes, skills, derived values | Checks, combat |
| Health | current, maximum, conditions | Combat |
| Inventory | item IDs and counts | Inventory, trade |
| Dialogue | entry node, voice sheet ID | Dialogue |
| Schedule | where it is at each time slot | World |
| Faction | faction ID, standing | AI, reputation |
| Lockable | difficulty, key ID, locked flag | Interaction |
| Position | map ID, coordinates or node | World, rendering |

A safe has Identity, Lockable and Inventory. A lookout has Identity, Stats,
Schedule and Dialogue. Systems act on whatever entities have the components
they need. You do not need a formal ECS framework; the habit of composing
small data blocks instead of deep class hierarchies is the point.

### 3.4 A character record

Split the fixed definition from the changing state.

```json
{
  "id": "npc.aunt_vi",
  "name_key": "npc.aunt_vi.name",
  "archetype": "old_school_boss",
  "voice_sheet": "voice.aunt_vi",
  "portrait": "portraits/aunt_vi.png",
  "attributes": {"nerve": 5, "wits": 4, "muscle": 1, "charm": 3},
  "skills": {"intimidate": 4, "appraise": 3, "streetwise": 5},
  "traits": ["never_swears", "holds_grudges"],
  "faction": "faction.old_firm",
  "schedule": {
    "morning": "loc.vi_cafe",
    "afternoon": "loc.vi_cafe",
    "evening": "loc.bingo_hall",
    "night": "loc.vi_flat"
  },
  "dialogue_entry": "dlg.aunt_vi.root",
  "barks": "barks.aunt_vi",
  "inventory": ["item.ledger"]
}
```

Mutable state for the same character, stored in the save:

```json
{
  "npc.aunt_vi": {
    "disposition": 15,
    "met": true,
    "alive": true,
    "conditions": [],
    "knows": ["fact.pawn_shop_job"],
    "location_override": null
  }
}
```

### 3.5 From the scraped data to archetype templates

`data/guy_ritchie_characters.json` is a list of films, each with a
`characters` list. Each character has `character`, `nicknames`, `actor`,
`description`, `description_source`, `quotes`, `hints` (a list of
`{source, text}`), `billing_order`, flags, and others.

That data describes existing film characters. Do not ship those characters,
their names or their lines in a game: they belong to their rights holders, and
the text is scraped reference material. What the data is good for is
**deriving archetypes**: recurring types (old-school boss, fixer, enforcer,
lad out of his depth, aristocrat) that you then fill with original people.

A sketch of the conversion:

```python
import json, re

ARCHETYPE_RULES = [            # first match wins; tune by reading the output
    ("crime_boss",  r"\b(crime boss|kingpin|gangster|mob|head of)\b"),
    ("enforcer",    r"\b(henchman|enforcer|bodyguard|debt collector|right-hand)\b"),
    ("fixer",       r"\b(promoter|dealer|fence|private investigator|narrator)\b"),
    ("aristocrat",  r"\b(lord|lady|duke|earl|aristocrat)\b"),
    ("law",         r"\b(inspector|constable|detective|police|agent)\b"),
    ("specialist",  r"\b(boxer|driver|hacker|thief|forger|sniper)\b"),
]

BASE_STATS = {                 # starting attribute spread per archetype
    "crime_boss": {"nerve": 5, "wits": 4, "muscle": 2, "charm": 3},
    "enforcer":   {"nerve": 4, "wits": 2, "muscle": 5, "charm": 1},
    "fixer":      {"nerve": 3, "wits": 5, "muscle": 2, "charm": 4},
    "aristocrat": {"nerve": 2, "wits": 3, "muscle": 2, "charm": 4},
    "law":        {"nerve": 4, "wits": 4, "muscle": 3, "charm": 2},
    "specialist": {"nerve": 3, "wits": 3, "muscle": 3, "charm": 2},
    "bystander":  {"nerve": 2, "wits": 2, "muscle": 2, "charm": 2},
}

def classify(ch):
    text = " ".join([ch["character"], ch["description"]] +
                    [h["text"] for h in ch["hints"]]).lower()
    for archetype, pattern in ARCHETYPE_RULES:
        if re.search(pattern, text):
            return archetype
    return "bystander"

def to_template(ch, film):
    archetype = classify(ch)
    return {
        "archetype": archetype,
        "role_weight": "lead" if ch["billing_order"] <= 5 else
                       "support" if ch["billing_order"] <= 12 else "minor",
        "has_nickname": bool(ch["nicknames"]),
        "attributes": BASE_STATS[archetype],
        "source_note": f"type derived from {film['title']} ({film['year']})",
        # deliberately NOT copied: name, actor, quotes, description text
    }

films = json.load(open("data/guy_ritchie_characters.json"))
templates = [to_template(c, f) for f in films for c in f["characters"]]
```

Then count the templates per archetype to see what mix of types a caper cast
tends to have, pick the archetypes your game needs, and write new characters
on top: a new name, a new nickname built on the patterns in
`docs/dialect/03_east_end_style_and_voices.md`, a voice sheet from
`docs/dialect/06_comparison_and_craft.md`, and original lines. The keyword
rules above are crude and will misfile people; treat the output as a starting
tally to correct by hand.

### 3.6 Stats and modifiers

Never store a final stat value. Store a **base** and a list of **modifiers**,
and compute the result when asked. Then equipment, injuries, drink, buffs and
difficulty settings all work the same way and can all be undone.

```python
class Modifier:
    def __init__(self, source, op, value, expires=None):
        self.source = source      # "item.steel_toecaps", "cond.concussed"
        self.op = op              # "add", "mul", "set_min", "set_max"
        self.value = value
        self.expires = expires    # turn or clock time, or None

class Stat:
    def __init__(self, base):
        self.base = base
        self.mods = []

    def value(self):
        v = self.base
        v += sum(m.value for m in self.mods if m.op == "add")      # flat first
        for m in self.mods:
            if m.op == "mul":
                v *= m.value                                        # then scale
        for m in self.mods:
            if m.op == "set_min": v = max(v, m.value)               # then clamp
            if m.op == "set_max": v = min(v, m.value)
        return round(v)

    def remove_source(self, source):
        self.mods = [m for m in self.mods if m.source != source]
```

Decide and document the **order of operations** (here: add, multiply, clamp)
and the **stacking rule** (do two items of the same kind both apply?). Most
balance bugs in RPGs come from modifiers stacking in ways nobody intended.

Show the player the breakdown: "Intimidate 6 = 4 base, +1 knuckleduster, +2
reputation, -1 hungover". It teaches the system and is your best debugging
view.

### 3.7 Skill checks

One function should resolve every check in the game, so that logging,
difficulty settings and UI all hook in one place. The dice maths is covered in
file 01; this is the plumbing.

```python
import random

def skill_check(actor, skill, difficulty, rng, situational=0, advantage=0):
    """Roll 2d6 + skill + attribute against a difficulty.

    Returns a result the UI can explain and the log can record.
    """
    dice = sorted(rng.randint(1, 6) for _ in range(2 + abs(advantage)))
    kept = dice[-2:] if advantage >= 0 else dice[:2]
    bonus = actor.skill(skill) + actor.attribute_for(skill) + situational
    total = sum(kept) + bonus
    margin = total - difficulty
    if kept == [1, 1]:
        outcome = "disaster"
    elif margin >= 4 or kept == [6, 6]:
        outcome = "clean"            # success, with a bonus
    elif margin >= 0:
        outcome = "success"
    elif margin >= -2:
        outcome = "cost"             # success at a price, or partial
    else:
        outcome = "failure"
    return {"skill": skill, "dice": kept, "bonus": bonus, "total": total,
            "difficulty": difficulty, "margin": margin, "outcome": outcome}
```

Design points:

- **Pass the random generator in.** A seeded generator makes results
  reproducible for tests, replays and bug reports.
- **Return a record, not a boolean.** The UI shows it; the log stores it;
  content reacts to the outcome grade.
- **Decide your position on save-scumming.** Either accept it, or roll in
  advance and store the result with the seed so reloading does not change it.
- **Fail forward.** Content should define what happens on every outcome.
  A failed check that just says "you fail" and offers the same button again is
  a dead end.

### 3.8 The event bus

Systems should not call each other directly. Instead they **publish events**
and **subscribe** to the ones they care about.

```python
bus.publish("item.acquired", {"item": "item.ledger", "by": "pc"})

# elsewhere, each system listens independently:
bus.subscribe("item.acquired", quest_system.on_item)     # advance objectives
bus.subscribe("item.acquired", journal.on_item)          # add a note
bus.subscribe("item.acquired", achievements.on_item)
bus.subscribe("item.acquired", audio.play_pickup)
```

Common events: `check.resolved`, `combat.started`, `combat.ended`,
`character.died`, `location.entered`, `flag.set`, `quest.stage_changed`,
`time.advanced`, `dialogue.node_shown`, `money.changed`, `heat.changed`.

Benefits: you can add a system (achievements, analytics, a tutorial prompt)
without editing the others, and a log of events is a ready-made record for
debugging and telemetry. The cost is that the flow is harder to follow, so
keep an event list in one document and log events in debug builds.

### 3.9 State machines

Many parts of an RPG are a small set of modes with rules for moving between
them. Make that explicit.

| Machine | States |
| --- | --- |
| Game mode | title, exploring, dialogue, combat, menu, cutscene, game over |
| Combat turn | start of round, choose action, resolve, check end, next actor |
| Quest | unknown, offered, active (with stages), succeeded, failed |
| NPC behaviour | idle, patrol, suspicious, alerted, fleeing, down |
| Door | open, closed, locked, jammed |
| Job (caper) | planning, casing, approach, inside, getaway, aftermath |

Each state defines what input is accepted, what is drawn, and what transitions
are allowed. A stack of states (exploring, with dialogue pushed on top, with a
menu pushed on top of that) handles pausing naturally. Most "the game got
stuck" bugs are a missing or illegal transition, and an explicit machine makes
them visible.

### 3.10 Flags, quests and consequences

**Flags** are named facts: booleans, numbers or short strings.
`met_aunt_vi = true`, `pawn_shop.approach = "roof"`, `dev.loyalty = 3`.

Flag discipline matters more than any other habit in a branching game:

- **Namespace them** by quest or character: `pawn_shop.alarm_tripped`.
- **Register every flag** in one file with a description and default. Reject
  unregistered names at build time. Typos in flag names are the classic
  invisible bug.
- **Prefer facts to verdicts.** Store what happened (`shot_the_guard`), not
  what you currently think it means (`is_evil`).
- **Prefer numbers and enums to many booleans** for things with degrees.

A **quest** is a small state machine over flags, with objectives that listen
for events.

```json
{
  "id": "quest.pawn_shop",
  "title_key": "quest.pawn_shop.title",
  "giver": "npc.aunt_vi",
  "requires": {"flags": {"met_aunt_vi": true}, "min_day": 2},
  "stages": {
    "offered": {
      "journal_key": "quest.pawn_shop.j.offered",
      "next": {"on": "dialogue.choice:accept_pawn_job", "to": "casing"}
    },
    "casing": {
      "journal_key": "quest.pawn_shop.j.casing",
      "objectives": [
        {"id": "watch_shop", "event": "location.observed", "where": "loc.pawn_shop"},
        {"id": "find_way_in", "any_flag": ["pawn_shop.roof_known", "pawn_shop.key_copied", "pawn_shop.inside_man"], "optional": false},
        {"id": "learn_alarm", "flag": "pawn_shop.alarm_known", "optional": true}
      ],
      "next": {"when_objectives_done": true, "to": "the_job"}
    },
    "the_job": {
      "journal_key": "quest.pawn_shop.j.job",
      "encounter": "enc.pawn_shop_job",
      "next": [
        {"if": {"flag": "pawn_shop.got_ledger"}, "to": "done_clean"},
        {"if": {"flag": "pawn_shop.alarm_tripped"}, "to": "done_loud"},
        {"else": true, "to": "failed"}
      ]
    },
    "done_clean": {"end": "success", "rewards": {"money": 800, "rep": {"faction.old_firm": 5}}},
    "done_loud":  {"end": "success", "rewards": {"money": 400, "heat": 20}},
    "failed":     {"end": "failure", "effects": {"rep": {"faction.old_firm": -5}}}
  }
}
```

**Consequences** are cheapest when they are **callbacks**, not branches: a
later scene checks a flag and changes a line, a price, who shows up, or which
ending slide plays. One fact set early and referred to five times feels more
reactive than one large fork that doubles your content. File 02 covers
branching structures.

### 3.11 Dialogue

Dialogue is where a writer-led RPG spends most of its effort, so choose the
system early.

| Option | Good | Less good |
| --- | --- | --- |
| **Ink** | Compact for heavy branching and rejoining; tracks visits and variables; good tooling | A language to learn; integration needed for your game's checks and effects |
| **Yarn Spinner** | Reads like a screenplay; node-based; easy for new writers | Fewer narrative conveniences than Ink (verify current features) |
| **Twine as authoring tool** | Visual map of passages; export and parse | Not designed as a game data format |
| **Custom JSON or YAML trees** | Exactly your features; trivial to validate | Painful to write by hand; you build the editor or live in spreadsheets |
| **Spreadsheet rows** | Fine for barks and one-line reactions; easy to localise | Useless for branching conversation |

Whatever you choose, each **node** needs the same parts: speaker, text,
conditions for showing it, effects when it plays, and where it leads.

```json
{
  "id": "dlg.aunt_vi.job_offer",
  "speaker": "npc.aunt_vi",
  "text_key": "dlg.aunt_vi.job_offer.text",
  "conditions": {"flags": {"met_aunt_vi": true}, "quest_stage": {"quest.pawn_shop": "unknown"}},
  "effects": [{"set_quest_stage": ["quest.pawn_shop", "offered"]}],
  "choices": [
    {
      "id": "accept_pawn_job",
      "text_key": "dlg.aunt_vi.job_offer.c.accept",
      "goto": "dlg.aunt_vi.job_terms"
    },
    {
      "id": "haggle",
      "text_key": "dlg.aunt_vi.job_offer.c.haggle",
      "check": {"skill": "charm", "difficulty": 9},
      "on": {
        "clean":   {"goto": "dlg.aunt_vi.haggle_win",  "effects": [{"set_flag": ["pawn_shop.cut", 40]}]},
        "success": {"goto": "dlg.aunt_vi.haggle_win",  "effects": [{"set_flag": ["pawn_shop.cut", 30]}]},
        "cost":    {"goto": "dlg.aunt_vi.haggle_cost", "effects": [{"add_disposition": ["npc.aunt_vi", -5]}]},
        "failure": {"goto": "dlg.aunt_vi.haggle_lose", "effects": [{"add_disposition": ["npc.aunt_vi", -10]}]}
      }
    },
    {
      "id": "mention_brother",
      "text_key": "dlg.aunt_vi.job_offer.c.brother",
      "show_if": {"flags": {"knows_about_reg": true}},
      "once": true,
      "goto": "dlg.aunt_vi.about_reg"
    },
    {"id": "leave", "text_key": "common.leave", "goto": "END"}
  ]
}
```

The same exchange in Ink, for comparison (syntax from memory; check the Ink
documentation):

```ink
=== aunt_vi_job_offer ===
VI: There's a shop on Roman Road wants looking at.
* [I'll do it.] -> job_terms
* {charm >= 3} [What's my end?] -> haggle
* {knows_about_reg} [Reg said you'd say that.] -> about_reg
+ [Not today.] -> END
```

Design rules that save pain:

- **Keep text out of the structure.** Reference text by key so it can be
  edited and translated without touching logic. (Ink keeps text inline; that
  is a trade-off you accept for writing speed, and it has its own localisation
  workflow.)
- **Show what a choice will test** ("[Charm 9]") or deliberately hide it;
  decide once and be consistent.
- **Hub and spoke** conversations (a menu of topics that returns to the hub)
  are far cheaper than deep trees and suit investigation.
- **Mark one-off choices** so they disappear when used.
- **Every node must have an exit.** Validate that no path traps the player.
- **Put effects on nodes, not in code.** A writer should be able to give
  money, set a flag or start a fight from the dialogue file.

### 3.12 Inventory and items

```json
{
  "id": "item.crowbar",
  "name_key": "item.crowbar.name",
  "desc_key": "item.crowbar.desc",
  "icon": "icons/crowbar.png",
  "category": "tool",
  "tags": ["melee", "forced_entry", "conspicuous"],
  "weight": 2,
  "value": 15,
  "stackable": false,
  "equip_slot": "hand",
  "modifiers": [
    {"stat": "skill.forced_entry", "op": "add", "value": 2},
    {"stat": "skill.brawl", "op": "add", "value": 1}
  ],
  "grants_actions": ["action.force_door"],
  "heat_if_seen": 5
}
```

Decisions to make, in rising order of cost:

| Decision | Cheap | Expensive |
| --- | --- | --- |
| Capacity | Unlimited list | Weight, or slots, or a grid with shapes |
| Equipment | One tool, one outfit | Many slots with paper-doll art |
| Item state | None | Durability, ammunition, charges, quality |
| Economy | Fixed prices | Per-vendor prices, haggling, stolen-goods markdown |
| Unique items | By tag | Individual instances with their own history |

**Tags** do a lot of work. Content checks tags, not specific items: a locked
door accepts anything tagged `forced_entry`, so adding a new tool later needs
no change to the door. If items can be individually different (a marked
banknote, a gun with a history), you need **instances** with their own IDs and
state as well as definitions.

### 3.13 Combat architectures

File 01 covers combat rules. Here is what each family costs to build.

| Family | What you build | Art and animation cost | Balance and AI cost | Good fit |
| --- | --- | --- | --- | --- |
| **Narrative resolution** | One or a few checks with graded outcomes and text | None | Low | Text-first games; games where fights are rare and decisive |
| **Menu turn-based** | Turn order, actions, targets, status effects, results screen | Low to medium | Medium | Tier 2 to 3; party games |
| **Tactical grid** | Movement, range, line of sight, cover, areas, initiative, undo | Medium | High | Small squads, set-piece encounters |
| **Card or dice-pool** | Deck or pool, hand, costs, combos | Low | High, but simulable | Abstract fights, heists as puzzles |
| **Real-time with pause** | Real-time simulation, orders, pathfinding, cooldowns | High | High | Larger teams |
| **Action** | Input, hit detection, animation timing, camera, enemy patterns | Very high | High, and feel-dependent | Teams with action experience |

Whatever the family, structure it the same way:

1. **Combat state** separate from the rest: participants, positions, turn
   order, round number, active effects.
2. **Actions as data**: cost, range, target rule, effect list. A new attack
   should be a new entry, not new code.
3. **Effects as small composable pieces**: deal damage, apply condition, move,
   heal, change morale. Actions and items reuse them.
4. **A resolution pipeline** that every action passes through (declare,
   check legality, roll, apply modifiers, apply effects, publish events) so
   reactions and logging plug in.
5. **A combat log** in plain language. It explains outcomes to the player and
   is your debugger.
6. **Exits other than death**: surrender, flight, arrest, a bystander calling
   the police. In a crime game, a fight that ends in a body should be a
   consequence, not the default.

Start with the cheapest family that could carry your game. You can ship a good
RPG whose fights are three well-written checks.

### 3.14 AI: enemies and NPC schedules

**Combat AI.** Players rarely want clever enemies; they want enemies that are
readable, varied and fair. A scoring approach is enough for most games:

```python
def choose_action(actor, combat):
    options = legal_actions(actor, combat)
    def score(a):
        s = expected_damage(a) * actor.ai["aggression"]
        s += expected_self_preservation(a) * actor.ai["caution"]
        s += 5 if a.finishes_target() else 0
        s += 3 if a.helps_ally_in_danger() else 0
        return s + combat.rng.uniform(0, actor.ai["noise"])   # avoid perfect play
    return max(options, key=score)
```

Give each enemy type a profile (aggression, caution, noise, preferred range,
flee threshold) in data. Different profiles on the same code produce the
variety players notice: the bruiser who charges, the coward who runs at half
health, the professional who goes for whoever is holding the bag.

**Awareness** for stealth or social tension: a small state machine (unaware,
suspicious, alerted, searching, calm) driven by sight, sound and a suspicion
meter that fills and drains. Telegraph each state clearly.

**Schedules.** The cheap, effective version: a table of where each NPC is in
each time slot (see the character record above), plus overrides set by quests.
The world feels alive, casing a location becomes real gameplay (the guard
changes at ten), and nothing needs simulating when the player is elsewhere.
Full simulation of needs and routines is rarely worth it.

### 3.15 World and map structure

| Structure | Description | Cost | Fits |
| --- | --- | --- | --- |
| **Node map** | Locations as points; travel by clicking; time and heat cost per move | Lowest | Text-first, city games, capers |
| **Hub and missions** | A base you return to, separate self-contained mission maps | Low to medium | Heist structure, episodic stories |
| **Connected screens** | Rooms or areas joined at exits | Medium | Tier 3, classic 2D |
| **Tile or grid maps** | Larger scrolling maps with collision | Medium to high | Custom 2D |
| **Open world** | One continuous space, streaming | Very high | Large teams |

A location definition:

```json
{
  "id": "loc.pawn_shop",
  "name_key": "loc.pawn_shop.name",
  "district": "district.bow",
  "exits": [{"to": "loc.roman_road", "minutes": 5}],
  "scenes": {"default": "scene.pawn_shop.day", "night": "scene.pawn_shop.night"},
  "tags": ["commercial", "cctv", "alarmed"],
  "interactables": ["obj.pawn_shop.back_door", "obj.pawn_shop.safe"],
  "encounter_table": "enc.table.bow_street"
}
```

For time, **discrete slots** (morning, afternoon, evening, night) are far
easier to schedule and write for than a continuous clock, and give enough
structure for "the shop is shut at night" and "you have three days".

### 3.16 UI and menus

RPGs are interface-heavy. Expect UI to take a third or more of programming
time. Structural advice:

- **UI reads state and sends commands; it never changes state itself.** The
  inventory screen asks the inventory system to equip an item and then
  redraws from state.
- **Build a small set of reusable widgets**: list with details pane, tooltip,
  confirm dialog, tabbed panel, stat bar, choice list.
- **Support keyboard, mouse and controller from the start** if you might ever
  ship on more than one. Retro-fitting focus navigation is slow.
- **Design for the longest text**: German and Russian run a third longer than
  English.
- **Make text size scale.**

### 3.17 Audio

- Three buses at least, each with its own volume slider: music, effects,
  voice.
- **Music by state**: exploring, tension, combat, safe house. Crossfade.
  Layered stems (add drums when heat rises) give a lot for little.
- **Interface sounds** for every confirm, cancel, error, check success and
  failure. They do more for feel than most art.
- **Barks** (short spoken reactions) are the cheapest way to make text
  characters feel voiced.
- Trigger audio from events on the bus, not from inside game logic.

### 3.18 Localisation

Even if you launch in one language, build as if you will translate.

- **No player-facing text in code.** Every string has a key in a table.
- **No sentence built by gluing fragments.** Use full templates with named
  placeholders: `"{name} hands you {count} notes."` Word order changes between
  languages.
- **Plurals and gender** need a proper mechanism (ICU-style message formats or
  your engine's equivalent).
- **Give translators context**: who speaks, to whom, in what mood, and the
  character limit.
- **Fonts** must cover the target scripts.
- **Dialect is the hard part.** A game written in Cockney, Received
  Pronunciation and Cotswold voices cannot be translated word for word;
  translators need the voice sheets and the intent of each register, and will
  substitute class and regional markers of their own language. Budget for it
  or decide early to stay English-only.

### 3.19 Accessibility

Cheap if planned, expensive if added late. A baseline for an RPG:

| Area | Provide |
| --- | --- |
| Text | Scalable size; high-contrast option; a plain, readable font option; no essential information in small italic |
| Colour | Never colour alone to carry meaning; colour-blind-safe palettes; icons and labels as well |
| Audio | Subtitles for all speech with speaker names; captions for important sounds; separate volume sliders |
| Input | Full remapping; no required rapid tapping or holds, or an option to turn them into toggles; playable one-handed where possible |
| Timing | Pause anywhere; options to slow or remove timers |
| Difficulty | Granular settings (enemy damage, check difficulty, auto-success for chosen checks) instead of one slider |
| Reading | A log of past dialogue; text that waits for the player; dialect density setting if the eye-dialect is heavy |
| Motion | Options to reduce screen shake, flashing and camera bob |
| Screen readers | Hard in most engines, but a text-first game can do it well; test with real tools |
| Content | Content warnings and, where it matters, toggles (gore, strong language) |

For a dialect-heavy game specifically, consider a setting that renders
dialogue in lighter spelling. The file `docs/dialect/06_comparison_and_craft.md`
already recommends carrying dialect in grammar and vocabulary more than in
spelling, which helps readability for everyone.

### 3.20 Save and load

Design saving at the start. Adding it later means finding every piece of
state scattered through the code.

```json
{
  "format_version": 3,
  "game_version": "0.7.2",
  "saved_at": "2027-03-14T21:08:55Z",
  "slot": "auto_2",
  "playtime_seconds": 15420,
  "summary": {"day": 4, "location_key": "loc.bethnal_arches.name", "money": 1250},
  "rng": {"seed": 918273, "draws": 4410},
  "state": {
    "clock": {"day": 4, "slot": "evening"},
    "money": 1250,
    "heat": 35,
    "location": "loc.bethnal_arches",
    "party": ["pc", "npc.dev", "npc.mo"],
    "characters": {
      "pc": {"attributes": {"nerve": 3, "wits": 4, "muscle": 2, "charm": 3},
             "skills": {"lockpick": 2, "charm": 3}, "xp": 140, "conditions": ["cond.bruised"]},
      "npc.aunt_vi": {"disposition": 15, "met": true, "alive": true}
    },
    "inventory": {"item.crowbar": 1, "item.burner_phone": 2},
    "flags": {"met_aunt_vi": true, "pawn_shop.approach": "roof"},
    "quests": {"quest.pawn_shop": {"stage": "casing", "objectives": {"watch_shop": true}}},
    "reputation": {"faction.old_firm": 12},
    "dialogue_seen": ["dlg.aunt_vi.job_offer"],
    "world": {"obj.pawn_shop.back_door": {"locked": true}}
  }
}
```

Rules:

- **Save state, not definitions.** Store IDs and changed values; look the rest
  up from data.
- **Version the format** and write **migrations** (functions that upgrade a
  version 2 save to version 3). Players will load old saves after patches.
- **Tolerate missing and unknown fields.** Use defaults.
- **Write safely**: write to a temporary file, then rename over the old one,
  and keep the previous save as a backup. A crash mid-write must not destroy
  progress.
- **Autosave** at natural points (entering a location, after a job) and keep
  several rotating slots.
- **Decide where saving is allowed.** Anywhere is friendliest; mid-combat
  saving is much harder. A common compromise is anywhere outside combat and
  dialogue.
- **Save a small summary** (day, place, playtime, screenshot) for the load
  screen so you need not read whole files to list them.
- **Human-readable saves in development** (JSON) are a great debugging aid.
  Compress or binary-pack for release if size matters.
- **Cloud saves** come from the store's platform service; test them
  (**verify** what each platform offers).

---

## 4. Content pipeline

### 4.1 Writing tools

| Job | Tools |
| --- | --- |
| Design documents | Any shared document or wiki; keep one page per system |
| Branching dialogue | Inky (for Ink), Yarn Spinner's editor, Twine, articy:draft (commercial, verify) |
| Tables of numbers | A spreadsheet, exported to CSV |
| Barks and short lines | A spreadsheet with speaker, trigger, condition, line, notes |
| Character bibles and voice sheets | Markdown in the repository beside the data |
| Maps | Tiled (free, open source) for tile maps; the engine's own editor |
| Task tracking | Any board with columns; a text file is enough solo |

### 4.2 Spreadsheets to data

The usual flow: designers edit a spreadsheet; a script exports each sheet to
CSV and converts it to the runtime format; a validator checks it; the game
loads it.

```python
# tools/build_items.py: one sheet row per item
import csv, json

def build_items(csv_path, out_path):
    items = {}
    for row in csv.DictReader(open(csv_path, encoding="utf-8")):
        if not row["id"] or row["id"].startswith("#"):
            continue                                   # blank or comment row
        items[row["id"]] = {
            "id": row["id"],
            "name_key": f'{row["id"]}.name',
            "category": row["category"],
            "tags": [t.strip() for t in row["tags"].split(",") if t.strip()],
            "weight": float(row["weight"] or 0),
            "value": int(row["value"] or 0),
        }
    json.dump(items, open(out_path, "w", encoding="utf-8"), indent=2)
```

Keep generated files out of hand-editing: mark them generated, and rebuild
from the source sheet every time.

### 4.3 Validation

A validator that runs on every change is the best investment in a
content-heavy game. It should fail loudly on:

| Check | Catches |
| --- | --- |
| Every referenced ID exists | Typos in item, character, quest, location and node references |
| Every flag used is registered | Misspelled flags that silently never become true |
| Every flag read is written somewhere, and the reverse | Dead conditions; pointless flags |
| Every dialogue node is reachable and every path ends | Orphan text; conversations that trap the player |
| Every quest stage is reachable and every quest can end | Unfinishable quests |
| Every string key has text in the base language | Missing lines shown as raw keys |
| Every asset path exists | Missing portraits and sounds |
| Numbers within sane ranges | A difficulty of 90 on a 2d6 system; negative prices |
| No duplicate IDs | Content silently overwriting other content |
| Schema match | Wrong field names and types |

```python
def validate_dialogue(nodes, known_flags):
    errors = []
    for node in nodes.values():
        for choice in node.get("choices", []):
            target = choice.get("goto")
            if target not in nodes and target != "END":
                errors.append(f'{node["id"]}: goto "{target}" does not exist')
        for flag in node.get("conditions", {}).get("flags", {}):
            if flag not in known_flags:
                errors.append(f'{node["id"]}: unknown flag "{flag}"')
    reachable = walk_from_entries(nodes)
    errors += [f"{nid}: unreachable" for nid in nodes if nid not in reachable]
    return errors
```

Add a **word count report** and a **flag usage report** to the same tool; they
tell you how big the game really is.

### 4.4 Version control

- Use **Git** from day one, even solo. Commit small and often.
- Large binary assets (art, audio) need **Git LFS** or a separate store; check
  your host's storage limits (**verify**).
- Text formats (JSON, YAML, Ink, Yarn) diff and merge well. Binary editor
  files and spreadsheets do not; export them to text and commit that too.
- Engine scenes merge badly. Split work so two people rarely edit the same
  scene, and prefer many small scenes or prefabs.
- Tag every build you give to anyone, so a bug report can be tied to a
  version.
- Back up off the machine. A remote repository counts.

### 4.5 Naming conventions

Pick conventions in week one and write them down.

| Thing | Convention | Example |
| --- | --- | --- |
| IDs | lowercase, dotted namespace, no spaces | `quest.pawn_shop`, `npc.aunt_vi` |
| Flags | `<owner>.<fact>` in the past tense or as a state | `pawn_shop.alarm_tripped` |
| String keys | ID plus field | `item.crowbar.desc` |
| Dialogue nodes | `dlg.<speaker>.<topic>` | `dlg.aunt_vi.job_offer` |
| Asset files | type prefix, snake case, no version numbers in names | `portrait_aunt_vi.png` |
| Audio | `<bus>_<subject>_<variant>` | `sfx_door_force_02.ogg` |
| Branches and builds | date or semantic version | `0.7.2` |

### 4.6 Build automation

Automate the path from a commit to a playable build as early as you can.

1. Convert spreadsheets and dialogue to runtime data.
2. Run the validator; stop on errors.
3. Run automated tests and the combat simulator (section 8).
4. Export builds for each platform.
5. Stamp the version and commit hash into the build, visible on the title
   screen and in bug reports.
6. Upload to wherever testers get it.

A script you run by hand is fine at first. A hosted pipeline that runs on
every push is better once more than one person contributes. The aim is that
making a build is one command, so you do it weekly, not twice a year.

---

## 5. Production phases

### 5.1 The phases

| Phase | Question it answers | Deliverable | Exit criteria |
| --- | --- | --- | --- |
| **Concept** | What is this game and who is it for? | One page: pitch, pillars (three or four), core loop, tier, comparable games, the one thing that is new | You can explain it in two sentences and someone else can repeat it |
| **Paper prototype** | Is the core loop fun with no computer? | Cards, dice, a sheet; one job played at a table (see file 03) | Two or three people played it and wanted another go; you know which rules were confusing |
| **Digital prototype** | Does it work on a screen? Can I build it? | Ugly, playable core loop: one check type, one small scenario, placeholder everything | Ten minutes of play that shows the loop; the riskiest technical question has an answer |
| **Vertical slice** | What does the finished game feel like? | One complete piece at near-final quality: one quest, one location, real art, sound, UI, save | A stranger can play it unaided and describe the game correctly; you have measured how long that slice took to make |
| **Pre-production** | What exactly are we making and how long will it take? | Full content list, tools and pipeline working, style guides, schedule built from slice timings | Every quest, map and character is listed and sized; cuts are made; the pipeline builds in one step |
| **Production** | Make it | All content, in priority order | Game playable start to finish with placeholder gaps listed |
| **Alpha** | Is it all there? | Feature complete: every system works, all content present though rough | No missing features; can be completed; crash rate acceptable for testers |
| **Beta** | Is it good and stable? | Content complete: final text, art and audio; bug fixing and balance only | No known progression blockers; performance target met; no new features entering |
| **Release candidate** | Is this the build? | A build you would ship | A full playthrough on each platform with no serious bug; store requirements met |
| **Release** | Ship | The game, store page, press kit | It is on sale |
| **Post-release** | Support | Patches, community response, perhaps more content | Critical bugs fixed; you have written a post-mortem |

Two rules about the phases:

- **Do not skip the prototypes.** They are where you find out the game is not
  fun, at the point where changing it is cheap.
- **Feature complete and content complete are gates.** After alpha, no new
  features. After beta, no new content. Late additions are where release dates
  go to die.

### 5.2 Milestone table

An example for a solo, part-time, text-first caper RPG of about four hours.
Adjust the weeks; keep the order.

| # | Milestone | Weeks (cumulative) | You have |
| --- | --- | --- | --- |
| 1 | Concept page signed off | 1 | Pitch, pillars, tier, cut list |
| 2 | Paper prototype played three times | 3 | Rules that survive contact with players |
| 3 | Digital prototype | 7 | One job playable, checks and flags working, save and load |
| 4 | Pipeline working | 9 | Data files, validator, one-command build |
| 5 | Vertical slice | 16 | One job at final quality with art, audio, UI |
| 6 | Pre-production complete | 19 | Full content list, schedule, style and voice guides |
| 7 | First third of content | 30 | Act one playable |
| 8 | Alpha | 48 | Whole game playable, rough |
| 9 | Closed playtest and fixes | 54 | Balance pass, onboarding fixed |
| 10 | Beta | 60 | Final text, art, audio |
| 11 | Demo and store page live | 62 | Wishlists accumulating |
| 12 | Release candidate | 66 | Shippable build |
| 13 | Release | 68 | On sale |
| 14 | First patch | 70 | Launch bugs fixed |

---

## 6. A first-prototype recipe

The goal of the first month is to find out whether the core loop is fun and
whether you can build it. Nothing made in this period needs to survive.

### 6.1 First weekend

Build the smallest thing with a character, a check and a consequence.

- One file of data: a player with three or four attributes and two skills.
- The check function from section 3.7.
- One scene as a dialogue tree of ten to fifteen nodes with two checks and
  three endings: for example, talking your way past a doorman, bribing him, or
  going round the back.
- Flags set by choices; the ending text reads them.
- Text interface only. A terminal, Twine or Ink is fine.
- No art, no sound, no menus, no saving.

End of weekend test: play it five times. Did different characters produce
different stories? Did a failed check lead somewhere interesting?

### 6.2 First week

Turn the scene into a loop.

- A second and third scene, joined by a tiny node map (three locations).
- Money and one more resource (heat, time or stamina).
- Inventory as a list; two items that change checks by tag.
- A simple quest record with stages.
- Save and load of the whole state to one JSON file.
- A debug command to set any flag or stat.
- Data moved out of code into files.

End of week test: someone else plays for ten minutes while you stay silent.
Note where they were confused and where they smiled.

### 6.3 First month

Make one complete, small job.

- The full shape of your core loop once: for a caper, plan, case, do the job,
  get away, split the take.
- Three approaches to the job, each leaning on different skills.
- Growth: experience or a new skill point after the job, and a visible effect.
- Two or three crew members with different abilities and one line of
  personality each.
- The simplest version of your conflict system (section 3.13).
- A validator for IDs and flags.
- Placeholder interface with real layout: location, text, choices, a status
  bar.
- One piece of music and five interface sounds. Even placeholders change how
  it feels.
- Five outside playtests.

End of month decision: is the loop fun enough to repeat for hours? If yes, go
to the vertical slice. If no, change the loop now. Do not add content to a
loop that is not working.

---

## 7. Team, collaborators and assets

### 7.1 Roles

Every role exists on every project. On a small team several are one person;
solo, they are all you.

| Role | Does | Solo minimum |
| --- | --- | --- |
| Design | Rules, systems, balance, content plan | Yes, core |
| Writing | Plot, quests, dialogue, barks, item text, UI text | Yes, core for a narrative RPG |
| Programming | Systems, tools, UI, builds | Yes, or choose a tier where the tool does it |
| Art | Characters, environments, UI, icons, promotional art | Buy, commission, or choose a style you can do |
| Animation | Movement, combat, UI motion | Minimise by tier choice |
| Audio | Music, sound effects, voice direction | Licence music; use libraries for effects |
| UI and UX | Flows, screens, readability, onboarding | Yes; often neglected |
| QA | Test plans, bug tracking, regression | Yes, plus outside testers |
| Production | Schedule, scope, priorities | Yes; a weekly review with yourself |
| Marketing and community | Store page, trailer, social, press, support | Yes; starts months before release |
| Business and legal | Company, contracts, tax, ratings, licences | Yes; get professional advice where money and rights are involved |
| Localisation | Translation, culturalisation, testing | Contract out |

A solo developer's honest strengths decide the tier. A writer who cannot draw
should make a game where writing carries it and art is a strong, simple style.

### 7.2 Working with collaborators

**Artists**

- Send a brief: the purpose, size and format, style references, the character
  notes, a deadline and what rights you need.
- Agree stages: sketch, revised sketch, colour, final. Give feedback at each
  stage, not after the final.
- For portraits, make a style test of two or three before commissioning
  thirty.
- Ask for layered source files.

**Composers and sound designers**

- Give the game's mood, reference tracks, the list of states needing music,
  and target lengths.
- Ask for loops that loop cleanly, and stems if you want layering.
- Agree whether the composer may release a soundtrack.

**Voice actors**

- Voice only when text is final. Re-recording is expensive.
- Provide a script with every line numbered and matched to a file name, plus
  context and direction for each: who they are talking to, how far away, how
  they feel.
- For dialect, send the voice sheet and cast actors who have the accent.
  A put-on accent is noticed.
- Know the rules on union and non-union work and on any use of synthetic or
  cloned voices in your region and on your stores (**verify**; this area is
  changing).
- Record a few lines first as a test.

**For everyone**

- Use a written agreement that states the fee, the schedule, the number of
  revisions, the credit, and exactly what rights transfer or are licensed. Get
  proper legal advice for anything significant.
- Pay on time.
- Credit people in the game.

### 7.3 Asset sources and licensing in outline

| Source | Typical terms (verify each asset's own licence) |
| --- | --- |
| Your own work | Yours |
| Commissioned work | Whatever the contract says. Without a written transfer or licence, rights usually stay with the creator |
| Engine asset stores | Usually licensed for use in games, not for resale as assets; per-seat limits sometimes |
| Free asset sites (for example Kenney, OpenGameArt, itch.io packs) | Vary by asset: public domain dedication, attribution required, share-alike, non-commercial only |
| Creative Commons | CC0: no conditions. BY: credit. BY-SA: credit and share derivatives alike. NC: no commercial use. ND: no changes |
| Stock music and sound libraries | Per-library licence; check that games and trailers are covered |
| Fonts | Often overlooked. Check the licence covers embedding in software |
| AI-generated assets | Legal position and store rules are unsettled and vary; some stores require disclosure (**verify**) |

Keep a **licence register**: a spreadsheet listing every third-party asset,
its source, its licence, the attribution text and proof of purchase. Build the
credits screen from it.

On this project's own material: the scraped character data in `data/` comes
from Wikipedia, Wikiquote and Rotten Tomatoes and describes characters owned
by film rights holders. Use it for study and for deriving types, as in section
3.5. Do not ship its names, descriptions or quotations.

---

## 8. Balancing and testing

### 8.1 Debug tools

Build these in the first month. They repay the time many times over.

| Tool | Does |
| --- | --- |
| **Console** | Type commands in the running game |
| **State inspector** | View and edit any flag, stat, quest stage, inventory |
| **Teleport** | Jump to any location or dialogue node |
| **Quest jumper** | Set any quest to any stage with sensible flags |
| **Time control** | Advance the clock; change game speed |
| **Check forcing** | Make the next check succeed, fail, or roll a chosen number |
| **God mode and resource cheats** | Cannot die; add money, items, experience |
| **Dialogue debug view** | Show node IDs, hidden choices and why each is hidden |
| **Event log** | Scrolling list of bus events |
| **Save anywhere and snapshot** | Capture the exact state for a bug report |
| **Seed display** | Show and set the random seed |
| **Text overlay** | Show string keys in place of text; pseudo-localisation that lengthens strings |

Typical console commands:

```
flag set pawn_shop.alarm_tripped true
quest stage quest.pawn_shop the_job
give item.crowbar 1
money 5000
goto loc.pawn_shop
time +1slot
check force clean
seed 12345
```

Strip or lock these in release builds, or keep them behind a launch option.
Some players enjoy a cheat console; it is your call.

### 8.2 Automated simulation

Because rules are code and content is data, the computer can play the game
thousands of times.

```python
def simulate(encounter_id, party, runs=10000, seed=1):
    rng = random.Random(seed)
    wins = rounds = downs = 0
    for _ in range(runs):
        combat = Combat(load_encounter(encounter_id), clone(party), rng)
        while not combat.over():
            actor = combat.next_actor()
            combat.apply(choose_action(actor, combat))   # the AI plays both sides
        wins += combat.party_won()
        rounds += combat.round
        downs += combat.party_members_down()
    return {"win_rate": wins / runs,
            "avg_rounds": rounds / runs,
            "avg_downed": downs / runs}
```

Uses:

- **Encounter tuning**: target a win rate and length (for example 85 per cent
  wins in 4 to 6 rounds for a standard fight), and flag encounters outside the
  band.
- **Check odds**: tabulate success chance for every skill value against every
  difficulty; look for values where nothing can fail or nothing can succeed.
- **Build comparison**: run each starting build through the same set of
  encounters to find dominant and useless options.
- **Economy**: simulate income and prices across a playthrough to see whether
  the player is broke or rich by the midpoint.
- **Regression**: run the suite on every build; a rule change that moves a
  win rate by 20 points should be noticed the same day.
- **Reachability**: a script that walks every dialogue and quest path and
  reports dead ends, which is section 4.3's validator at larger scale.

Simulation tells you about numbers. It cannot tell you whether something is
fun, clear or fair-feeling. Only people can.

### 8.3 Telemetry

If you collect play data, collect a little, anonymously, with consent, and
within the law where your players are (privacy law applies; **verify** your
obligations). Useful events:

| Event | Tells you |
| --- | --- |
| Session start and end, with build version | Playtime, where people stop |
| Quest stage changes | The funnel: where players drop out |
| Check results with skill and difficulty | Real success rates |
| Deaths and failures with location | Difficulty spikes |
| Choices at major forks | Whether a branch is ever taken |
| Time spent per screen | Confusing menus |
| Settings changed | Which options matter |

For a small game, opt-in analytics during the beta, or simply asking testers
to send their save and log files, is enough.

### 8.4 Playtest protocol

1. **Decide the question** for this test: is onboarding clear, is the first
   job fun, is the middle too hard.
2. **Recruit people who match your players**, and some who do not. Friends are
   too kind; use them last.
3. **Say as little as possible.** "Play as you would at home and think aloud."
   Do not explain, defend or help unless they are stuck for good.
4. **Watch and note**: where they hesitate, misread, sigh, laugh, lean in.
   Record the screen if they agree.
5. **Afterwards ask open questions**: What was that game about? What were you
   trying to do? What was confusing? What would you do next? Would you play on?
6. **Trust behaviour over opinion.** Players are right about where the problem
   is and often wrong about the fix.
7. **Look for patterns.** One person's complaint is a note. Three people's is
   a task.
8. **Test fresh.** Each tester can test onboarding only once. Keep a supply of
   new people.

Schedule: the paper prototype, the digital prototype, the vertical slice, then
every few weeks through production, then a larger round at beta.

### 8.5 Bug triage

Record every bug with: build version, steps to reproduce, what happened, what
should have happened, a save file or seed, and a screenshot.

| Severity | Meaning | Example | Rule |
| --- | --- | --- | --- |
| **Blocker** | Cannot continue or loses progress | Crash on load; quest cannot advance; save corruption | Fix before any build goes out |
| **Major** | Core feature wrong, workaround exists | A skill has no effect; wrong ending plays | Fix before release |
| **Minor** | Noticeable but harmless | Wrong portrait; typo; clipping | Fix if time allows |
| **Polish** | Could be nicer | Animation timing; wording | Batch for a polish pass |

Also score **frequency** (everyone, some, rare). A rare blocker outranks a
common typo, but a common minor bug in the first ten minutes outranks a rare
major one in an optional corner. Close to release, ask of every fix whether it
is riskier than the bug.

---

## 9. UX for RPGs

### 9.1 Onboarding

- **Play within a minute.** Lore and long character creation wait.
- **Teach by doing, one thing at a time**, in the order the player needs it:
  move, talk, make a check, see a consequence, open the inventory.
- **Make the first check low-stakes and the first failure interesting**, so
  the player learns that failing is part of play.
- **Introduce systems when they first matter**, not in a block at the start.
- **Let tutorials be skipped and re-read.** Keep a help section.
- **The first fifteen minutes should contain the whole core loop once**, in
  miniature.
- **Test onboarding on new people constantly.** It is the part you can no
  longer see.

### 9.2 Character creation

| Approach | For | Against |
| --- | --- | --- |
| **Pre-made protagonist** | Strong voice; no up-front decisions; cheapest | Less ownership |
| **Pick a background or archetype** | Fast; meaningful; easy to balance | Limited |
| **Quiz or prologue choices** | Creation is play; choices have context | Hard to see what you are getting |
| **Point-buy with presets** | Depth for those who want it, speed for those who do not | More UI and balance work |
| **Full builder** | Maximum expression | Players choose blind before knowing the game; widest balance problem |

Rules:

- **Explain every stat by what it lets you do**, in plain words, with an
  example. "Nerve: holding steady under threat. Used to face people down and
  to keep quiet in an interview room."
- **Offer a recommended build** and a "start now" button.
- **Show consequences** as choices are made (derived values update live).
- **Allow some respecification** early, or let the first hour finalise the
  build.
- **Avoid trap options.** If a skill is rarely tested, cut it or fold it into
  another.

### 9.3 Inventory

- Sort and filter by category; search if the list is long.
- Compare with what is equipped, showing differences in green and red **and**
  with plus and minus signs.
- Show why an item cannot be used.
- Make quest items impossible to lose and separate from the rest.
- Mark new items until viewed.
- Keep selling safe: confirm for valuable items, buy-back for mistakes.
- Minimise clicks for common actions (use, equip, give to a crew member).

### 9.4 Dialogue

- Readable type, generous line spacing, a line length of roughly 50 to 75
  characters.
- The speaker's name and, if you have them, portrait, always visible.
- Text appears at a speed the player controls; one press shows the whole line.
- **A log** of what has been said, scrollable.
- Number the choices and accept number keys.
- Mark choices that test a skill, that have been used, that end the
  conversation, and that start a fight. Decide whether to show odds.
- Never hide which choices are available because of a skill without some sign
  that something is locked, unless hiding it is the point.
- Keep choice text short and honest: the line spoken should match what the
  player expected from the choice text.
- Auto-advance and skip-seen options for replays.

### 9.5 Journal and quest log

- Written **in the game's voice**, updated at each stage, and stating plainly
  what the player knows and what they might do next.
- Active, completed and failed quests in separate lists.
- Optional objectives marked as optional.
- A place for **facts and people**: who is who, what you know about them.
  Investigation and caper games depend on it.
- Decide how much to steer: an explicit marker, a named place, or only what
  characters said. Offer it as a setting if you can.
- A recap on loading ("Previously...") is cheap and valued.

### 9.6 Map

- Show where you are, where you can go, and what it will cost in time or
  risk.
- Mark discovered and undiscovered places differently.
- Icons for quest-relevant places; a legend.
- Fast travel to known safe places, unless travel is the game.
- For a node map, the map is the main screen. Make it attractive and
  informative: time of day, heat by district, who is where if known.

### 9.7 Feedback and juice

Every action needs a visible and audible response.

| Moment | Feedback |
| --- | --- |
| A check | The roll shown, the breakdown, a distinct sound for each outcome grade, a short pause before the result |
| Gaining or losing money, heat, reputation | The number ticks; an icon flashes; a small sound |
| A flag-driven callback | A subtle marker that a past choice mattered ("Vi remembers that") if your game wants players to notice |
| Levelling or learning | A moment of ceremony |
| Entering danger | Music shift, colour shift, interface tightening |
| Error or disallowed action | A soft negative sound and a reason in words |
| Saving | A brief, unmistakable confirmation |

Small motion (easing, a slight scale on press), sound on every interaction and
consistent timing do more for perceived quality than extra content. Provide
options to reduce motion and flashing.

---

## 10. Writing at scale

### 10.1 Word budgets

Know the size before you write it. Rough figures from common experience, not
measured data:

| Game | Words |
| --- | --- |
| Short interactive fiction | 10,000 to 40,000 |
| Small narrative RPG (3 to 6 hours) | 40,000 to 120,000 |
| Mid-size indie RPG (15 to 30 hours) | 150,000 to 400,000 |
| Large dialogue-heavy RPG | 500,000 to over a million |

A player reads perhaps 200 to 250 words a minute and sees only part of a
branching script on one playthrough, often a third to a half. So a four-hour
game that is mostly reading may need 60,000 to 100,000 words written.

Budget **per unit**, then multiply:

| Unit | Words (typical) |
| --- | --- |
| Main conversation | 600 to 1,500 |
| Minor conversation | 150 to 400 |
| Quest (all text) | 2,000 to 6,000 |
| Location description set | 100 to 300 |
| Item description | 15 to 40 |
| Journal entry | 30 to 80 |
| Bark | 3 to 12 |
| Ending slide | 40 to 100 |

Then measure your own speed: finished, edited, implemented words per week over
a month. Divide. That is your schedule, and it is usually the moment a project
gets cut to a sensible size.

### 10.2 The cost of branching

A choice that splits the story in two and never rejoins doubles everything
after it. Three such choices mean eight versions. Nobody can afford that, so
use structures that give the feeling of consequence at manageable cost (file
02 covers them in detail):

| Technique | Cost | Effect |
| --- | --- | --- |
| **Branch and bottleneck** | Low | Paths differ within a scene and rejoin |
| **State, not branch** | Low | Choices set flags; later text varies by line or paragraph |
| **Callbacks** | Low | A later character mentions what you did |
| **Variant scenes** | Medium | A scene exists in two or three versions |
| **Gated content** | Medium | Some scenes only for certain builds or histories |
| **Parallel approaches** | Medium | One objective, three routes, same result state |
| **Delayed consequence** | Low to medium | An early choice changes one late thing |
| **Ending assembly** | Low | The ending is built from independent slides, one per thread |
| **True fork** | High | Different second half. Use once at most |

Track the cost: your validator's report should show how many words sit behind
each condition, so you know how much of your writing most players will never
see.

### 10.3 Barks

Barks are short lines triggered by events: spotted, hit, idle, door opened,
job going wrong. They are the cheapest way to give characters presence.

| Field | Example |
| --- | --- |
| Speaker | `npc.mo` |
| Trigger | `check.resolved` |
| Condition | `skill == lockpick and outcome == failure and actor == pc` |
| Line | "Take your time. It's only a ten-year stretch." |
| Weight | 2 |
| Cooldown | 120 seconds |
| Once per game | no |

Rules:

- Write at least five variants for anything that fires often; a line heard
  for the tenth time turns from charm to irritant.
- Add cooldowns and never repeat the last line used.
- Layer the conditions, most specific first: a line for this exact situation,
  then one for this character in general, then a generic one.
- Let barks reflect state (injured, drunk, loyal, sulking). It reads as
  personality.
- Keep them short enough to read at a glance or hear without stopping play.

### 10.4 Voice consistency

A large script is written over months, often by several people, and voices
drift. Controls:

- **A voice sheet for every speaking character**, using the template in
  `docs/dialect/06_comparison_and_craft.md` (section 5.1): variety, three
  sound cues, three grammar cues, address terms, tag, pet words, what they
  never say, swearing, tempo, behaviour under pressure.
- **The dialect reference as the rule book**:
  `docs/dialect/01_east_end_sounds_and_grammar.md` and
  `02_east_end_lexicon.md` for London voices, `04_queens_english.md` for the
  upper-class register, `05_cotswold_countryside.md` for rural ones, and
  `03_east_end_style_and_voices.md` for speech acts such as threats and deals.
- **A style guide for the game**: tense and person of narration, spelling
  conventions for dialect (the table in file 06, section 6.1), how swearing is
  handled, formatting of thoughts and actions, British spelling.
- **Automated checks**: a script that flags a character using words on their
  "never says" list, or slang marked as wrong for their birth decade, or a
  sound-cue spelling that is not one of their three.
- **Read aloud**, or have the lines read by text-to-speech, in character
  order: all of one character's lines in sequence. Drift is obvious that way.
- **One editor** passes over everything at the end.
- **A line database** searchable by speaker, so a writer can see everything a
  character has already said before adding more.

---

## 11. Release

Everything in this section about fees, revenue shares, requirements and
processes is from memory and changes. **Verify current terms and fees** with
each platform before planning around them.

### 11.1 Platforms

| Platform | Reach and character | Entry (verify) | Notes |
| --- | --- | --- | --- |
| **itch.io** | Small, indie-friendly audience; good for free games, jams, demos and early builds | Free to publish; you choose the revenue share given to the site | Fastest and simplest. Hosts web builds. Little discovery beyond your own promotion |
| **Steam** | Largest PC audience | A one-off fee per game; a revenue share taken from sales; a review and a waiting period before release | Wishlists before launch matter greatly; demo events and festivals; refund policy affects very short games |
| **GOG, Epic Games Store** | Curated or negotiated | By application or agreement | Worth an approach once the game is proven |
| **Consoles** (Nintendo, PlayStation, Xbox) | Large, committed audiences | Developer programme approval, development hardware, certification testing | Engine export support varies; many small teams use a porting partner or publisher |
| **Mobile** (iOS, Android) | Huge, hard to be seen in | Developer account fees; store revenue share; review | Premium narrative games can work; interface must be rebuilt for touch; rules on payments are strict |
| **Web** | Zero install; good for text games and demos | Hosting | Limited performance and storage; saves need care |

For a first small RPG: itch.io first for feedback, then Steam if the game
justifies it.

### 11.2 Store page

The page is the product for most people who ever see your game.

- **Capsule art** (the small banner): readable at thumbnail size, title
  legible, one clear image. Worth paying an artist for.
- **Trailer**: gameplay within the first few seconds; 30 to 60 seconds; show
  the core loop; sound matters.
- **Screenshots**: five or more, each showing a different thing, with the
  interface visible so people can tell what kind of game it is.
- **Short description**: genre, hook and what the player does, in two
  sentences.
- **Long description**: features as player actions, not adjectives.
- **Tags and genre**: accurate. They drive who is shown the page.
- **Languages, controller support, accessibility features**: listed honestly.
- Put the page up as soon as you have art and a trailer you are not ashamed
  of, months before release, to gather wishlists.

### 11.3 Demos

A demo is your vertical slice with a clean ending and a prompt to wishlist.
Keep it to 20 to 45 minutes, make it the best section, let saves carry into
the full game if you can, and enter the store's demo events (**verify** how
they currently work). Watch demo players: it is the largest playtest you will
get before launch.

### 11.4 Pricing

- Look at ten comparable games of similar length, quality and genre, and
  price among them.
- Underpricing signals low quality and leaves no room for discounts;
  discounts are when many sales happen.
- A modest launch discount is common.
- Regional pricing is offered by stores; use their suggestions unless you
  have reason not to.
- Work the sum backwards: after the store's share, sales taxes, refunds and
  your own taxes, a developer often keeps roughly half of the list price or
  less (a rough rule of thumb, not a quoted figure). Know how many copies you
  need.

### 11.5 Ratings

Stores and regions use age ratings: PEGI in Europe, ESRB in North America,
others elsewhere, and a questionnaire-based system (IARC) on several digital
stores (**verify** what each of your platforms requires). A crime game should
expect questions on violence, strong language, drugs, gambling and criminal
techniques. Answer accurately; a wrong rating can get a game pulled. Console
releases generally need formal ratings.

### 11.6 Marketing basics

- **Start when the game is recognisable**, not when it is finished. A year of
  quiet building of interest beats a launch-week shout.
- **Know the hook**: one sentence a stranger would repeat. "A heist RPG where
  your crew talk more than they shoot" is a hook; "an RPG with deep systems"
  is not.
- **Show, regularly**: short clips and images of things happening. For a text
  game, show the lines, the choices and the consequences.
- **Go where your players already are**: communities for the genre, for
  interactive fiction, for the setting.
- **A press kit**: description, fact sheet, screenshots, trailer, logo,
  contact, in one downloadable place.
- **Streamers and reviewers**: send keys with a short personal note to people
  who cover similar games, a few weeks before release.
- **Festivals and showcases**: online and physical; many are free to apply.
- **A mailing list** you own, as well as any social platform you do not.
- **Count wishlists**, not likes. They are the nearest thing to a forecast,
  though the conversion rate varies widely.

### 11.7 Community

- One place for discussion (the store forum, a chat server) that you actually
  read.
- Answer bug reports quickly and plainly; say what will and will not be fixed.
- Publish patch notes.
- Decide your stance on mods and say so; data-driven games are naturally
  moddable, which can extend a game's life.
- Be clear about content: a game using slurs in period or character voice
  (see the ⚠ marks in `docs/dialect/`) should say so on the store page and
  handle it with care in the writing.
- Set and keep boundaries. A solo developer cannot be on call for a
  community.

---

## 12. Timelines, risks, mistakes

### 12.1 Three example scopes

Estimates for part-time work (about ten hours a week) unless stated. They are
illustrative and assume the skills are in place; add learning time.

**A. Interactive fiction caper, solo.** 30,000 to 50,000 words, about 90
minutes of play, Ink or Twine, a few illustrations.

| Phase | Weeks |
| --- | --- |
| Concept and paper prototype | 2 |
| Prototype (one job) | 3 |
| Outline and voice sheets | 2 |
| Writing and scripting | 14 |
| Art, sound, interface | 4 |
| Testing and revision | 4 |
| Release preparation | 2 |
| **Total** | **about 31 weeks** |

**B. Text-first crew RPG, solo plus contractors.** Node-map city, crew
management, six jobs with three approaches each, 80,000 to 100,000 words,
portraits and music commissioned, Godot or Ren'Py, about five hours.

| Phase | Weeks |
| --- | --- |
| Concept, paper prototype | 3 |
| Digital prototype | 5 |
| Pipeline and tools | 3 |
| Vertical slice | 8 |
| Pre-production | 3 |
| Production | 34 |
| Alpha to beta | 12 |
| Release preparation and launch | 6 |
| **Total** | **about 74 weeks (roughly 18 months)** |

**C. 2D isometric RPG, team of four, full-time.** Explorable maps, tactical
combat, 150,000 words, original art and score, about 15 hours.

| Phase | Months |
| --- | --- |
| Concept and prototypes | 3 |
| Vertical slice | 5 |
| Pre-production | 2 |
| Production | 16 |
| Alpha to beta | 5 |
| Release candidate, certification, launch | 2 |
| **Total** | **about 33 months** |

Add a quarter to a half again for contingency. Projects of type C frequently
run four years.

### 12.2 Risk table

| Risk | Likelihood | Impact | Early sign | Mitigation |
| --- | --- | --- | --- | --- |
| Scope too large | Very high | Fatal | Content list keeps growing; slice took twice as long as planned | Size from slice timings; cut at pre-production; core, supports, nice, cut |
| Core loop not fun | High | Fatal | Testers polite but do not ask to continue | Paper and digital prototypes; change the loop before adding content |
| Burnout or loss of motivation | High | Fatal solo | Weeks without a build | Sustainable hours; small milestones; show work regularly |
| Branching explosion | High | High | Word count per player-hour climbing | State and callbacks over forks; track unseen words |
| Late art or audio | Medium | Medium | Briefs vague; no stage reviews | Clear briefs, staged delivery, placeholders that are shippable |
| Save incompatibility after patches | Medium | High | No version field; no migration tests | Version and migrate from the first build |
| Flag and quest logic bugs | High | High | "Stuck" reports | Flag registry; validator; reachability walks |
| Engine or tool change of terms | Low to medium | High | Vendor announcements | Prefer open tools where it suits; keep content in portable data |
| Key person leaves | Medium (teams) | High | Knowledge in one head | Documentation; shared repository; written agreements |
| Performance on target hardware | Medium | Medium | Never tested on low-end machines | Test on the weakest target monthly |
| Rights problem (assets, likeness, source material) | Low to medium | Fatal | Unlicensed placeholders; borrowed names | Licence register; original characters; legal check before release |
| Online dependency (LLM or server) fails or costs too much | Medium if used | High | Costs per session unknown | Offline fallback; cost cap; do not put state in the model |
| Nobody hears about it | High | High | No wishlists three months before launch | Start showing early; demo; press kit; festivals |
| Launch bugs | High | Medium | Skipped full playthroughs | Release candidate discipline; a patch day planned |

### 12.3 Common mistakes and fixes

| Mistake | Fix |
| --- | --- |
| Starting with the dream game | Make something finishable in months first |
| Building an engine or framework before a game | Build the game; extract tools when you repeat yourself |
| Writing lore before a playable loop | Prototype the loop; write the world the loop needs |
| Hard-coding content | Move it to data in the first week |
| No stable IDs | Introduce IDs and a registry before content grows |
| Saving added late | Single state object and save and load in the prototype |
| Text embedded in code | String table from the start |
| Many systems, each shallow | Fewer systems that interact |
| Stats that are never tested | Audit: every stat must appear in checks throughout the game |
| Checks with one useful outcome | Define content for every outcome grade |
| Combat as the only verb | Give talking, sneaking and preparing equal mechanical weight |
| Balancing by feel only | Simulate, then playtest |
| Testing only yourself | Fresh outside testers at every milestone |
| Polishing early content repeatedly | Finish the whole game roughly, then polish in passes |
| Adding features after alpha | Write them down for a sequel |
| Ignoring UI until the end | Real layouts in the first month |
| Dialect so heavy it cannot be read | Three cues per character; light-spelling option |
| All characters equally witty | Voice sheets; differentiate on tempo, density and humour type |
| Using real or existing characters and lines | Derive archetypes; write original people |
| Marketing starting at launch | Store page and regular showing months ahead |
| No backups | Remote repository; test a restore |
| Never finishing | Fix a date, cut to fit, ship |

### 12.4 Final checklist

**Before production**

- [ ] One-page concept with pillars and a two-sentence pitch
- [ ] Tier and tool chosen for reasons you can state
- [ ] Core loop proven on paper and on screen
- [ ] Feature list sorted into core, supports, nice, cut
- [ ] Vertical slice complete and timed
- [ ] Full content list sized from slice timings
- [ ] Data formats, IDs, flag registry and naming conventions written down
- [ ] Validator and one-command build working
- [ ] Save and load working, versioned
- [ ] Voice sheets for every speaking character; style guide
- [ ] Licence register started

**Before alpha**

- [ ] Every system implemented
- [ ] Game completable start to finish
- [ ] Debug tools in place
- [ ] Combat or conflict simulation in the build
- [ ] String table complete in the base language

**Before beta**

- [ ] All content final
- [ ] Balance pass from simulation and playtests
- [ ] Onboarding tested on new players
- [ ] Accessibility options implemented and tested
- [ ] Controller, keyboard and mouse all working if supported
- [ ] Performance target met on the weakest target machine
- [ ] Save migration tested from older builds

**Before release**

- [ ] No known blockers; majors fixed or consciously accepted
- [ ] Full playthrough on each platform from a clean install
- [ ] Credits complete and licences honoured
- [ ] No third-party names, text or assets you lack rights to
- [ ] Age rating obtained where required
- [ ] Store page, capsule, trailer, screenshots, description live
- [ ] Demo available
- [ ] Press kit and keys sent
- [ ] Price and launch discount set
- [ ] Support contact and bug-report route published
- [ ] Backup of the release build and its source tagged in version control
- [ ] A patch window planned for the first week

**After release**

- [ ] Critical fixes shipped
- [ ] Patch notes published
- [ ] Post-mortem written: what took longest, what you would cut, what worked
- [ ] Rest taken before deciding what is next
