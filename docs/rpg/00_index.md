# RPG design reference: index

How role-playing games are put together and how to build one. Video-game RPGs
are the main subject; tabletop is covered as the root of the mechanics, as a
cheap way to prototype, and as a build track of its own.

## Files

| File | Covers |
| --- | --- |
| [`01_core_mechanics.md`](01_core_mechanics.md) | What an RPG is mechanically; resolution systems with probability tables, on paper and on a computer; characters as data; progression and skill trees; resources and attrition; combat modes and conflict; non-combat systems; economy, itemisation and loot; factions, reputation, heat and clocks; balance maths; checklists |
| [`02_narrative_and_world.md`](02_narrative_and_world.md) | Premise and tone; setting; factions; characters and NPCs, including turning a prose description into a sheet; voice; quest design and quest state; plot architectures, with the interwoven ensemble caper as a video-game design; choice and consequence; dialogue and story delivery; pacing; worldbuilding document templates; rights and respect |
| [`03_building_a_tabletop_rpg.md`](03_building_a_tabletop_rpg.md) | Deciding what to make; design goals; open engines to build on and their licences; the build sequence step by step; writing rules text; the character sheet; GM tools; scenario design; playtesting; production and publishing; a twelve-week plan |
| [`04_building_a_computer_rpg.md`](04_building_a_computer_rpg.md) | Scope tiers and engine choice; scoping honestly; architecture with code and data sketches; content pipeline; production phases and milestones; a weekend, week and month prototype recipe; team and assets; testing; UX; writing at scale; release; timelines and risks |
| [`05_worked_example_crime_caper.md`](05_worked_example_crime_caper.md) | One small original design that applies everything: a London crime-caper RPG with stats, three speech "Tongues", a dice roll with odds, nerve, debts, flashbacks, converging crews, a sample job, sample characters, the digital mapping and a build order |
| [`06_video_game_rpg_genres_and_systems.md`](06_video_game_rpg_genres_and_systems.md) | Where the computer RPG came from; 21 subgenres compared; choosing one; a menu of about 45 systems with cost and dependencies; the minimum viable RPG; players and pacing; platforms; monetisation; glossary |
| [`07_video_game_rpg_systems_in_depth.md`](07_video_game_rpg_systems_in_depth.md) | Implementation-depth design for the main video-game RPG systems: stat pipelines, skill checks, combat modes and damage formulas, stealth and crime, dialogue, quests, reputation, inventory and loot, economy, progression curves, world structure, companions, saves, difficulty and tooling |
| [`08_check_levels_and_strategy.md`](08_check_levels_and_strategy.md) | Check levels: the difficulty ladder, odds for each level in five dice systems, how to set and audit levels, modifiers, kinds of check, outcomes, what to show the player. Strategy: builds, party, approach, resources, information, risk, tactics, the opposition, dominant strategies, teaching strategy |
| [`09_applying_check_levels_and_strategy.md`](09_applying_check_levels_and_strategy.md) | How to apply file 08: checks written as data, a runnable audit and simulation tool (`tools/check_audit.py`), a first pass on the sample job with the problems it found, a tuned second pass, a rule problem the audit exposed, and a per-mission checklist |

## Suggested reading order

| If you are | Read |
| --- | --- |
| Starting from nothing | 06 sections 2 to 6 to pick a kind of game, then 04 sections 1 and 2 to pick a size, then 05 to see a whole design at once |
| Designing the rules | 01, then 08 for check levels and strategy, then 07 for the systems you have chosen |
| Writing the story and cast | 02, with `docs/dialect/` for voices |
| About to build | 04 sections 3 to 6, then 07 as each system comes up |
| Wanting to test ideas before coding | 05 as a model, 03 sections 4 and 9 for how to run a paper prototype |
| Making a tabletop game | 03, with 01 and 02 |

## Where to look

| You want to | Go to |
| --- | --- |
| Choose between turn-based, real-time and action combat | 01 section 6; 06 section 2; 07 |
| See dice and percentage odds | 01 section 2; 08 section 1.4 |
| Set how hard a check is | 08 Part 1 |
| Check a mission's levels and routes with a tool | 09 |
| Give players real strategic choices | 08 Part 2 |
| Decide how characters grow | 01 section 4; 07 |
| Design a skill tree, loot table or XP curve | 01 sections 4 and 8; 07 |
| Design a quest and track its state | 02 section 6; 07 |
| Build a dialogue system | 02 section 9; 04 section 3; 07 |
| Make speech register a game mechanic | 05 section 8; 02 section 5 |
| Structure several crews converging on one thing | 02 section 7; 05 section 9 |
| Turn a character description into a playable sheet | 02 section 4; 05 section 12 |
| Pick an engine | 04 section 1 |
| Know what to build in the first weekend | 04 section 6 |
| Cut scope | 04 section 2; 06 section 6 |
| Plan milestones | 04 section 5 |
| Balance numbers | 01 section 10; 04 section 8; 07 |
| Look up a term | 06 section 11 |

## How this connects to the rest of the repository

| Material | Use in a game |
| --- | --- |
| `data/guy_ritchie_characters.json` | A study of how ensemble crime stories are cast: archetypes, nicknames, party structure, minor roles. Not a cast to ship (see below) |
| `docs/dialect/` | The source for character voices. The voice sheet in `docs/dialect/06_comparison_and_craft.md` section 5 pairs with the character templates in file 02 and the Tongues in file 05 |

## How far to trust it

- **Written from general knowledge**, not looked up. Nothing was checked
  against the games, books or licences named.
- **Reliable:** the results in file 09 are the output of `tools/check_audit.py`
  on the files in `examples/`. The probability tables in files 01, 05 and 08 were calculated by
  script. The Python and JSON samples in files 04 and 05 were checked to
  parse; the one in 05 was also run.
- **Verify before relying on:** every licence term, engine pricing tier, store
  fee and platform policy. These change, and each is marked in place.
- **Rules of thumb, not data:** timelines, team sizes, word budgets, target
  hit rates and effort estimates.
- **From memory:** claims about how particular named games work internally,
  and attributions of design ideas to named people.
- **Examples are invented.** The files were written separately, so their
  running examples use different invented names (the game is *A Bit of
  Business* in file 05 and *Tea Leaves* in file 03; the stolen object
  differs between files). They are illustrations, not one continuous design.
- **The worked example in file 05 has not been playtested.**
- **Overlap:** some topics (dialogue systems, quests, loot, clocks) appear in
  more than one file at different depths. File 07 is the deepest on
  implementation; file 01 on maths; file 02 on writing.

## Rights

Game mechanics described here are described in original words. Characters,
names, plots and dialogue from existing films and games belong to their
owners. Use the scraped film data to study archetypes and structure, then
build original characters and stories. For anything you plan to publish, check
the licence of any rules system, engine, font, art or music you build on.
