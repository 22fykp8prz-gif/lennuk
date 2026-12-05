# Video-game RPGs: genres and systems

A map of the video-game RPG field: where it came from, the kinds that exist, and
the systems each is assembled from, with a guide to choosing among them.
For the build process see file 04; for systems in implementation depth see file 07.

**How to read this.** Dates, team sizes and effort figures are approximate and
from general knowledge; treat them as orders of magnitude. Anything marked
**(unsure)** should be checked before you rely on it. Games are named only as
well-known examples of a type. Nothing here is a plan to recreate any of them.
Invented examples use an original London crime caper as the running theme.

---

## 1. Where the computer RPG came from

The video-game RPG is a set of ideas inherited from tabletop play and then
reshaped by what computers are good at (arithmetic, simulation, spectacle) and
bad at (improvising, judging intent).

### 1.1 Lineage of ideas

| Period (approx.) | What appeared | The idea that lasted |
| --- | --- | --- |
| Mid-1970s | Tabletop *Dungeons & Dragons*; within a year or two, unofficial dungeon games on university mainframes (the PLATO system) **(dates unsure)** | A character is a set of numbers that grow; the computer can be the referee |
| Late 1970s | Text adventures and the first MUDs (multi-user dungeons) on networks | A world described in words; many players in one persistent place |
| Around 1980 | *Rogue* and its descendants | Procedural dungeons, permanent death, turn-based grid play |
| Early 1980s | *Wizardry* and *Ultima* on home computers | Two lasting templates: the first-person party dungeon crawl, and the top-down open world with towns, talk and morality |
| Mid-1980s | Japanese studios adapt those templates for consoles: *Dragon Quest*, then *Final Fantasy* | Menu-driven turn-based combat, a fixed cast, a linear authored story, accessibility for a pad |
| Late 1980s to early 1990s | "Gold Box" licensed games, *Ultima VII*, *Ultima Underworld*, tactical titles such as *Fire Emblem* | Tactical positioning; simulated worlds with schedules; first-person 3D immersion |
| Mid to late 1990s | *Diablo*; *Fallout*; *Baldur's Gate*; *Final Fantasy VII*; *Pokémon*; *Ultima Online* and *EverQuest* | Click-driven action with random loot; reactive writing and skill checks in dialogue; real-time-with-pause; cinematic presentation; collecting; the commercial MMO |
| Around 2000 | *Deus Ex*, *System Shock 2*, *Planescape: Torment* | The immersive sim (several solutions to every problem); the RPG as a novel you argue with |
| 2000s | *Morrowind* and *Oblivion*; *Knights of the Old Republic* and *Mass Effect*; *World of Warcraft*; *The Witcher* | The 3D open world; the cinematic dialogue wheel and companion relationships; the theme-park MMO; morally grey choices with delayed consequences |
| Around 2010 | *Demon's Souls* and *Dark Souls*; *Skyrim*; mobile free-to-play RPGs | Difficulty and obscurity as design; the open world as mass entertainment; gacha monetisation |
| 2010s | Crowdfunded isometric revival (*Pillars of Eternity*, *Divinity: Original Sin*, *Wasteland 2*); *Undertale*; *Stardew Valley*; *Slay the Spire*; *The Witcher 3*; *Persona 5* | Small teams can make RPGs; combat can be optional or subverted; life-sim and deck-building fuse with RPG progression |
| Late 2010s to now | *Disco Elysium*; *Hades*; *Genshin Impact*; *Elden Ring*; *Baldur's Gate 3*; *Citizen Sleeper* | The no-combat dialogue RPG; narrative woven into roguelite runs; live-service open worlds; tabletop rules presented with film-level production; dice-and-clock games taken straight from modern tabletop design |

### 1.2 Six tensions that run through the whole history

Every subgenre is a position on these. Knowing where you stand on each is most
of a design brief.

| Tension | One end | Other end |
| --- | --- | --- |
| **Authored vs simulated** | A written story you move through | A rule-driven world that produces stories |
| **Character skill vs player skill** | The sheet decides whether you hit | Your hands decide whether you hit |
| **Fixed protagonist vs blank slate** | You play a named person with a past | You invent someone and the world adapts |
| **Breadth vs depth** | A huge map lightly reactive | A small place that notices everything |
| **Numbers shown vs hidden** | Every modifier visible | You feel it without seeing it |
| **Abstraction vs embodiment** | Menus, maps, text | A body in a space |

---

## 2. The subgenres

Each entry gives the same fields so they can be compared. "Team" is the rough
size that typically ships a competent example; exceptions exist in both
directions.

### 2.1 Classic party-based CRPG

| | |
| --- | --- |
| **Defining features** | You create or recruit a party of four to six; rules derived from a tabletop system; classes, spells, equipment in depth |
| **Core loop** | Explore, fight an encounter, loot, rest, level up, return to town |
| **Typical systems** | Full character creation, classes, large spell and item lists, encounter design, resting, party formation |
| **Camera and control** | Isometric or top-down; mouse-driven; or first-person grid in older examples |
| **Combat** | Turn-based or real-time-with-pause, tactical |
| **Story delivery** | Text dialogue, quest log, companion banter, books and notes |
| **Team and scope** | 20 to 100+; 40 to 100 hours of content |
| **Good at** | Tactical depth, build variety, long campaigns |
| **Bad at** | Onboarding; a lot of rules before any fun |
| **Examples** | *Baldur's Gate* series, *Icewind Dale*, *Pathfinder: Kingmaker*, *Pillars of Eternity* |

### 2.2 Isometric narrative CRPG

| | |
| --- | --- |
| **Defining features** | Same view as above, but writing and reactivity lead; skills open dialogue routes; fewer, more meaningful fights |
| **Core loop** | Arrive somewhere, talk to everyone, find the angles, resolve the situation one of several ways |
| **Typical systems** | Skill checks in dialogue, reputation, flags and consequences, small party with opinions |
| **Camera and control** | Isometric, point-and-click |
| **Combat** | Turn-based, often avoidable |
| **Story delivery** | Very large amounts of text; branching dialogue; ending slides that report consequences |
| **Team and scope** | 5 to 40; 15 to 60 hours |
| **Good at** | Choice and consequence, character voice, replay |
| **Bad at** | Cost of words: every branch must be written and tested |
| **Examples** | *Fallout* and *Fallout 2*, *Planescape: Torment*, *Arcanum*, *Tyranny*, *Wasteland 3* |

### 2.3 Dialogue-first RPG with no combat

| | |
| --- | --- |
| **Defining features** | No separate combat mode. Every conflict, including violence, is resolved through dialogue and skill checks |
| **Core loop** | Talk, check a skill, live with the result, learn something that opens new talk |
| **Typical systems** | Many skills that are also voices or perspectives; dice checks with visible odds; a thought or belief system; time pressure; clocks |
| **Camera and control** | Isometric or 2D scenes; point-and-click; sometimes pure text with illustrations |
| **Combat** | None as a mode |
| **Story delivery** | Text, heavily voiced or not at all; the interface is the script |
| **Team and scope** | 1 to 30; 5 to 30 hours |
| **Good at** | Voice, interiority, tone, political and social themes; cheap to build systems for |
| **Bad at** | Players who want to master a mechanical skill; the writing has to carry everything |
| **Examples** | *Disco Elysium*, *Citizen Sleeper*, *Pentiment*, *Roadwarden*, *Sunless Sea* (in part) |

This is the nearest established home for a register-driven crime caper.

### 2.4 Japanese-style RPG

Three branches share a root: an authored cast, a linear or lightly branching
story, and combat as a separate, staged mode.

| | Turn-based | Active-time and hybrids | Modern action |
| --- | --- | --- | --- |
| **Defining features** | Menu commands, strict turns, elemental weaknesses | A timer fills per character; pressure to act | Real-time combat with party members on AI or switchable |
| **Core loop** | Town, world map or dungeon, random or visible encounters, boss, story scene | Same | Hub, combat arena or open zone, boss, story scene |
| **Typical systems** | Fixed party with roles, equipment tiers, job or class systems, status effects | Same, plus timing and interruption | Combos, dodges, cooldowns, character swapping |
| **Camera and control** | Top-down or third-person exploration; separate battle screen; pad | Same | Third-person action; pad |
| **Story delivery** | Cutscenes, portrait dialogue, set-piece chapters | Same | Cinematic cutscenes, voiced |
| **Team and scope** | 1 (in RPG Maker) to hundreds | Dozens to hundreds | Hundreds |
| **Good at** | Pacing an authored story; clear readable combat; a loved cast | Tension | Spectacle |
| **Bad at** | Player agency over the plot; grind if tuned badly | Complexity | Cost |
| **Examples** | *Dragon Quest*, *Persona* series, *Octopath Traveler*, *Chained Echoes* | *Final Fantasy IV* to *IX*, *Chrono Trigger* | *Final Fantasy XVI*, *Tales of* series, *Xenoblade Chronicles*, *Ni no Kuni* |

Subtypes worth knowing: the **social-sim JRPG** (*Persona*: calendar, school
life and relationships alternating with dungeons) and the **indie
turn-based** revival built in general engines or RPG Maker (*Undertale*, *OMORI*,
*Sea of Stars*).

### 2.5 Tactical or strategy RPG

| | |
| --- | --- |
| **Defining features** | Battles on a grid or free-movement map; a squad of named units who level, equip and can be lost |
| **Core loop** | Briefing, deploy, battle, rewards and levelling, story scene, manage the roster |
| **Typical systems** | Grid movement, cover or terrain, classes and promotions, unit relationships, permadeath (often optional), a base or camp |
| **Camera and control** | Isometric or top-down; cursor-driven |
| **Combat** | Turn-based, positional |
| **Story delivery** | Between-battle scenes; support conversations between units |
| **Team and scope** | 3 to 100+ |
| **Good at** | Meaningful positioning; attachment to units; contained level design |
| **Bad at** | Exploration and free roaming; long battles tire players |
| **Examples** | *Fire Emblem*, *Final Fantasy Tactics*, *XCOM* (RPG-adjacent), *Triangle Strategy*, *Wildermyth*, *Battle Brothers* |

### 2.6 Action RPG and loot-driven ARPG

| | Character action RPG | Loot-driven ARPG |
| --- | --- | --- |
| **Defining features** | Real-time combat where both reflexes and stats matter; a build | Click or stick to kill crowds; randomised gear with rarity tiers; the build is the game |
| **Core loop** | Explore, fight, upgrade, face a boss | Kill, loot, compare, equip, push to harder content |
| **Typical systems** | Dodge, block, stamina, skill trees, gear | Affix-based loot, skill gems or runes, endgame maps, seasons, trading |
| **Camera and control** | Third-person; pad or mouse and keyboard | Isometric; mouse or twin-stick |
| **Story delivery** | Cutscenes and quests | Thin; told in passing |
| **Team and scope** | 20 to hundreds | 5 to hundreds; long tail of content |
| **Good at** | Feel, immediacy | Compulsion, replay, co-op |
| **Bad at** | Narrative choice | Story, pacing, endings |
| **Examples** | *The Witcher 3* (also open-world), *Dragon's Dogma*, *Nier: Automata*, *Kingdom Hearts* | *Diablo* series, *Path of Exile*, *Grim Dawn*, *Torchlight*, *Last Epoch* |

### 2.7 Soulslike

| | |
| --- | --- |
| **Defining features** | Demanding, deliberate melee; stamina; death drops your currency where you fell; checkpoints that reset enemies; story told through places and item descriptions |
| **Core loop** | Push into unknown ground, learn enemy patterns, die, recover what you dropped, reach the next checkpoint, beat a boss |
| **Typical systems** | Stamina combat, levelling by spending a single currency, weapon upgrade paths, interconnected level design with shortcuts, asynchronous multiplayer |
| **Camera and control** | Third-person, lock-on; pad |
| **Story delivery** | Environmental, oblique, sparse dialogue |
| **Team and scope** | 10 (2D) to hundreds |
| **Good at** | Mastery, atmosphere, level design, memorable bosses |
| **Bad at** | Accessibility; talkative characters; comedy of manners |
| **Examples** | *Dark Souls*, *Bloodborne*, *Elden Ring* (open-world variant), *Hollow Knight* and *Salt and Sanctuary* (2D), *Lies of P* |

### 2.8 Open-world RPG

| | |
| --- | --- |
| **Defining features** | One large continuous map; go anywhere; main quest plus a great deal of optional content |
| **Core loop** | See something on the horizon, go to it, find a quest or a dungeon, get a reward, get distracted on the way back |
| **Typical systems** | Fast travel, map markers, radiant or generated quests, factions, crafting, stealth, crime and guards, mounts or vehicles, day and night |
| **Camera and control** | First- or third-person |
| **Combat** | Real-time action, stat-influenced |
| **Story delivery** | Quests, voiced dialogue, environmental detail, books |
| **Team and scope** | 100 to 1,000+; the most expensive kind |
| **Good at** | Freedom, wandering, the player's own stories |
| **Bad at** | Pacing, urgency, consistent quality; reactivity spread thin |
| **Examples** | *The Elder Scrolls* series, *Fallout 3* onward, *The Witcher 3*, *Cyberpunk 2077*, *Kingdom Come: Deliverance*, *Gothic* (small-map ancestor) |

### 2.9 Immersive sim

| | |
| --- | --- |
| **Defining features** | First-person; dense levels; consistent simulated rules; every objective has several routes (force, stealth, talk, hack, climb) |
| **Core loop** | Survey the space, pick an approach from your build, improvise when the simulation surprises you |
| **Typical systems** | Stealth with light and sound, hacking, physics, AI with senses and states, augmentations or skills, readable notes and emails |
| **Camera and control** | First-person |
| **Combat** | Real-time, optional |
| **Story delivery** | Level detail, overheard talk, documents, some dialogue choice |
| **Team and scope** | 5 (lo-fi) to hundreds |
| **Good at** | Player ingenuity; heists and infiltration |
| **Bad at** | Selling itself; systemic bugs; cost of interlocking systems |
| **Examples** | *Deus Ex*, *System Shock 2*, *Dishonored*, *Prey* (2017), *Thief* (stealth ancestor), *Gloomwood*, *Cruelty Squad* |

### 2.10 Roguelike and roguelite RPGs

| | Traditional roguelike | Roguelite |
| --- | --- | --- |
| **Defining features** | Procedural levels, turn-based on a grid, permanent death, no carry-over | Runs with permanent death, plus progress that persists between runs |
| **Core loop** | Descend, manage scarce resources, die, start again knowing more | Run, die, spend what you earned, run again stronger and wiser |
| **Typical systems** | Item identification, hunger, complex interactions | Meta-progression, unlocks, build drafting each run, hub with characters |
| **Camera and control** | Top-down; keyboard | Any |
| **Story delivery** | Emergent, minimal | Drip-fed between runs through hub conversations |
| **Team and scope** | 1 to 10 | 1 to 50 |
| **Good at** | Replay from little content; systems depth | The same, with a story |
| **Bad at** | Authored narrative; first-hour clarity | Padding through meta-grind if tuned badly |
| **Examples** | *NetHack*, *Angband*, *Caves of Qud*, *Dungeon Crawl Stone Soup* | *Hades*, *Darkest Dungeon*, *Dead Cells*, *Moonlighter* |

### 2.11 Dungeon crawler and "blobber"

| | |
| --- | --- |
| **Defining features** | First-person view through a grid of corridors; the whole party moves as one unit ("blob") |
| **Core loop** | Map the level, survive fights and traps, find the stairs, return to town to resupply |
| **Typical systems** | Party creation, grid movement, automap, traps and secrets, resource attrition |
| **Camera and control** | First-person, step movement |
| **Combat** | Turn-based menus, or real-time on a grid |
| **Story delivery** | Sparse text |
| **Team and scope** | 1 to 30 |
| **Good at** | Tension through attrition; cheap level construction |
| **Bad at** | Character and dialogue; modern expectations of movement |
| **Examples** | *Wizardry*, *Eye of the Beholder*, *Etrian Odyssey*, *Legend of Grimrock* |

### 2.12 MMORPG

| | |
| --- | --- |
| **Defining features** | Thousands of players in a persistent shared world; a character you keep for years |
| **Core loop** | Quest and level; then group content (dungeons, raids, player-versus-player) on a weekly cycle; chase gear |
| **Typical systems** | Classes and roles (tank, healer, damage), guilds, auction house, crafting, instancing, seasons and expansions |
| **Camera and control** | Third-person; hotbars |
| **Combat** | Real-time with cooldowns, or action |
| **Story delivery** | Quest text, voiced scenes, world events |
| **Team and scope** | Hundreds, plus live operations indefinitely |
| **Good at** | Social play, long-term identity |
| **Bad at** | Consequence (the world cannot change for one player); cost and risk are extreme |
| **Examples** | *Ultima Online*, *EverQuest*, *World of Warcraft*, *Final Fantasy XIV*, *RuneScape*, *EVE Online* (sandbox variant) |

Not a realistic target for a small team. Listed so its vocabulary makes sense.

### 2.13 Gacha and mobile RPG

| | |
| --- | --- |
| **Defining features** | Characters or gear obtained by randomised draws bought with premium currency; short sessions; daily tasks |
| **Core loop** | Log in, spend stamina on stages, collect materials, upgrade the roster, pull for new characters |
| **Typical systems** | Rarity tiers, duplicate fusion, energy timers, events, battle passes, auto-battle |
| **Camera and control** | Touch; portrait or landscape |
| **Story delivery** | Visual-novel style chapters between stages |
| **Team and scope** | 20 to hundreds, plus live operations |
| **Good at** | Revenue; large casts; regular content |
| **Bad at** | Endings; fairness; regulated in some countries because of the random purchases **(verify current rules)** |
| **Examples** | *Fate/Grand Order*, *Genshin Impact* (open-world hybrid), *Honkai: Star Rail*, *Arknights* (tower-defence hybrid) |

### 2.14 Monster-collecting

| | |
| --- | --- |
| **Defining features** | You catch, raise and battle a team of creatures; the creatures are the party and the loot |
| **Core loop** | Explore a route, catch, train, beat a gatekeeper, reach new creatures |
| **Typical systems** | Type match-ups, evolution, breeding or fusion, trading, a collection index |
| **Camera and control** | Top-down or third-person |
| **Combat** | Turn-based, usually one-on-one or small teams |
| **Story delivery** | Light; a journey structure |
| **Team and scope** | 3 to hundreds; content-heavy (every creature needs art) |
| **Good at** | Collecting, attachment, trading and competition |
| **Bad at** | Human drama |
| **Examples** | *Pokémon*, *Shin Megami Tensei* (demon negotiation), *Monster Rancher*, *Cassette Beasts*, *Temtem* |

### 2.15 Life-sim and farming RPG hybrids

| | |
| --- | --- |
| **Defining features** | A daily routine on a calendar; limited energy per day; relationships with townspeople; RPG-style skills that rise with use |
| **Core loop** | Wake, spend the day's time and energy on work and people, sleep, see what changed |
| **Typical systems** | Calendar and seasons, NPC schedules, gifts and friendship meters, crafting, a home to upgrade, a light dungeon |
| **Camera and control** | Top-down 2D or 3D |
| **Combat** | Light or optional |
| **Story delivery** | Small scenes triggered by relationship level and date |
| **Team and scope** | 1 to 50 |
| **Good at** | Routine, community, a place that feels inhabited |
| **Bad at** | Urgency and plot |
| **Examples** | *Harvest Moon* / *Story of Seasons*, *Stardew Valley*, *Rune Factory*, *My Time at Portia* |

The schedule-and-relationship machinery is directly useful for any game set in
a village or a pub where everybody knows everybody.

### 2.16 Text and parser RPGs, and MUDs

| | |
| --- | --- |
| **Defining features** | The world is prose. Input is typed commands or chosen links. Stats and inventory sit behind the text |
| **Core loop** | Read, decide, act, read the result |
| **Typical systems** | Stats, checks, inventory, variables; in MUDs, combat rounds, classes and other players |
| **Camera and control** | None; keyboard or taps |
| **Story delivery** | All of it is text |
| **Team and scope** | 1 to 5 |
| **Good at** | Voice, scale of imagination per unit of effort, accessibility for screen readers when built properly |
| **Bad at** | Commercial reach; players who will not read |
| **Examples** | *Zork* lineage, *Fallen London*, *Kingdom of Loathing*, ChoiceScript games, *A Dark Room*, classic MUDs |

### 2.17 Visual-novel RPG hybrids

| | |
| --- | --- |
| **Defining features** | Story told through character portraits, backgrounds and text boxes; stats or time management decide which scenes you reach |
| **Core loop** | Read a scene, make a choice or allocate time, raise a stat or a relationship, unlock a route |
| **Typical systems** | Routes, affection or trust meters, a calendar, stat-gated choices, sometimes a simple battle layer |
| **Camera and control** | Static scenes; click or tap |
| **Story delivery** | Text with portraits, often voiced |
| **Team and scope** | 1 to 20 |
| **Good at** | Character, dialogue, cheap presentation with strong art direction |
| **Bad at** | Exploration and systems depth |
| **Examples** | *Long Live the Queen*, *Monster Prom*, *Danganronpa* (mystery hybrid), *Slay the Princess* |

### 2.18 Survival-crafting RPG hybrids

| | |
| --- | --- |
| **Defining features** | Needs (hunger, warmth), gathering and building, with character levels or skills on top |
| **Core loop** | Gather, craft tools, build shelter, venture further for better materials |
| **Typical systems** | Crafting trees, base building, needs meters, biomes as progression gates, co-op |
| **Camera and control** | First- or third-person |
| **Story delivery** | Mostly emergent; sometimes notes and bosses |
| **Team and scope** | 5 to 100 |
| **Good at** | Co-op, self-directed goals |
| **Bad at** | Authored drama and dialogue |
| **Examples** | *Valheim*, *Subnautica*, *Conan Exiles*, *Enshrouded*, *Kenshi* (sandbox squad variant) |

### 2.19 Deck-building RPGs

| | |
| --- | --- |
| **Defining features** | Your abilities are cards; you add and remove cards as you go; the deck is the character build |
| **Core loop** | Fight using a hand drawn from your deck, pick a reward card, choose a route, repeat |
| **Typical systems** | Energy per turn, card upgrades, relics or passive items, node-map routes, usually roguelite structure |
| **Camera and control** | 2D; mouse or touch |
| **Combat** | Turn-based |
| **Story delivery** | Events with choices; sometimes a full dialogue layer |
| **Team and scope** | 1 to 20 |
| **Good at** | Clear decisions, build expression with little art |
| **Bad at** | Role-playing a person; can feel abstract |
| **Examples** | *Slay the Spire*, *Monster Train*, *Griftlands* (negotiation as a second deck), *Inscryption*, *Thronebreaker* |

*Griftlands* is worth study for a talk-heavy crime game: it gives persuasion its
own full combat system.

### 2.20 Crime and gangster sandbox (RPG-adjacent)

| | |
| --- | --- |
| **Defining features** | An open city; vehicles; missions for criminal employers; police response that escalates |
| **Core loop** | Take a mission, travel, cause or avoid mayhem, get paid, buy property and gear |
| **Typical systems** | Wanted level, driving, shooting, safehouses, businesses, sometimes stats that rise with use, sometimes turn-based combat |
| **Camera and control** | Third-person |
| **Story delivery** | Cinematic cutscenes, radio, ambient talk on the street |
| **Team and scope** | Hundreds to thousands for 3D; small teams have done top-down and management versions |
| **Good at** | Sense of place, set pieces, ambient comedy |
| **Bad at** | Choice (stories are usually fixed); cost |
| **Examples** | *Grand Theft Auto* series, *Mafia* series, *Saints Row*, *Yakuza / Like a Dragon* (fully an RPG in its later entries), *Sleeping Dogs*; small-scale: *Empire of Sin* (management and tactics), *Shakedown: Hawaii* |

The *Yakuza / Like a Dragon* series shows the useful lesson here: a small, dense
district full of side stories and minigames reads as a bigger world than a large
empty map.

### 2.21 Narrative adventure with RPG stats

| | |
| --- | --- |
| **Defining features** | Adventure-game presentation (scenes, choices, light puzzles) with a small set of stats or traits that gate options and are changed by choices |
| **Core loop** | Scene, choice, consequence, next scene |
| **Typical systems** | Three to six stats, relationship values, flags, a chapter structure, sometimes quick-time events |
| **Camera and control** | Third-person cinematic, 2D scenes, or text |
| **Story delivery** | Fully authored and directed |
| **Team and scope** | 1 to 100 |
| **Good at** | Pacing, performance, reaching non-RPG players |
| **Bad at** | Systems depth; replay if branches are shallow |
| **Examples** | *The Banner Saga* (with tactics), *80 Days*, *Heaven's Vault*, *Oxenfree*, *Kentucky Route Zero*, *Telltale* series, *Norco*, *Suzerain* |

---

## 3. Comparison across the field

Ratings are rough: ● strong or central, ◐ present, ○ minor or absent. Cost is
for a competent first example by a new team.

| Subgenre | Story choice | Character voice | Combat depth | Player skill | Exploration | Systems cost | Content cost | Small-team viable |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Classic party CRPG | ◐ | ◐ | ● | ○ | ◐ | High | High | Hard |
| Isometric narrative CRPG | ● | ● | ◐ | ○ | ◐ | Medium | High (words) | Possible |
| Dialogue-first, no combat | ● | ● | ○ | ○ | ◐ | Low | Medium to high (words) | Yes |
| JRPG, turn-based | ○ | ● | ◐ | ○ | ◐ | Low to medium | Medium | Yes |
| JRPG, action | ○ | ● | ◐ | ● | ◐ | High | High | No |
| Tactical RPG | ◐ | ◐ | ● | ○ | ○ | Medium | Medium | Possible |
| Action RPG | ◐ | ◐ | ◐ | ● | ◐ | High | High | Hard |
| Loot-driven ARPG | ○ | ○ | ◐ | ◐ | ○ | High | Medium | Hard |
| Soulslike | ○ | ○ | ● | ● | ● | High | High | Hard (2D possible) |
| Open-world RPG | ◐ | ◐ | ◐ | ◐ | ● | Very high | Very high | No |
| Immersive sim | ◐ | ◐ | ◐ | ● | ● | Very high | High | Hard |
| Roguelike | ○ | ○ | ● | ○ | ◐ | Medium | Low | Yes |
| Roguelite | ◐ | ◐ | ● | ◐ | ○ | Medium | Medium | Yes |
| Dungeon crawler | ○ | ○ | ● | ○ | ● | Low to medium | Medium | Yes |
| MMORPG | ○ | ○ | ◐ | ◐ | ● | Extreme | Extreme | No |
| Gacha / mobile | ○ | ◐ | ◐ | ○ | ○ | High | Ongoing | No |
| Monster-collecting | ○ | ○ | ◐ | ○ | ◐ | Medium | High (art) | Hard |
| Life-sim hybrid | ◐ | ● | ○ | ○ | ◐ | Medium | High | Possible |
| Text / parser | ● | ● | ○ | ○ | ◐ | Very low | Low to medium | Yes |
| Visual-novel hybrid | ● | ● | ○ | ○ | ○ | Very low | Medium (art) | Yes |
| Survival-crafting | ○ | ○ | ◐ | ◐ | ● | High | Medium | Hard |
| Deck-building RPG | ◐ | ◐ | ● | ○ | ○ | Low to medium | Low to medium | Yes |
| Crime sandbox (3D) | ○ | ● | ◐ | ● | ● | Very high | Very high | No |
| Narrative adventure with stats | ● | ● | ○ | ○ | ○ | Low | Medium | Yes |

---

## 4. Choosing a subgenre

### 4.1 Start from your strength

| If the project is led by | Favour | Avoid |
| --- | --- | --- |
| **Writing** (character, dialogue, plot) | Dialogue-first RPG, narrative adventure with stats, visual-novel hybrid, text RPG, turn-based JRPG structure | Anything where feel of movement or combat is the selling point |
| **Systems** (rules, interactions, balance) | Roguelike, deck-builder, tactical RPG, dungeon crawler | Heavily voiced, cinematic forms |
| **Art and atmosphere** | Soulslike (2D), visual-novel hybrid, narrative adventure, small action RPG | Text-first forms that hide the art |
| **Programming and simulation** | Immersive sim (small), life-sim, sandbox | Content-heavy linear epics |
| **Level design** | Soulslike, immersive sim, dungeon crawler | Menu-driven forms |

### 4.2 By team and budget

| Team | Realistic ceiling | Notes |
| --- | --- | --- |
| **Solo, part-time** | Text RPG; visual-novel hybrid; short dialogue-first game; RPG Maker-style JRPG; small deck-builder or roguelike | One year or more. Choose one system to be good and keep the rest minimal |
| **Solo or duo, full-time** | The above at larger scale; a 2D tactical RPG; a small life-sim | Two to four years is common for well-known solo RPGs **(unsure, varies widely)** |
| **3 to 10** | Isometric narrative RPG of modest length; roguelite; 2D action RPG; lo-fi immersive sim | Needs a producer's discipline even if nobody has the title |
| **10 to 50** | Full isometric CRPG; mid-size 3D action RPG; tactical RPG with high production values | Funding becomes the main constraint |
| **50+** | Open-world, cinematic action RPG, MMO, live-service | Outside the scope of this reference |

### 4.3 By what you want the player to feel

| Desired experience | Best-fitting forms |
| --- | --- |
| "I talked my way out of that" | Dialogue-first RPG, isometric narrative CRPG, narrative adventure |
| "My plan worked" | Tactical RPG, immersive sim, heist-structured adventure |
| "I got better at this" | Soulslike, action RPG, roguelike |
| "I built something broken" | Loot ARPG, deck-builder, classic CRPG |
| "I live here" | Life-sim, open-world, small dense sandbox |
| "I love these people" | JRPG, visual-novel hybrid, companion-led CRPG |
| "What happens if I do the other thing?" | Narrative CRPG, visual-novel routes, short replayable adventures |

### 4.4 Recommendation for a London crime caper with distinct speech registers

The brief: writing-led, character-and-dialogue-heavy, three social worlds (East
End, establishment, countryside) with their own ways of talking, an ensemble
whose plans collide, comedy with consequences, a solo developer or very small
team.

**What the brief needs from the form**

| Need | Implication |
| --- | --- |
| Voice is the main asset | Text must be on screen and central; choose a form where reading is the play |
| Register as a mechanic | A dialogue system that can tag every line and option with a register and check a stat against it |
| Collisions between crews | Tight authored structure, not an open world; state tracking across parallel threads |
| Comedy timing | Short scenes, fast cuts, control over pacing; little or no travel time |
| Violence that matters | Rare, quick, consequential; no need for a deep combat mode |
| Tiny team | Low systems cost, low art cost per scene, no 3D animation pipeline |

**Ranked options**

| Rank | Form | Why it fits | Main risk |
| --- | --- | --- | --- |
| 1 | **Dialogue-first RPG with no combat mode** (2D scenes or illustrated text; skill checks; clocks) | Every strength of the brief is the core of the form. Register, debts, heat and nerve are all natural as stats and checks. Proven that small teams can ship it | Word count. Reactivity must be budgeted or it never ends |
| 2 | **Narrative adventure with RPG stats**, chaptered, possibly switching between crews | Best for the interwoven, multi-viewpoint caper; chapters give natural cliff-hangers and "meanwhile" cuts | Can feel like a book with buttons if checks do not matter |
| 3 | **Visual-novel hybrid** with a stats and reputation layer | Cheapest presentation; strong tools exist; portraits carry character | Seen as a different market; exploration is absent |
| 4 | **Small isometric narrative CRPG** with a single dense district and a village | Lets the player walk the three worlds; closest to the classic RPG feel | Needs maps, pathfinding, animation; at least triples the non-writing work |
| 5 | **Deck-building negotiation game** | Makes talking mechanically rich; registers could be suits | Abstracts speech into cards, which fights against voice |

**Not recommended:** open-world crime sandbox (cost), action RPG (wrong
strength), anything multiplayer or live-service.

**A concrete shape for option 1 or 2**

- One job per chapter; five to seven chapters.
- Two or three playable crews, switched between by the story, so the player
  holds knowledge that the characters do not.
- Three to six stats plus three register ratings (see file 05).
- Dialogue options visibly tagged by register; the wrong register is allowed
  but costs something.
- One or two persistent resources that create pressure across chapters: debts
  and police attention.
- No inventory screen; objects that matter are story flags.
- Static illustrated scenes, portraits, strong typography; voiced barks only if
  budget allows.
- Target 60,000 to 120,000 words in total **(a planning guess, not a rule)**.

---

## 5. The systems menu

A video-game RPG is assembled from systems chosen off a menu. No game needs all
of them. For each: what it does, the main options, relative cost to build
(**S** small, **M** medium, **L** large, **XL** very large, for a small team),
and what it depends on.

### 5.1 Character systems

| System | What it does | Main options | Cost | Depends on |
| --- | --- | --- | --- | --- |
| **Character creation** | Lets the player define who they are before play | None (fixed protagonist); pick a preset; choose background and a few stats; full editor with appearance | S to L | Stats; UI; for appearance, an art pipeline that supports variation |
| **Stats (attributes)** | Core numbers that feed everything else | 3 to 4 broad stats; 6 classic attributes; many narrow ones; hidden stats | S | The resolution rule |
| **Skills** | Learned abilities checked in play | Flat list with ratings; skills grouped under attributes; skills as voices or perspectives; use-based growth | S to M | Stats; every skill needs content that uses it |
| **Perks, feats, talents** | Discrete special rules chosen at intervals | Flat list; trees; mutually exclusive pairs; earned by deeds | M | Skills; combat or dialogue hooks to attach to |
| **Levelling** | Converts play into growth | Experience and levels; spend points directly; milestone levels; use-based; none (gear or story only) | S to M | Something to spend on; difficulty tuning |
| **Classes or playbooks** | Bundles stats, skills and identity | Rigid classes; classes with subclasses; multiclass; classless with archetype presets | M | Skills, perks; enough content to make each distinct |
| **Backgrounds and traits** | Small permanent facts with mechanical and narrative hooks | Origin, trade, flaw, reputation | S | Dialogue system to react to them |

The hidden cost of every character option is content: a skill that is never
tested, or a background that nobody mentions, is worse than not having it.

### 5.2 Party and people

| System | What it does | Main options | Cost | Depends on |
| --- | --- | --- | --- | --- |
| **Party and companions** | Other characters who travel and act with you | None; one companion; fixed party; recruitable roster; switchable protagonists | M to XL | Dialogue; combat or checks; AI or direct control |
| **Companion approval** | Tracks how each companion feels about your choices | Single meter; several axes (trust, respect, fear); thresholds that trigger scenes or departures | M | Flags; a lot of writing |
| **Romance and relationships** | Deepening bonds with specific characters | Friendship only; optional romance arcs; rivalry tracks | M to L | Approval; scenes; tone that suits the game |
| **Reputation and factions** | How groups regard you | One global fame number; per-faction standing; per-district; split fame and infamy | M | Dialogue gates; prices; who attacks on sight |
| **Morality or alignment** | A measure of the kind of person you are being | Good and evil bar; two-axis; named virtues; none, with consequences carried by factions instead | S to M | Choices that mark it; payoffs that read it |

For a crime story, per-faction standing and a ledger of personal debts usually
serve better than a morality bar, because nobody in the genre agrees on what
"good" means.

### 5.3 Conflict

| System | What it does | Main options | Cost | Depends on |
| --- | --- | --- | --- | --- |
| **Combat** | Resolves physical conflict | None (resolved in dialogue); single-check abstract; turn-based menu; turn-based tactical; real-time-with-pause; action | S to XL | Stats; enemies; animation; AI; balance. See file 07 |
| **Stealth** | Lets the player avoid or control detection | A check; a meter per scene; line-of-sight and noise simulation | S to XL | Level design; AI senses |
| **Social conflict** | Structured persuasion, intimidation, deception | Single check; multi-step with a resistance track; a card or turn-based "battle of words" | S to L | Dialogue system; stats |
| **Crime and law** | Makes illegal acts have a response | Flag per witness; wanted level; bounty per region; investigation clocks; courts and prison | M to L | Factions; NPC awareness; economy (fines, bribes) |
| **Difficulty** | Adjusts challenge | Fixed; presets; granular sliders; story mode; adaptive | S to M | Everything it scales |

### 5.4 Talk and story

| System | What it does | Main options | Cost | Depends on |
| --- | --- | --- | --- | --- |
| **Dialogue** | Presents conversation and choices | Linear with occasional choice; trees; hubs; keyword topics; wheel with tones; free text | M to L | Flags and variables; a scripting tool (see file 04) |
| **Skill checks in dialogue** | Gates or modifies options by stat | Hard threshold; dice with shown odds; retry rules; passive checks that fire automatically | S to M | Stats; resolution rule |
| **Quests and journal** | Tracks what the player has agreed to do and what they know | Marker-driven objectives; written journal entries in the character's voice; clue board; no log at all | M | Flags; UI |
| **Barks and ambient talk** | Short lines NPCs say unprompted | Random pools; context-triggered; reacting to player state | S to M | Triggers; a lot of short writing |
| **Codex or notes** | Stores world information | Auto-filled entries; collected documents; character opinions on entries | S | UI |
| **Endings** | Reports consequences | Single; a few branches; modular slides assembled from flags | S to M | Flags tracked from the start |

### 5.5 Things and money

| System | What it does | Main options | Cost | Depends on |
| --- | --- | --- | --- | --- |
| **Inventory** | Holds what the player carries | None (story items as flags); simple list; slots; grid by size; weight limit | S to M | UI; items worth having |
| **Equipment** | Items that change stats when worn or held | Two or three slots; paper-doll with many; visible on the character or not | M | Inventory; stats; art if visible |
| **Loot** | Rewards found or dropped | Hand-placed; tables; randomised with affixes and rarity | S to L | Inventory; economy; balance |
| **Crafting** | Makes items from materials | Recipes; free experimentation; upgrading existing gear | M to L | Loot (materials); economy |
| **Economy and shops** | Prices, buying, selling | Fixed prices; reputation-based; regional supply; abstract wealth levels | S to M | Items; sinks to drain money |
| **Housing or base** | A place the player owns and improves | Storage only; upgrade tree; management layer with staff and income | M to L | Economy; UI |

A talk-led game can skip most of this column and lose nothing.

### 5.6 World

| System | What it does | Main options | Cost | Depends on |
| --- | --- | --- | --- | --- |
| **World structure** | How places connect | Linear chapters; hub with spokes; node map; connected zones; one open map | S to XL | Art; level design; save system |
| **Travel** | Moving between places | Instant cut; map click; fast travel between found points; vehicles; on foot only | S to L | World structure; time system |
| **Time of day and calendar** | Makes time pass | No time; time advances by action; real-time clock; calendar with deadlines | M | Lighting; schedules; quests that respect it |
| **NPC schedules** | People have routines | Static placement; a few states by time; full daily simulation | M to L | Time; pathfinding |
| **Minigames** | Self-contained side activities | Gambling, cards, darts, lockpicking, driving, fishing | M each | A reason to exist in the fiction |
| **Random or generated content** | Fills space or extends play | Random encounters; generated side jobs; procedural maps | M to L | Tables; balance |

### 5.7 Scaffolding

| System | What it does | Main options | Cost | Depends on |
| --- | --- | --- | --- | --- |
| **Saves** | Preserves progress | Save anywhere; checkpoints; single autosave ("ironman"); chapter select | M | A clean game-state model (file 04) |
| **UI and HUD** | Shows state and takes input | Minimal; diegetic (in-world); dense panels | L, always more than expected | Every other system |
| **Tutorial and onboarding** | Teaches the game | Separate tutorial; guided first scene; tooltips on demand; none | M | Stable mechanics (do it late) |
| **Accessibility** | Lets more people play | Text size and contrast; remapping; colour-blind safe; difficulty and timing options; screen-reader support | M, cheaper if planned early | UI |
| **Localisation** | Other languages | Text only; text and voice | M to XL; dialect writing is very hard to translate | Text stored outside code from day one |
| **New game plus and replay tools** | Rewards a second run | Carry over stats; unlock new options; skip seen text; chapter select | S to M | Saves; flags |

---

## 6. The minimum viable RPG

### 6.1 What is essential

Strip an RPG down and four things remain. Without any one of them, players
stop calling it an RPG.

| Essential | Smallest acceptable form |
| --- | --- |
| **A character defined by numbers or traits** | Three stats |
| **Uncertain resolution that reads those numbers** | One check function |
| **Growth or change in the character** | One stat rises, or one trait is gained, per chapter |
| **Choices whose results persist** | A handful of flags that later scenes read |

Everything else is optional. Combat, inventory, loot, levels, maps and parties
are common, not required.

### 6.2 Common bundles

Systems tend to arrive in groups. Adding one usually commits you to the rest.

| If you add | You will also need |
| --- | --- |
| Combat mode | Enemies, health, healing, death rules, balance, AI, animation or battle UI, rewards for winning |
| Inventory | Items worth carrying, shops or loot, a UI, weight or slot rules, selling |
| Loot | Inventory, equipment, comparison UI, economy sinks |
| Party | Per-member sheets, control or AI, banter, approval, party UI |
| Open map | Travel, a map screen, things to find, pacing by distance |
| Time of day | Schedules, lighting, waiting, quests that cope with lateness |
| Crafting | Materials, gathering, recipes, a reason to prefer it over buying |
| Voice acting | Locked scripts, casting, recording, re-recording when the script changes |

### 6.3 Three example loadouts

Effort is for one experienced generalist or a team of two to three, to a
releasable standard. These are planning guesses **(unsure; projects routinely
double)**.

**Tiny: a single-job text caper**

| | |
| --- | --- |
| Form | Choice-based text with a stats sidebar |
| Systems | 4 stats; one check function with shown odds; a nerve meter; 20 to 40 flags; three endings |
| Content | One job, about 15 scenes, 15,000 to 25,000 words |
| Left out | Combat, inventory, map, saves beyond one autosave, art beyond a title image |
| Effort | 1 to 3 months part-time |
| Proves | Whether the core check and the voice are fun |

**Small: a chaptered dialogue RPG**

| | |
| --- | --- |
| Form | 2D illustrated scenes, portraits, dialogue-first |
| Systems | 6 stats and 3 register ratings; dice checks; nerve and harm; debts ledger; heat; per-world reputation; journal; flashback choices; chapter saves |
| Content | 5 to 7 jobs, two or three playable crews, 80,000 to 120,000 words, 30 to 60 backgrounds, 20 to 40 portraits |
| Left out | Free roaming, combat mode, loot, crafting, voice-over |
| Effort | 12 to 24 months full-time for a team of 2 to 4 |
| Proves | The whole design |

**Mid: a small isometric narrative RPG**

| | |
| --- | --- |
| Form | Walkable isometric maps: one London district, one Cotswold village and estate |
| Systems | Everything in "Small", plus movement and pathfinding, NPC schedules by time of day, simple turn-based violence, inventory with a few dozen items, shops, a party of up to three |
| Content | 15 to 25 hours, 150,000 to 300,000 words, 20 to 40 maps |
| Left out | Open world, vehicles, crafting, full voice-over |
| Effort | 2.5 to 4 years for a team of 5 to 12 |
| Proves | That you had funding |

Build the tiny one first even if the mid one is the goal. It becomes the
prototype and the pitch.

---

## 7. Players, promises and pacing

### 7.1 Why people play RPGs

Several overlapping models of player motivation exist. The table below merges
the commonly cited ones into working categories; it is a design aid, not a
research finding.

| Motivation | The player wants | Served by | Starved by |
| --- | --- | --- | --- |
| **Story** | To find out what happens and affect it | Narrative CRPG, adventure, JRPG | Loot ARPG, roguelike |
| **Expression** | To be a particular person and have the world notice | Dialogue-first, CRPG, open world | Fixed-cast linear games |
| **Mastery** | To get good at something hard | Soulslike, tactics, roguelike | Auto-battlers, easy story modes |
| **Optimisation** | To build the best possible character | Loot ARPG, classic CRPG, deck-builder | Stat-light adventures |
| **Exploration** | To see what is over there | Open world, soulslike, immersive sim | Chaptered games |
| **Collection** | To have them all | Monster-collecting, gacha, loot | Short authored games |
| **Company** | To spend time with people (real or fictional) | MMO, JRPG, life-sim, companion-led CRPG | Solitary systems games |
| **Comfort** | A pleasant routine | Life-sim, turn-based JRPG | Soulslike, permadeath |
| **Mischief** | To break things and see what happens | Sandbox, immersive sim | Tightly railed stories |

A crime caper speaks mainly to story, expression, company and mischief. Design
for those four and do not chase the others.

### 7.2 What each form promises

A subgenre is a promise made on the store page. Breaking it produces bad
reviews even when the game is good.

| Form | The promise |
| --- | --- |
| Narrative CRPG | Your choices will matter and be remembered |
| Dialogue-first | The writing is worth reading and reacts to who you are |
| JRPG | A long journey with a cast you will care about |
| Tactical RPG | Fair, readable battles where planning wins |
| Loot ARPG | There is always a better item |
| Soulslike | Hard but fair; you will improve |
| Open world | If you can see it, you can go there |
| Immersive sim | If it seems like it should work, it will |
| Roguelike | Every run is different |
| Life-sim | Tomorrow will be a little better than today |

### 7.3 Pacing and session length

| Question | Options | Consequence |
| --- | --- | --- |
| How long is one sitting? | 10 minutes (mobile); 30 to 60 minutes (chaptered); 2 hours and up (open world) | Sets save design and where you put hooks |
| How long is the whole game? | 2 to 5 hours; 10 to 20; 40 and up | Short games can afford more reactivity per minute |
| Where are the stopping points? | End of chapter; safe room; anywhere | Chapters suit ensemble stories: stop on a reveal |
| What brings the player back? | Cliff-hanger; unfinished build; daily reward; curiosity about a branch | Choose honest ones |
| How often does something new arrive? | New mechanic, character, place or twist every 20 to 40 minutes is a common rule of thumb **(unsure)** | Plan a "novelty schedule" alongside the plot |

**Rhythm for a talk-led game.** Alternate scene types so that reading does not
become one texture: a two-hander conversation, a group argument, a tense
check-heavy sequence, a short wordless or near-wordless beat, a cutaway to
another crew, a quiet aftermath.

---

## 8. Platforms and input

| Platform | Input | What it favours | What it punishes | Notes |
| --- | --- | --- | --- | --- |
| **PC** | Mouse and keyboard; pad optional | Text-heavy, menu-heavy, isometric, mods | Nothing in particular | Default home of narrative RPGs; easiest to ship on |
| **Console** | Pad; television at a distance | Action, cinematic, turn-based with clean menus | Small text; cursor-driven UIs | Needs larger type and pad-first menus; certification process adds time **(verify current requirements)** |
| **Handheld PC and hybrid consoles** | Pad; small screen | Turn-based, chaptered, short sessions | Tiny text; dense tooltips | Test text at handheld size early |
| **Mobile** | Touch; very short sessions; interruptions | Text and choice games, turn-based, portrait layout | Precise control; long unsaved stretches | Autosave constantly; consider one-handed play |
| **Web browser** | Mouse or touch | Text RPGs, small 2D games, demos | Large downloads; heavy 3D | Lowest friction for a prototype or a free demo |

**Design effects to settle early**

- **Text size and line length.** A dialogue-first game lives or dies on
  typography. Decide the smallest screen you support and design for that.
- **Cursor or focus.** Mouse UIs point at things; pad UIs move a highlight
  between things. Supporting both from the start is far cheaper than adding
  one later.
- **Tooltips.** Hover does not exist on pad or touch. Plan an "inspect" action.
- **Save model.** Mobile and handheld players stop without warning.
- **Dialect on small screens.** Eye-dialect with many apostrophes is harder to
  read at small sizes; another reason to carry voice in word choice (see
  `docs/dialect/06_comparison_and_craft.md`).

---

## 9. Monetisation and its effect on design

All of this changes; **verify current norms, store policies and laws** before
planning around any of it.

| Model | How it earns | Effect on design | Fits |
| --- | --- | --- | --- |
| **Premium** (pay once) | One purchase; perhaps paid expansions later | Design for a satisfying whole; length and replay affect perceived value | Almost all story-led RPGs |
| **Episodic** | Chapters sold or released over time | Each episode needs its own arc and hook; delays erode the audience; choices must carry across releases | Ensemble and serial stories, in principle; commercially risky |
| **Early access** | Sell an unfinished game and develop it in public | Suits systemic, replayable games; story games risk spoiling themselves and being judged unfinished | Roguelites, sandboxes; some large CRPGs have released a first act this way |
| **Free-to-play** | Free entry; revenue from optional purchases | Progress is deliberately slowed; daily loops; content must never end | Gacha, MMO; a poor fit for authored stories |
| **Subscription services** | A platform pays to include the game | Short, striking games can do well; terms vary | Compact narrative games |
| **Demo plus full game** | Free first chapter | The first chapter must show the core promise | Dialogue-first and chaptered games |
| **Crowdfunding** | Backers pay in advance | Public promises constrain scope; stretch goals inflate it | Isometric CRPG revival used this heavily |

For a small authored crime caper: premium, with a free demo of the first job.

---

## 10. Trends and pitfalls

### 10.1 Trends worth knowing

Stated as observations from general knowledge, not forecasts.

| Trend | What it means for a small RPG |
| --- | --- |
| Tabletop design flowing back into video games (clocks, success-at-a-cost, visible dice) | Mature, cheap-to-build mechanics for talk-led games; see file 05 |
| Combat becoming optional or absent in acclaimed RPGs | A no-combat RPG is no longer a hard sell |
| Roguelite structure attached to every genre | Useful for replay; fights against a plotted caper |
| Short RPGs (5 to 15 hours) accepted at lower prices | Scope down without apology |
| Strong typography and illustration replacing 3D in narrative games | Art direction over asset count |
| Hybridisation (life-sim plus dungeon, deck plus dialogue) | Pick one clear twist; do not stack several |
| Player expectation of accessibility options | Plan text scaling and remapping from the start |
| Generated text and voices | Legally and ethically unsettled, and audiences are divided **(verify current platform disclosure rules)**; authored voice is the asset in a dialect-driven game |
| Live-service fatigue | Finished, self-contained games are valued |

### 10.2 Pitfalls

| Pitfall | What it looks like | Avoid by |
| --- | --- | --- |
| **Choosing the genre you play, not the one you can build** | A solo writer starts an open-world action RPG | Section 4; build the tiny loadout first |
| **Systems with no content** | Twelve skills, three ever checked | Cut skills until each is tested several times an hour |
| **Content with no systems** | A novel with a stat screen | Make checks change outcomes, not just flavour text |
| **The combat tax** | A talk game with fights added "because RPG" | Resolve violence through the same check system |
| **Inventory by habit** | Screens of junk nobody needs | Story objects as flags |
| **Illusion of choice exposed** | Players replay and find nothing changes | Fewer choices, real consequences, honest scope |
| **Reactivity explosion** | Every branch multiplies the script | Track state with variables; converge branches; budget reactivity per chapter |
| **Morality bar in a grey world** | Stealing from a villain makes you "evil" | Use factions, debts and reputation |
| **Front-loaded character creation** | Twenty decisions before the player knows what any of them mean | Start in play; let choices define the character |
| **Tutorial written first** | It teaches mechanics that then change | Write it last |
| **UI left to the end** | A good game nobody can read | Build the real dialogue UI in the first month |
| **Accent as the only characterisation** | Every East Ender sounds the same | Voice sheets (`docs/dialect/06`) |
| **Borrowed cast** | A game built around someone else's film characters | Archetypes yes, names and plots no (file 05, section 16) |
| **Promise mismatch** | Store page says RPG; players expected loot and levels | Say plainly what kind it is |

---

## 11. Glossary

Terms as commonly used by players and developers. Some are informal and vary
between communities.

| Term | Meaning |
| --- | --- |
| **AAA / AA / indie** | Rough budget tiers: blockbuster, mid-budget, small independent |
| **Action economy** | How many things a character can do per turn; whoever has more usually wins |
| **Action RPG (ARPG)** | RPG with real-time combat; sometimes specifically the loot-driven kind |
| **Affix** | A random property on an item, such as "+10% fire damage" |
| **Aggro** | Enemy attention; "pulling aggro" means becoming the target |
| **AoE** | Area of effect: an ability that hits a zone |
| **ATB** | Active Time Battle: turn order governed by filling timers |
| **Attribute** | A core stat such as Strength or Charisma |
| **Bark** | A short unprompted line spoken by a character |
| **Blobber** | First-person dungeon crawler where the party moves as one |
| **Boss** | A unique, powerful enemy marking a climax |
| **Buff / debuff** | Temporary improvement / temporary penalty |
| **Build** | A character's particular combination of stats, skills and gear |
| **C&C** | Choice and consequence |
| **Class** | A predefined role with its own abilities |
| **Companion** | A recruitable character with personality and their own story |
| **Cooldown** | Time before an ability can be used again |
| **CRPG** | Computer RPG, especially in the Western, tabletop-derived tradition |
| **Crit** | Critical hit: a roll or chance that multiplies effect |
| **Crowd control (CC)** | Abilities that stun, slow or otherwise restrict enemies |
| **Cutscene** | A non-interactive scene |
| **Dialogue tree** | Branching conversation structure |
| **Dialogue wheel** | Radial menu of short paraphrased replies, often by tone |
| **DoT** | Damage over time |
| **DPS** | Damage per second; also the damage-dealing role |
| **Drop** | Loot left by a defeated enemy |
| **Dungeon** | Any self-contained hostile area, whatever it looks like |
| **Encounter** | A single designed conflict |
| **Endgame** | Content intended for after the main story or level cap |
| **Fast travel** | Instant movement between known places |
| **Fetch quest** | "Bring me X"; shorthand for low-effort quest design |
| **Flag** | A stored true/false fact about what has happened |
| **Fog of war** | Hidden parts of a map until explored |
| **Gacha** | Randomised draws for characters or items, usually paid |
| **Grind** | Repeating content to gain resources or levels |
| **HP / MP** | Hit points / magic points |
| **Hub** | A safe central area that other content branches from |
| **Immersive sim** | First-person systemic game offering many solutions |
| **Instance** | A private copy of an area for one group, in online games |
| **Ironman** | Single-save mode with no reloading |
| **JRPG** | Japanese-style RPG; a design tradition more than a nationality |
| **Kiting** | Attacking while staying out of an enemy's reach |
| **Level cap** | Maximum character level |
| **Level scaling** | Enemies adjust to the player's level |
| **Loot table** | The list and odds of what something can drop |
| **Main quest / side quest** | The central story / optional stories |
| **Meta-progression** | Progress kept between runs in a roguelite |
| **Min-maxing** | Maximising one strength by minimising everything else |
| **MMORPG** | Massively multiplayer online RPG |
| **Mob** | An ordinary enemy (from "mobile" in MUDs) |
| **MUD** | Multi-user dungeon: text-based online RPG |
| **Nerf** | To weaken something in a balance update |
| **New Game Plus (NG+)** | Replaying with carried-over progress |
| **NPC** | Non-player character |
| **Open world** | One large freely explorable map |
| **Party** | The group of characters the player controls or travels with |
| **Passive** | An ability or check that works without being activated |
| **Permadeath** | Death is permanent for a character or a run |
| **Perk / feat / talent** | A discrete special ability chosen during growth |
| **Proc** | A chance-based effect triggering ("procs on hit") |
| **PvE / PvP** | Player versus environment / player versus player |
| **Quest giver** | An NPC who hands out a task |
| **Quest log / journal** | The record of current and completed tasks |
| **Radiant quest** | Procedurally assembled repeatable task |
| **Raid** | Large-group endgame content in online games |
| **Reactivity** | How much the game notices and responds to what the player did |
| **Respec** | Reallocating a character's points |
| **RNG** | Random number generator; informally, luck |
| **Roguelike / roguelite** | Procedural, permadeath games; the "-lite" keeps some progress |
| **RTwP** | Real-time-with-pause combat |
| **Save scumming** | Reloading until a random result goes your way |
| **Skill check** | A test of a stat or skill to determine an outcome |
| **Skill tree** | Abilities arranged so earlier ones unlock later ones |
| **Soulslike** | A game following the *Dark Souls* template |
| **SRPG / TRPG** | Strategy or tactical RPG (TRPG can also mean tabletop RPG) |
| **Stat** | Any number describing a character |
| **Status effect** | A lasting condition such as poisoned or stunned |
| **Tank / healer / support** | Party roles: absorb damage / restore / assist |
| **Theorycrafting** | Working out optimal builds from the maths |
| **Trash mobs** | Weak filler enemies |
| **TTK** | Time to kill |
| **Vertical slice** | A small fully polished section proving the whole game |
| **Wanted level / heat** | Escalating law-enforcement response |
| **XP** | Experience points |
| **Zone** | A discrete area of a larger world |

---

## 12. Where to go next

| You want | Go to |
| --- | --- |
| The maths behind checks, progression and balance | `01_core_mechanics.md` |
| Story structure, quests, dialogue design, factions | `02_narrative_and_world.md` |
| The same ideas at the table, and open systems to borrow from | `03_building_a_tabletop_rpg.md` |
| Engines, architecture, data, production phases | `04_building_a_computer_rpg.md` |
| A complete small design in the recommended form | `05_worked_example_crime_caper.md` |
| Combat modes, loot, skill trees, level design and AI in depth | `07` (systems in implementation depth) |
| How each kind of character should sound | `../dialect/00_index.md` |
