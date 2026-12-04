#!/usr/bin/env python3
"""Scrape every character from every film directed by Guy Ritchie.

The film list comes from Wikidata (everything with director = Guy Ritchie),
and the characters come from the "Cast" section of each film's English
Wikipedia article. Each cast entry is broken down into actor, character,
nickname, description, casting notes and a few flags, plus how the article's
plot summary introduces the character and how often it mentions them.

Gaps are then filled from other sources:
  * Rotten Tomatoes cast pages add credited characters Wikipedia leaves out,
    and the synopsis there describes characters Wikipedia's plot doesn't name.
  * Wikiquote adds each character's quotes and another synopsis.
  * Every character also gets a list of "hints": anything that suggests what
    the character is. These come from the role name itself (titles, jobs,
    nicknames), every other sentence in the film's article that names them,
    lines of dialogue about them on Wikiquote, and, for characters that
    still have no description, the actor's own Wikipedia article.
Every site's robots.txt is honoured; a source that disallows us is skipped.

Usage:
    python scraper.py                 # films only -> data/
    python scraper.py --include-tv    # also his TV series
    python scraper.py --refresh       # ignore the local page cache
    python scraper.py --wikipedia-only  # skip Rotten Tomatoes and Wikiquote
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
import unicodedata
import urllib.robotparser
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
       (SAMPLE(?rt) AS ?rtId) (SAMPLE(?wq) AS ?wikiquote)
WHERE {
  ?film wdt:P57 wd:%s ; wdt:P31 ?type .
  ?type rdfs:label ?typeLabel FILTER(LANG(?typeLabel) = "en")
  OPTIONAL { ?film wdt:P577 ?date }
  OPTIONAL { ?film wdt:P1258 ?rt }
  OPTIONAL { ?wq schema:about ?film ;
                 schema:isPartOf <https://en.wikiquote.org/> . }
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
        self._robots: dict[str, urllib.robotparser.RobotFileParser | None] = {}
        cache_dir.mkdir(parents=True, exist_ok=True)

    def allowed(self, url: str) -> bool:
        """Whether the site's robots.txt lets this script fetch `url`."""
        parts = urlparse(url)
        host = f"{parts.scheme}://{parts.netloc}"
        if host not in self._robots:
            parser = urllib.robotparser.RobotFileParser()
            try:
                parser.parse(self.get(host + "/robots.txt").splitlines())
                self._robots[host] = parser
            except requests.HTTPError:
                self._robots[host] = None  # no robots.txt: nothing disallowed
        parser = self._robots[host]
        return parser is None or parser.can_fetch(USER_AGENT, url)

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
            "rotten_tomatoes_id": row.get("rtId", {}).get("value"),
            "wikiquote_url": row.get("wikiquote", {}).get("value"),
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
        sentences += to_sentences(node.get_text())
    return sentences


NAME_STOPWORDS = {"the", "and", "young", "old", "lord", "lady", "sir", "king",
                  "queen", "prince", "princess", "big", "little", "man", "boy"}


def norm(text: str) -> str:
    """Lower-case, accent-free, punctuation-free form for comparing names."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def name_candidates(character: dict) -> tuple[list[str], list[str]]:
    """Ways a character may be referred to: (full names, single name parts)."""
    plain = clean(re.sub(r'["“”]', "", character["character"]))
    full = [plain] + character["nicknames"]
    full += [part for part in re.split(r"\s*/\s*", plain) if part != plain]
    parts = [w for w in re.findall(r"[^\W\d_][\w'’-]+", plain)
             if w.lower() not in NAME_STOPWORDS
             and w.lower().rstrip(".") not in ABBREVIATIONS and w[0].isupper()]
    return full, parts


TITLE_WORDS = {"lord", "lady", "sir", "king", "queen", "prince", "princess",
               "uncle", "aunt", "cousin", "captain", "inspector", "constable",
               "detective", "professor", "colonel", "general", "sergeant",
               "major", "agent", "officer", "doctor", "father", "brother",
               "sister", "big", "little", "young", "old", "the"}


def names_character(sentence: str, cand: str, own_words: set[str]) -> bool:
    """Whether `sentence` refers to the character by the name `cand`.

    A one-word name must not be part of somebody else's longer name, so
    "John" does not match "John Watson" or "Elton John".
    """
    for m in re.finditer(r"(?<!\w)" + re.escape(cand) + r"(?!\w)", sentence):
        if " " in cand:
            return True
        before = re.findall(r"[\w'’.-]+", sentence[:m.start()])
        after = re.match(r"\s+([\w'’.-]+)", sentence[m.end():])
        prev = before[-1] if before else ""
        nxt = after.group(1) if after else ""
        ok = lambda w: norm(w) in own_words or norm(w).rstrip(".") in ABBREVIATIONS
        if (prev[:1].isupper() and len(before) > 1 and not ok(prev)
                and prev.lower() not in TITLE_WORDS and not prev.endswith(".")):
            continue
        if nxt[:1].isupper() and not ok(nxt):
            continue
        return True
    return False


def find_mentions(character: dict, sentences: list[str],
                  use_actor: bool = False) -> list[str]:
    """Sentences naming the character: full name, then nickname, then parts.

    With `use_actor`, a sentence naming the actor counts too, for synopses
    written as "Turkish (Jason Statham) ...".
    """
    full, parts = name_candidates(character)
    own_words = {w for name in full + parts for w in norm(name).split()}
    candidates = full + parts + ([character["actor"]] if use_actor else [])
    for cand in candidates:
        if len(cand) < 3:
            continue
        hits = [s for s in sentences if names_character(s, cand, own_words)]
        if hits:
            return hits
    return []


def to_sentences(text: str) -> list[str]:
    sentences = []
    text = clean(text)
    while text:
        cut = split_outside(text, ".")
        if cut == -1:
            sentences.append(text)
            break
        sentences.append(text[:cut + 1])
        text = text[cut + 1:].strip()
    return sentences


def new_character(actor: str, character: str, order: int) -> dict:
    return {
        "actor": actor, "actor_url": None, "character": character,
        "character_url": None,
        "nicknames": re.findall(r'["“]([^"”]+)["”]', character),
        "description": "", "notes": "", "uncredited": False,
        "voice_role": bool(re.search(r"\(voice\)", character, re.I)),
        "billing_order": order, "related_to": None,
        "plot_mentions": 0, "plot_introduction": "",
    }


# --- Rotten Tomatoes -------------------------------------------------------

def parse_rotten_tomatoes(html: str) -> tuple[list[tuple[str, str]], list[str]]:
    """Return ([(actor, character), ...], synopsis sentences)."""
    soup = BeautifulSoup(html, "lxml")
    cast = []
    for card in soup.find_all("cast-and-crew-card"):
        if "cast" not in (card.get("data-role") or "").split(","):
            continue
        actor = card.find(attrs={"slot": "title"})
        roles = card.find(attrs={"slot": "characters"})
        if actor and roles and clean(roles.get_text()):
            cast.append((clean(actor.get_text()), clean(roles.get_text())))
    synopsis = soup.select_one('drawer-more[slot="description"] [slot="content"]')
    return cast, to_sentences(synopsis.get_text()) if synopsis else []


def merge_rotten_tomatoes(film: dict, cast: list[tuple[str, str]]) -> int:
    """Add credited characters that Wikipedia's cast list leaves out."""
    characters = film["characters"]
    actors = {norm(c["actor"]) for c in characters}
    names = {norm(c["character"]) for c in characters}
    added = 0
    for actor, role in cast:
        if norm(actor) in actors or norm(role) in names:
            continue
        if re.fullmatch(r"(self|himself|herself|unknown)", role, re.I):
            continue
        entry = new_character(actor, role, len(characters) + 1)
        entry["sources"] = ["Rotten Tomatoes"]
        characters.append(entry)
        actors.add(norm(actor))
        names.add(norm(role))
        added += 1
    return added


# --- Wikiquote -------------------------------------------------------------

WIKIQUOTE_SKIP = r"^(contents|taglines?|cast|external links|see also|about|notes|references)"
MAX_QUOTES = 5
MAX_QUOTE_LENGTH = 400


def parse_wikiquote(html: str) -> tuple[list[tuple[str, str]], list[str]]:
    """Return ([(speaker, quote), ...], intro sentences).

    Quotes come from sections named after a character and from
    "Speaker: line" entries in the dialogue sections.
    """
    soup = BeautifulSoup(html, "lxml")
    for junk in soup.select("sup, style, .mw-editsection"):
        junk.decompose()
    body = soup.find("div", class_="mw-parser-output")
    if body is None:
        return [], []
    first = body.find("p")
    intro = to_sentences(first.get_text()) if first else []

    quotes: list[tuple[str, str]] = []
    for h2 in body.find_all("h2"):
        heading = clean(h2.get_text())
        if re.search(WIKIQUOTE_SKIP, heading, re.I):
            continue
        for node in section_nodes(soup, "^" + re.escape(heading) + "$"):
            items = [node] if node.name in ("li", "dd") else node.find_all(["li", "dd"])
            for item in items:
                if item.find(["li", "dd"]):
                    continue  # container, its children are handled separately
                text = clean(item.get_text())
                bold = item.find("b")
                speaker = clean(bold.get_text()).rstrip(":") if bold else ""
                if speaker and text.startswith(speaker):
                    quote = text[len(speaker):].lstrip(": ").strip()
                else:
                    speaker, quote = heading, text
                if quote:
                    quotes.append((speaker, quote))
    return quotes, intro


def merge_wikiquote(film: dict, quotes: list[tuple[str, str]]) -> None:
    """Attach quotes to characters by full name, else by an unambiguous part."""
    by_full: dict[str, list[dict]] = {}
    by_part: dict[str, list[dict]] = {}
    for character in film["characters"]:
        full, parts = name_candidates(character)
        for key in {norm(n) for n in full}:
            by_full.setdefault(key, []).append(character)
        for key in {norm(n) for n in parts}:
            by_part.setdefault(key, []).append(character)
    for speaker, quote in quotes:
        key = norm(re.sub(r"\[[^\]]*\]|\([^)]*\)", "", speaker))
        owners = by_full.get(key) or by_part.get(key) or []
        if not owners:
            # "Bullet Tooth Tony" -> a character whose name parts are all in it
            words = set(key.split())
            owners = [c for c in film["characters"]
                      if (p := {norm(n) for n in name_candidates(c)[1]})
                      and p <= words]
        if len(owners) != 1:
            continue
        owned = owners[0].setdefault("quotes", [])
        if (quote not in owned and len(owned) < MAX_QUOTES
                and len(quote) <= MAX_QUOTE_LENGTH):
            owned.append(quote)


# --- Hints ----------------------------------------------------------------

MAX_HINTS = 8
MAX_HINT_LENGTH = 400

# Words in a role name that say what the character is.
ROLE_WORDS = {
    "lord": "a lord (aristocrat)", "lady": "a lady (aristocrat)",
    "sir": "a knight or baronet", "king": "a king", "queen": "a queen",
    "prince": "a prince", "princess": "a princess", "sultan": "a sultan",
    "dr": "a doctor", "doctor": "a doctor", "professor": "a professor",
    "prof": "a professor", "captain": "a captain", "capt": "a captain",
    "sgt": "a sergeant", "sergeant": "a sergeant", "colonel": "a colonel",
    "col": "a colonel", "general": "a general", "major": "a major",
    "lt": "a lieutenant", "lieutenant": "a lieutenant", "admiral": "an admiral",
    "commander": "a commander", "brigadier": "a brigadier",
    "inspector": "a police inspector", "constable": "a police constable",
    "detective": "a detective", "officer": "an officer", "agent": "an agent",
    "guard": "a guard", "bouncer": "a bouncer", "executive": "an executive",
    "auctioneer": "an auctioneer", "engineer": "an engineer",
    "driver": "a driver", "nurse": "a nurse", "priest": "a priest",
    "imam": "an imam", "judge": "a judge", "soldier": "a soldier",
    "warden": "a warden", "barman": "a barman", "bartender": "a bartender",
    "dealer": "a dealer", "boxer": "a boxer", "waiter": "a waiter",
    "pilot": "a pilot", "mage": "a mage", "elder": "an elder",
    "blackleg": "a blackleg (enforcer)", "member": "a member of a group",
    "mrs": "a married woman", "mother": "a mother", "father": "a father",
    "wife": "a wife", "son": "a son", "daughter": "a daughter",
    "young": "a younger version or young person", "pikey": "an Irish Traveller",
    "russian": "a Russian", "taliban": "a Taliban fighter",
    "manouche": "a Manouche (Romani)", "coach": "a coach",
    "uncle": "an uncle", "cousin": "a cousin", "boss": "a boss",
}


def article_sentences(soup: BeautifulSoup) -> list[str]:
    """Every prose sentence of a Wikipedia article (no tables or references)."""
    body = soup.find("div", class_="mw-parser-output")
    if body is None:
        return []
    sentences = []
    for node in body.find_all(["p", "li"]):
        if node.find_parent(["table", "ol"]) or node.find_parent(
                class_=re.compile(r"navbox|reflist|refbegin|sidebar|catlinks")):
            continue
        if node.name == "li" and node.find("li"):
            continue
        node = copy.copy(node)
        for junk in node.find_all(["sup", "style"]):
            junk.decompose()
        sentences += to_sentences(node.get_text())
    return sentences


def add_hint(character: dict, source: str, text: str) -> None:
    text = clean(text)
    hints = character.setdefault("hints", [])
    if (not text or len(text) > MAX_HINT_LENGTH or len(hints) >= MAX_HINTS
            or text in (character["description"], character["plot_introduction"])
            or any(h["text"] == text for h in hints)):
        return
    hints.append({"source": source, "text": text})


def name_hints(character: dict) -> None:
    """What the credited name alone gives away."""
    name = character["character"]
    found = []
    for word in re.findall(r"[^\W\d_]+", name):
        meaning = ROLE_WORDS.get(word.lower())
        if meaning and meaning not in found:
            found.append(meaning)
    if found:
        add_hint(character, "Role name", f'Credited as "{name}": ' + ", ".join(found))
    for nick in character["nicknames"]:
        add_hint(character, "Role name", f'Goes by the nickname "{nick}"')
    if character.get("related_to"):
        add_hint(character, "Role name",
                 f"Listed under {character['related_to']}, as a version of or "
                 "companion to that character")
    if character["uncredited"]:
        add_hint(character, "Role name", "Uncredited appearance (cameo or bit part)")
    if character["voice_role"]:
        add_hint(character, "Role name", "Voice-only role")


def actor_hints(character: dict, film: dict, fetcher: Fetcher) -> None:
    """What the actor's Wikipedia article says about them and this role."""
    url = character.get("actor_url")
    if not url or not fetcher.allowed(url):
        return
    try:
        soup = BeautifulSoup(fetcher.get(url), "lxml")
    except requests.HTTPError:
        return
    short = soup.find(class_="shortdescription")
    if short and clean(short.get_text()):
        add_hint(character, "Actor's Wikipedia article",
                 f"Played by {character['actor']}: {clean(short.get_text())}")
    full, _ = name_candidates(character)
    count = 0
    for sentence in article_sentences(soup):
        if film["title"] not in sentence:
            continue
        # Prefer sentences that also name the character; else the film alone.
        if any(n in sentence for n in full if len(n) >= 3) or count == 0:
            add_hint(character, "Actor's Wikipedia article", sentence)
            count += 1
        if count >= 2:
            break


def collect_hints(film: dict, fetcher: Fetcher, use_actor_pages: bool) -> None:
    article = film.get("_article_sentences", [])
    dialogue = film.get("_wikiquote_lines", [])
    for c in film["characters"]:
        c["hints"] = []
        name_hints(c)
        own_entry = c["actor"] + " as "
        for sentence in find_mentions(c, [s for s in article
                                          if own_entry not in s]):
            add_hint(c, "Wikipedia article", sentence)
        lines = [f"{speaker}: {quote}" for speaker, quote in dialogue
                 if quote not in c.get("quotes", [])]
        for line in find_mentions(c, lines)[:3]:
            add_hint(c, "Wikiquote dialogue", line)
        if use_actor_pages and not c["description"]:
            actor_hints(c, film, fetcher)


# --- Combining sources -----------------------------------------------------

def enrich(film: dict, fetcher: Fetcher) -> dict:
    """Fill gaps in a film's characters from Rotten Tomatoes and Wikiquote."""
    stats = {"added": 0, "described": 0, "quoted": 0}
    fallbacks: list[tuple[str, list[str], bool]] = []

    rt_id = film.get("rotten_tomatoes_id") or ""
    if rt_id.startswith("m/"):
        url = f"https://www.rottentomatoes.com/{rt_id}/cast-and-crew"
        if fetcher.allowed(url):
            try:
                cast, synopsis = parse_rotten_tomatoes(fetcher.get(url))
                stats["added"] = merge_rotten_tomatoes(film, cast)
                fallbacks.append(("Rotten Tomatoes synopsis", synopsis, True))
                film["rotten_tomatoes_url"] = url
            except requests.HTTPError as err:
                print(f"    Rotten Tomatoes skipped: {err}", file=sys.stderr)

    if film.get("wikiquote_url") and fetcher.allowed(film["wikiquote_url"]):
        try:
            quotes, intro = parse_wikiquote(fetcher.get(film["wikiquote_url"]))
            merge_wikiquote(film, quotes)
            film["_wikiquote_lines"] = quotes
            fallbacks.append(("Wikiquote", intro, False))
        except requests.HTTPError as err:
            print(f"    Wikiquote skipped: {err}", file=sys.stderr)

    for c in film["characters"]:
        c.setdefault("quotes", [])
        c.setdefault("sources", ["Wikipedia"])
        c["description_source"] = "Wikipedia cast list" if c["description"] else ""
        if not c["description"] and c["plot_introduction"]:
            c["description"] = c["plot_introduction"]
            c["description_source"] = "Wikipedia plot summary"
        for source, sentences, use_actor in fallbacks:
            if c["description"]:
                break
            hits = find_mentions(c, sentences, use_actor)
            if hits:
                c["description"] = hits[0]
                c["description_source"] = source
                stats["described"] += 1
        if c["quotes"]:
            stats["quoted"] += 1
            if "Wikiquote" not in c["sources"]:
                c["sources"].append("Wikiquote")
        if c["description_source"].startswith("Rotten") \
                and "Rotten Tomatoes" not in c["sources"]:
            c["sources"].append("Rotten Tomatoes")
    collect_hints(film, fetcher, use_actor_pages=True)
    stats["hinted"] = sum(bool(c["hints"]) for c in film["characters"])
    return stats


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


def parse_cast(html: str, base_url: str) -> tuple[list[dict], list[str]]:
    """Return (characters, every prose sentence of the article)."""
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
        hits = find_mentions(character, sentences)
        character["plot_mentions"] = len(hits)
        character["plot_introduction"] = hits[0] if hits else ""
    return characters, article_sentences(soup)


def write_outputs(films: list[dict], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    (out_dir / "guy_ritchie_characters.json").write_text(
        json.dumps(films, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    columns = ["film", "year", "type", "billing_order", "character", "nicknames",
               "actor", "description", "description_source", "plot_introduction",
               "plot_mentions", "quotes", "hints", "notes", "related_to", "sources", "uncredited",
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
                    "quotes": " | ".join(c["quotes"]),
                    "hints": " | ".join(f"[{h['source']}] {h['text']}"
                                        for h in c["hints"]),
                    "sources": "; ".join(c["sources"]),
                    "film": film["title"], "year": film["year"],
                    "type": film["type"], "film_url": film["url"],
                })

    lines = ["# Guy Ritchie film characters", "",
             f"{sum(len(f['characters']) for f in films)} characters across "
             f"{len(films)} titles. Sources: Wikipedia and Wikiquote "
             "(CC BY-SA 4.0), Rotten Tomatoes cast lists and synopses.", ""]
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
            if c["description_source"] == "Wikipedia cast list":
                line += f". {c['description']}"
            lines.append(line)
            if c["description"] and c["description_source"] != "Wikipedia cast list":
                lines.append(f"  - {c['description_source']}: {c['description']}")
            elif c["plot_introduction"]:
                lines.append(f"  - In the plot: {c['plot_introduction']}")
            for quote in c["quotes"]:
                lines.append(f"  - Quote: “{quote}”")
            for hint in c["hints"]:
                lines.append(f"  - Hint ({hint['source']}): {hint['text']}")
            if c["sources"] == ["Rotten Tomatoes"]:
                lines.append("  - Credit from Rotten Tomatoes only")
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
    ap.add_argument("--wikipedia-only", action="store_true",
                    help="skip the Rotten Tomatoes and Wikiquote gap-filling")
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
        film["characters"], film["_article_sentences"] = parse_cast(html, film["url"])
        line = (f"  {film['year'] or 'TBA':>4}  {film['title']}: "
                f"{len(film['characters'])} from Wikipedia")
        if args.wikipedia_only:
            for c in film["characters"]:
                c.update(quotes=[], sources=["Wikipedia"], description_source=(
                    "Wikipedia cast list" if c["description"] else ""))
            collect_hints(film, fetcher, use_actor_pages=False)
        else:
            stats = enrich(film, fetcher)
            line += (f", +{stats['added']} from Rotten Tomatoes, "
                     f"{stats['described']} descriptions filled, "
                     f"{stats['quoted']} with quotes, "
                     f"{stats['hinted']} with hints")
        print(line, flush=True)

    for film in films:  # drop working data
        for key in [k for k in film if k.startswith("_")]:
            del film[key]
    write_outputs(films, args.out)
    total = sum(len(f["characters"]) for f in films)
    empty = [f["title"] for f in films if not f["characters"]]
    print(f"Wrote {total} characters to {args.out}/")
    if empty:
        print("No cast list found for: " + ", ".join(empty))
    return 0


if __name__ == "__main__":
    sys.exit(main())
