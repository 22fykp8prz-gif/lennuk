#!/usr/bin/env python3
"""Scrape every character from every film directed by Guy Ritchie.

The film list comes from Wikidata (everything with director = Guy Ritchie),
and the characters come from the "Cast" section of each film's English
Wikipedia article. Each cast entry is broken down into actor, character,
nickname, description, casting notes and a few flags, plus how the article's
plot summary introduces the character and how often it mentions them.

Usage:
    python scraper.py                 # films only -> data/
    python scraper.py --include-tv    # also his TV series
    python scraper.py --refresh       # ignore the local page cache
"""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

import requests
from bs4 import BeautifulSoup, Tag

GUY_RITCHIE_QID = "Q192990"
SPARQL_URL = "https://query.wikidata.org/sparql"
USER_AGENT = "guy-ritchie-character-scraper/1.0 (personal research script)"
REQUEST_DELAY = 1.0  # seconds between uncached requests

FILM_TYPES = {"film", "short film", "film project", "television film"}
TV_TYPES = {"television series", "miniseries", "television program"}

FILMS_QUERY = """
SELECT ?film ?filmLabel ?article
       (MIN(YEAR(?date)) AS ?year)
       (GROUP_CONCAT(DISTINCT ?typeLabel; separator="|") AS ?types)
WHERE {
  ?film wdt:P57 wd:%s ; wdt:P31 ?type .
  ?type rdfs:label ?typeLabel FILTER(LANG(?typeLabel) = "en")
  OPTIONAL { ?film wdt:P577 ?date }
  ?article schema:about ?film ;
           schema:isPartOf <https://en.wikipedia.org/> .
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en" }
}
GROUP BY ?film ?filmLabel ?article
ORDER BY ?year
""" % GUY_RITCHIE_QID

# Abbreviations whose trailing "." does not end a sentence.
ABBREVIATIONS = {
    "dr", "mr", "mrs", "ms", "st", "lt", "sgt", "col", "capt", "prof", "jr",
    "sr", "gen", "maj", "cpl", "pvt", "cmdr", "rev", "hon", "vs", "u.n.c.l.e",
}


class Fetcher:
    """Polite HTTP GET with on-disk caching and retry on 429/5xx."""

    def __init__(self, cache_dir: Path, refresh: bool = False):
        self.cache_dir = cache_dir
        self.refresh = refresh
        self.session = requests.Session()
        self.session.headers["User-Agent"] = USER_AGENT
        self._last_request = 0.0
        cache_dir.mkdir(parents=True, exist_ok=True)

    def get(self, url: str, params: dict | None = None) -> str:
        key = hashlib.sha1(
            (url + json.dumps(params or {}, sort_keys=True)).encode()
        ).hexdigest()
        cached = self.cache_dir / key
        if cached.exists() and not self.refresh:
            return cached.read_text(encoding="utf-8")

        for attempt in range(5):
            wait = REQUEST_DELAY - (time.monotonic() - self._last_request)
            if wait > 0:
                time.sleep(wait)
            self._last_request = time.monotonic()
            resp = self.session.get(url, params=params, timeout=30)
            if resp.status_code == 429 or resp.status_code >= 500:
                delay = float(resp.headers.get("Retry-After") or 2 ** (attempt + 1))
                print(f"  {resp.status_code} from {url}, retrying in {delay:.0f}s",
                      file=sys.stderr)
                time.sleep(delay)
                continue
            resp.raise_for_status()
            cached.write_text(resp.text, encoding="utf-8")
            return resp.text
        raise RuntimeError(f"Giving up on {url} after repeated errors")


def get_films(fetcher: Fetcher, include_tv: bool) -> list[dict]:
    raw = fetcher.get(SPARQL_URL, {"query": FILMS_QUERY, "format": "json"})
    wanted = FILM_TYPES | (TV_TYPES if include_tv else set())
    films = []
    for row in json.loads(raw)["results"]["bindings"]:
        types = set(row["types"]["value"].split("|"))
        if not types & wanted:
            continue
        url = row["article"]["value"]
        page_title = unquote(url.rsplit("/", 1)[1]).replace("_", " ")
        # Wikidata sometimes lacks an English label; fall back to the page title.
        title = row["filmLabel"]["value"]
        if re.fullmatch(r"Q\d+", title):
            title = re.sub(r"\s*\([^)]*\)$", "", page_title)
        films.append({
            "title": title,
            "year": int(row["year"]["value"]) if "year" in row else None,
            "type": sorted(types & wanted)[0],
            "wikidata_id": row["film"]["value"].rsplit("/", 1)[1],
            "url": url,
        })
    films.sort(key=lambda f: (f["year"] is None, f["year"] or 0, f["title"]))
    return films


def clean(text: str) -> str:
    text = text.replace("\xa0", " ")
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"\s+([,.;:)])", r"\1", text)
    return text.strip()


def section_nodes(soup: BeautifulSoup, heading: str) -> list[Tag]:
    """Return the elements between the first matching <h2> and the next <h2>."""
    for h2 in soup.find_all("h2"):
        if not re.search(heading, h2.get_text(), re.I):
            continue
        start = h2
        if isinstance(h2.parent, Tag) and "mw-heading" in (h2.parent.get("class") or []):
            start = h2.parent
        nodes = []
        for sib in start.find_next_siblings():
            if sib.name == "h2" or sib.find("h2"):
                break
            nodes.append(sib)
        return nodes
    return []


def plot_sentences(soup: BeautifulSoup) -> list[str]:
    """Sentences of the Plot (or Premise/Synopsis) section."""
    sentences = []
    for node in section_nodes(soup, r"^(plot|premise|synopsis)"):
        if node.name != "p":
            continue
        node = copy.copy(node)
        for sup in node.find_all("sup"):
            sup.decompose()
        text = clean(node.get_text())
        while text:
            cut = split_outside(text, ".")
            if cut == -1:
                sentences.append(text)
                break
            sentences.append(text[:cut + 1])
            text = text[cut + 1:].strip()
    return sentences


NAME_STOPWORDS = {"the", "and", "young", "old", "lord", "lady", "sir", "king",
                  "queen", "prince", "princess", "big", "little", "man", "boy"}


def add_plot_context(character: dict, sentences: list[str]) -> None:
    """Attach what the plot summary says about a character.

    Tries the full name first, then nicknames, then individual name parts.
    """
    name = character["character"]
    plain = clean(re.sub(r'["“”]', "", name))
    candidates = [plain] + character["nicknames"]
    candidates += [part for part in re.split(r"\s*/\s*", plain) if part != plain]
    words = [w for w in re.findall(r"[^\W\d_][\w'’-]+", plain)
             if w.lower() not in NAME_STOPWORDS
             and w.lower().rstrip(".") not in ABBREVIATIONS and w[0].isupper()]
    candidates += words
    hits: list[str] = []
    for cand in candidates:
        if len(cand) < 3:
            continue
        pattern = re.compile(r"(?<!\w)" + re.escape(cand) + r"(?!\w)")
        hits = [s for s in sentences if pattern.search(s)]
        if hits:
            break
    character["plot_mentions"] = len(hits)
    character["plot_introduction"] = hits[0] if hits else ""


def split_outside(text: str, stops: str) -> int:
    """Index of the first separator outside quotes/brackets, or -1.

    `stops` may contain "," ":" "–" and "." ("." means end of sentence).
    """
    depth = 0
    in_quote = False
    for i, ch in enumerate(text):
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        elif ch in '"“”':
            in_quote = not in_quote
        if depth or in_quote:
            continue
        nxt = text[i + 1:i + 2]
        if ch == "," and "," in stops and nxt == " ":
            return i
        if ch == ":" and ":" in stops and nxt == " ":
            return i
        if ch in "–—" and "–" in stops and text[i - 1:i] == " " and nxt == " ":
            return i
        if ch == "." and "." in stops and (nxt == " " or nxt == ""):
            word = re.split(r"[\s(]", text[:i])[-1].lower()
            if word in ABBREVIATIONS or len(word) == 1:
                continue
            return i
    return -1


def parse_entry(li: Tag, base_url: str) -> dict | None:
    """Break one cast <li> into structured fields. None if it isn't a cast line."""
    li = copy.copy(li)
    for junk in li.find_all(["ul", "ol", "dl", "sup", "style", "figure"]):
        junk.decompose()
    text = clean(li.get_text())
    if " as " not in text:
        return None
    actor, rest = (part.strip() for part in text.split(" as ", 1))
    if not actor or not rest or len(actor) > 80:
        return None

    # Character name ends at the first comma / colon / dash / sentence end.
    cut = split_outside(rest, ",:–.")
    if cut == -1:
        character, tail = rest, ""
    else:
        character, tail = rest[:cut], rest[cut + 1:].strip()
    character = character.strip()
    if not re.search(r"(?:^|[\s.])\w\.$", character):  # keep initials like "J.D."
        character = character.rstrip(" .")
    voice_prefix = re.match(r"(?:the )?voices? of ", character, re.I)
    if voice_prefix:
        character = character[voice_prefix.end():]

    # Parenthetical flags such as "(uncredited)" or "(voice)".
    flags = [f.lower() for f in re.findall(r"\(([^)]*)\)", actor + " " + character)]
    character_name = clean(re.sub(r"\s*\((?:uncredited|voice[^)]*|cameo)\)", "",
                                  character, flags=re.I))
    actor = clean(re.sub(r"\s*\([^)]*\)", "", actor))

    # First sentence is the character description; the rest is casting notes.
    cut = split_outside(tail, ".")
    if cut == -1:
        description, notes = tail, ""
    else:
        description, notes = tail[:cut + 1], tail[cut + 1:].strip()
    description = description.strip()
    if description:
        description = description[0].upper() + description[1:]

    nicknames = re.findall(r'["“]([^"”]+)["”]', character_name)

    # Links: first link before " as " is the actor, a link inside the
    # character name is a dedicated character article.
    actor_url = character_url = None
    for a in li.find_all("a", href=True):
        href = urljoin(base_url, a["href"])
        path = urlparse(href).path
        if not path.startswith("/wiki/") or ":" in path:
            continue
        label = clean(a.get_text())
        if not label:
            continue
        if actor_url is None and label in actor:
            actor_url = href
        elif character_url is None and label in character_name and label not in actor:
            character_url = href

    return {
        "actor": actor,
        "actor_url": actor_url,
        "character": character_name,
        "character_url": character_url,
        "nicknames": nicknames,
        "description": description,
        "notes": notes,
        "uncredited": any("uncredited" in f for f in flags)
                      or "uncredited" in tail.lower()[:60],
        "voice_role": bool(voice_prefix) or any("voice" in f for f in flags),
    }


def parse_cast(html: str, base_url: str) -> list[dict]:
    soup = BeautifulSoup(html, "lxml")
    characters: list[dict] = []
    seen: set[int] = set()

    def walk(li: Tag, parent: str | None):
        if id(li) in seen:
            return
        seen.add(id(li))
        entry = parse_entry(li, base_url)
        if entry:
            entry["billing_order"] = len(characters) + 1
            entry["related_to"] = parent  # e.g. a younger version of the parent role
            characters.append(entry)
        own = entry["character"] if entry else parent
        for sub in li.find_all(["ul", "ol"], recursive=False):
            for child in sub.find_all("li", recursive=False):
                walk(child, own)

    for node in section_nodes(soup, r"\bcast\b|\bcharacters\b"):
        lis = [node] if node.name == "li" else node.find_all("li")
        for li in lis:
            if li.find_parent("li") is None or id(li.find_parent("li")) not in seen:
                walk(li, None)

    sentences = plot_sentences(soup)
    for character in characters:
        add_plot_context(character, sentences)
    return characters


def write_outputs(films: list[dict], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    (out_dir / "guy_ritchie_characters.json").write_text(
        json.dumps(films, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    columns = ["film", "year", "type", "billing_order", "character", "nicknames",
               "actor", "description", "plot_introduction", "plot_mentions",
               "notes", "related_to", "uncredited",
               "voice_role", "character_url", "actor_url", "film_url"]
    with open(out_dir / "guy_ritchie_characters.csv", "w", newline="",
              encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns)
        writer.writeheader()
        for film in films:
            for c in film["characters"]:
                writer.writerow({
                    **{k: c.get(k) for k in columns if k in c},
                    "nicknames": "; ".join(c["nicknames"]),
                    "film": film["title"], "year": film["year"],
                    "type": film["type"], "film_url": film["url"],
                })

    lines = ["# Guy Ritchie film characters", "",
             f"{sum(len(f['characters']) for f in films)} characters across "
             f"{len(films)} titles. Source: Wikipedia cast sections "
             "(CC BY-SA 4.0).", ""]
    for film in films:
        year = film["year"] or "TBA"
        lines += [f"## [{film['title']}]({film['url']}) ({year})", ""]
        if not film["characters"]:
            lines += ["_No cast list found on the article._", ""]
            continue
        for c in film["characters"]:
            line = f"- **{c['character']}** — {c['actor']}"
            tags = [t for t, on in (("uncredited", c["uncredited"]),
                                    ("voice", c["voice_role"])) if on]
            if tags:
                line += f" _({', '.join(tags)})_"
            if c["description"]:
                line += f". {c['description']}"
            lines.append(line)
            if c["plot_introduction"]:
                lines.append(f"  - In the plot: {c['plot_introduction']}")
            if c["notes"]:
                lines.append(f"  - Notes: {c['notes']}")
        lines.append("")
    (out_dir / "guy_ritchie_characters.md").write_text("\n".join(lines),
                                                       encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--include-tv", action="store_true",
                    help="also scrape TV series he directed")
    ap.add_argument("--refresh", action="store_true",
                    help="re-download pages instead of using the cache")
    ap.add_argument("--out", type=Path, default=Path("data"),
                    help="output directory (default: data)")
    ap.add_argument("--cache", type=Path, default=Path(".cache"),
                    help="page cache directory (default: .cache)")
    args = ap.parse_args()

    fetcher = Fetcher(args.cache, args.refresh)
    films = get_films(fetcher, args.include_tv)
    print(f"Found {len(films)} titles directed by Guy Ritchie")

    for film in films:
        html = fetcher.get(film["url"])
        film["characters"] = parse_cast(html, film["url"])
        print(f"  {film['year'] or 'TBA':>4}  {film['title']}: "
              f"{len(film['characters'])} characters")

    write_outputs(films, args.out)
    total = sum(len(f["characters"]) for f in films)
    empty = [f["title"] for f in films if not f["characters"]]
    print(f"Wrote {total} characters to {args.out}/")
    if empty:
        print("No cast list found for: " + ", ".join(empty))
    return 0


if __name__ == "__main__":
    sys.exit(main())
