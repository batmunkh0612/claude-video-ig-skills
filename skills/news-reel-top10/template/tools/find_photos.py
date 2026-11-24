# /// script
# requires-python = ">=3.10"
# dependencies = ["requests", "pillow"]
# ///
"""Find freely licensed pictures for an edition without AI, from Wikidata and Wikimedia Commons, and fill each story's media.

  EDITION=mongol-1 uv run tools/find_photos.py

Reads editions/<ed>/stories.json and the sidecar editions/<ed>/sources.json
({"5": {"people": ["Luka Doncic"], "keywords": ["NBA arena"], "urls": []}, ...}: people as named on Wikipedia, keywords in English).
A person's Wikidata image comes first (kind "file"), then Commons search hits for the keywords (kind "illustration"), up to 4 a story.
Downloads the 1920 px thumbnails to photos-src/<ed>/r<rank>-<k>.jpg, rewrites stories.json and writes research/auto/media-<ed>.json.
"""
import html
import io
import json
import re
import sys
import time
from urllib.parse import quote

import requests
from PIL import Image

import edition

WANT = 4
STEPS = (960, 1280, 1920)
UA = {"User-Agent": "news-reel-photo-research/1.0"}
COMMONS, WIKIDATA = "https://commons.wikimedia.org/w/api.php", "https://www.wikidata.org/w/api.php"
LICENCE = re.compile(r"^(public domain|pd\b.*|cc0.*|cc[ -]by([ -]sa)?[ -][1-4]\.\d.*)$", re.I)
REJECT = re.compile(r"\b(nc|nd|editorial|fair use|non-free|nonfree)\b|non-commercial|noderiv", re.I)
SOURCE = re.compile(r"ikon\.mn|news\.mn|gogo\.mn|montsame|eguur|isee\.mn|unuudur|mnb\.mn|zindaa|sonin\.mn|arslan\.mn|\.gov\.mn|parliament\.mn|president\.mn|reuters|getty", re.I)
AGENCY = re.compile(r"\b(AP|AFP|EPA)\b")
JUNK = re.compile(r"\b(map|logo|flag|coat[ _]of[ _]arms|chart|diagram|emblem|seal|graph|locator|icon|screenshot)\b|\.svg$", re.I)
used: set[str] = set()


def get(url: str, params: dict, raw: bool = False):
    for wait in (1, 5, 15, 40, 90):
        time.sleep(1)
        r = requests.get(url, params=params, headers=UA, timeout=120)
        if r.status_code != 429:
            r.raise_for_status()
            return r.content if raw else r.json()
        wait = max(wait, int(r.headers.get("Retry-After", 0)))
        print(f"  429, waiting {wait} s")
        time.sleep(wait)
    raise SystemExit(f"still 429: {url}")


def plain(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", str(s or "")))).strip()


def usable(page: dict) -> dict | None:
    info = (page.get("imageinfo") or [None])[0]
    if not info or page["title"] in used or JUNK.search(page["title"]):
        return None
    if not info.get("mime", "").startswith("image/") or "svg" in info["mime"]:
        return None
    if info["width"] < 1000 or info["height"] < 800:
        return None
    meta = {k: plain(v.get("value", "")) for k, v in (info.get("extmetadata") or {}).items() if isinstance(v, dict)}
    licence = meta.get("LicenseShortName", "")
    blob = " ".join(meta.get(k, "") for k in ("LicenseShortName", "UsageTerms", "Restrictions", "NonFree", "Artist", "Credit", "Attribution"))
    if not LICENCE.match(licence) or REJECT.search(licence + " " + meta.get("UsageTerms", "") + meta.get("Restrictions", "")):
        return None
    if meta.get("NonFree", "").lower() == "true" or SOURCE.search(blob) or AGENCY.search(blob):
        return None
    w = info["width"]
    # ponytail: an original of 1920 px or less would be fetched unscaled (429), so ask for the next smaller standard thumbnail size
    url = info["thumburl"] if w > 1920 else f"https://commons.wikimedia.org/wiki/Special:FilePath/{quote(page['title'][5:])}?width={max(x for x in STEPS if x < w)}"
    return {"title": page["title"], "url": url, "author": meta.get("Artist") or meta.get("Credit") or "Unknown",
            "licence": licence, "licence_url": meta.get("LicenseUrl", ""), "shows": meta.get("ImageDescription", "")[:200],
            "source_page": info["descriptionurl"]}

IMG = {"prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1920, "format": "json"}


def person_image(name: str) -> dict | None:
    hits = get(WIKIDATA, {"action": "wbsearchentities", "search": name, "language": "en", "limit": 10, "format": "json"})["search"]
    if not hits:
        return None
    ents = get(WIKIDATA, {"action": "wbgetentities", "ids": "|".join(h["id"] for h in hits), "props": "claims", "format": "json"})["entities"]
    for h in hits:
        claims = ents[h["id"]].get("claims", {})
        if any(c["mainsnak"].get("datavalue", {}).get("value", {}).get("id") == "Q5" for c in claims.get("P31", [])):
            # ponytail: the first human only; a namesake without a usable P18 means "not found", not a try at the next one
            p18 = [c for c in claims.get("P18", []) if c["rank"] != "deprecated"]
            for c in sorted(p18, key=lambda c: c["rank"] != "preferred"):
                pages = get(COMMONS, {"action": "query", "titles": "File:" + c["mainsnak"]["datavalue"]["value"], **IMG})["query"]["pages"]
                if pic := usable(next(iter(pages.values()))):
                    return pic
            # ponytail: the P18 files are often small crops, so fall back to a Commons search whose file name holds the surname
            surname = name.split()[-1].lower()
            return next((p for p in search_images(f'"{name}"') if surname in p["title"].lower()), None)
    return None


def search_images(keyword: str) -> list[dict]:
    q = get(COMMONS, {"action": "query", "generator": "search", "gsrnamespace": 6, "gsrsearch": f"{keyword} filetype:bitmap", "gsrlimit": 20, **IMG})
    pages = sorted(q.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    return [u for u in map(usable, pages) if u]


def anchors(caption: str, n: int) -> list[str]:
    words = [w for w in (t.strip(".,;:!?\"'«»()—-") for t in caption.split()) if len(w) >= 3 and w.isalpha()]
    # ponytail: even spacing through the caption's plain words, no matching of a person's name to the word
    return [words[min(len(words) - 1, (i * len(words)) // n)] for i in range(1, n)]


def save(url: str, dest) -> None:
    Image.open(io.BytesIO(get(url, {}, raw=True))).convert("RGB").save(dest, "JPEG", quality=90)


def main() -> None:
    stories = json.loads((edition.DIR / "stories.json").read_text())
    sources = json.loads((edition.DIR / "sources.json").read_text())
    captions = {n: c for n, c, _ in edition.script()}
    out_dir = edition.ROOT / "photos-src" / edition.NAME
    out_dir.mkdir(parents=True, exist_ok=True)
    record = {}
    for s in stories:
        rank, src = s["rank"], sources.get(str(s["rank"]), {})
        found = []
        for name in src.get("people", []):
            pic = person_image(name)
            if pic and len(found) < WANT:
                used.add(pic["title"])
                found.append({**pic, "kind": "file"})
            elif not pic:
                print(f"WARN !!! #{rank}: no free photo of {name}: drop the name or the story")
        for kw in src.get("keywords", []):
            for pic in search_images(kw):
                if len(found) >= WANT:
                    break
                if pic["title"] not in used:
                    used.add(pic["title"])
                    found.append({**pic, "kind": "illustration"})
        words = anchors(captions[6 - rank], len(found))
        s["media"], record[str(rank)] = [], []
        for k, pic in enumerate(found, 1):
            rel = f"photos/{edition.NAME}/r{rank}-{k}.jpg"
            save(pic["url"], edition.ROOT / "photos-src" / rel[7:])
            word = "" if k == 1 else words[k - 2]
            credit = f"{pic['author'][:80]} · {pic['licence']}"
            frame = {}
            s["media"].append({"file": rel, "kind": pic["kind"], "word": word, "frame": frame, "credit": credit, "focus": "50% 50%"})
            record[str(rank)].append({"file": rel, "kind": pic["kind"], "word": word, "frame": frame, "shows": pic["shows"], "author": pic["author"],
                                      "licence": pic["licence"], "licence_url": pic["licence_url"], "source_page": pic["source_page"], "credit": credit})
        print(f"#{rank}: {len(found)} pictures" + ("" if len(found) >= 3 else "  WARN: fewer than 3"))
    edition.write_stories(stories)
    auto = edition.ROOT / "research" / "auto"
    auto.mkdir(parents=True, exist_ok=True)
    (auto / f"media-{edition.NAME}.json").write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    sys.exit(main())
