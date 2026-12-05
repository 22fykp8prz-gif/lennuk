# lennuk
Lennuki oma

## Guy Ritchie character scraper

`scraper.py` collects every character from every film Guy Ritchie has directed.

- The film list comes from Wikidata (everything with director = Guy Ritchie).
- Characters come from the "Cast" section of each film's English Wikipedia article.
- Gaps are filled from other sources:
  - Rotten Tomatoes cast pages add credited characters that Wikipedia leaves out,
    and the synopsis there is used when Wikipedia's plot never names a character.
  - Wikiquote adds each character's quotes.
- Each site's `robots.txt` is checked first; a source that disallows the script is skipped.

```
pip install -r requirements.txt
python scraper.py               # films only
python scraper.py --include-tv  # also the TV series he directed
python scraper.py --refresh     # re-download instead of using .cache/
python scraper.py --wikipedia-only  # skip Rotten Tomatoes and Wikiquote
```

Output goes to `data/` as JSON (nested by film), CSV (one row per character)
and Markdown (readable listing). Each character has:

| Field | Meaning |
| --- | --- |
| `character`, `nicknames` | Name as credited, plus any quoted nicknames |
| `actor` | Who plays them |
| `description` | Character description: from the cast list, else the plot sentence that introduces them, else a synopsis sentence from another source |
| `description_source` | Where the description came from |
| `quotes` | Up to five lines from Wikiquote |
| `hints` | Anything else that suggests what the character is, each with its source: what the role name gives away (titles, jobs, nicknames), other sentences in the film's article that name them, Wikiquote dialogue about them, and, for characters with no description, what the actor's Wikipedia article says |
| `sources` | Which sites contributed to the entry |
| `plot_introduction`, `plot_mentions` | The first plot-summary sentence naming the character, and how many sentences name them |
| `notes` | Casting and production commentary from the cast list |
| `billing_order`, `related_to` | Position in the cast list; parent role for entries such as a younger version |
| `uncredited`, `voice_role` | Flags |
| `character_url`, `actor_url` | Wikipedia articles, where they exist |

Wikipedia and Wikiquote text is licensed CC BY-SA 4.0. Rotten Tomatoes text is theirs.

## Dialect reference

A writing reference for character voices: East End London (Cockney, Estuary,
Multicultural London English), the Queen's English (Received Pronunciation and
upper-class usage) and Cotswold countryside speech around Chipping Norton.

- `docs/dialect/00_index.md` is the way in to the full reference: six files
  covering sounds, grammar, vocabulary, style, speech acts, character voice
  sheets, sample scenes and a side-by-side comparison.
- `docs/dialect_register.md` is the short single-file edition.

## RPG design reference

How role-playing games are put together and how to build one, with video-game
RPGs as the main subject. `docs/rpg/00_index.md` is the way in: core
mechanics, narrative and world design, building a tabletop RPG, building a
computer RPG, video-game subgenres and systems, and a worked example of an
original London crime-caper RPG.

`tools/check_audit.py` audits the check levels of a mission and simulates
crews through each approach:

```
python tools/check_audit.py docs/rpg/examples/matched_pair_checks_tuned.json
```
