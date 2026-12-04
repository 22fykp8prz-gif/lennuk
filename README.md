# lennuk
Lennuki oma

## Guy Ritchie character scraper

`scraper.py` collects every character from every film Guy Ritchie has directed.

- The film list comes from Wikidata (everything with director = Guy Ritchie).
- Characters come from the "Cast" section of each film's English Wikipedia article.

```
pip install -r requirements.txt
python scraper.py               # films only
python scraper.py --include-tv  # also the TV series he directed
python scraper.py --refresh     # re-download instead of using .cache/
```

Output goes to `data/` as JSON (nested by film), CSV (one row per character)
and Markdown (readable listing). Each character has:

| Field | Meaning |
| --- | --- |
| `character`, `nicknames` | Name as credited, plus any quoted nicknames |
| `actor` | Who plays them |
| `description` | Character description from the cast list, when the article gives one |
| `plot_introduction`, `plot_mentions` | The first plot-summary sentence naming the character, and how many sentences name them |
| `notes` | Casting and production commentary from the cast list |
| `billing_order`, `related_to` | Position in the cast list; parent role for entries such as a younger version |
| `uncredited`, `voice_role` | Flags |
| `character_url`, `actor_url` | Wikipedia articles, where they exist |

Text is taken from Wikipedia and is licensed CC BY-SA 4.0.
