# /// script
# requires-python = ">=3.10"
# dependencies = ["requests"]
# ///
"""Write a whole TOP 5 x 3 set from the day's candidates (tools/find_news.py), with any AI (tools/llm.py).

  uv run tools/auto_script.py mongol        → editions/mongol-1..3
  uv run tools/auto_script.py world         → editions/world-1..3

1. Fetches each candidate's article text (only what is fetched can be fact-checked).
2. The AI picks 15 stories into the three themes and writes caption, spoken part, headline, people and photo keywords.
3. The AI checks every claim of every caption against the fetched texts, quoting the evidence.
4. Code checks the hard rules (42-char headline, no digits or Latin letters in the spoken part, length).
Writes script.txt, stories.json (no media yet), sources.json, edition.json per edition, and
research/auto/<date>/<kind>-review.md: every story with its claims, evidence and links, for the human gate.
Each edition keeps its label, hook (line 0) and outro (line 6); only the date and lines 1-5 change.
"""

import html
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

import llm

ROOT = Path(__file__).resolve().parent.parent
KIND = sys.argv[1] if len(sys.argv) > 1 else "mongol"
TODAY = datetime.now(timezone(timedelta(hours=8)))
RUN = ROOT / "research" / "auto" / TODAY.strftime("%Y-%m-%d")
UA = {"User-Agent": "news-reel-research/1.0"}
CATS = "world politics tech ai science sports entertainment viral business mongolia weather cyber crypto incident"
THEMES = {
    "mongol": ["Монголын улс төр, төр засаг, гадаад харилцаа",
               "Монголын эдийн засаг, бизнес, нийгэм, эрүүл мэнд, боловсрол, байгаль орчин",
               "Монголын спорт, соёл, урлаг, шоу бизнес, сонин хачин, Монголын тамирчид гадаадад"],
    "world": ["Дэлхийн улс төр, сонгууль, дайн, дипломат харилцаа",
              "Дэлхийн эдийн засаг, технологи, AI, компани, шинжлэх ухаан",
              "Дэлхийн спорт, алдартнууд, кино, хөгжим, сонин хачин"],
}


def suffix(day: int) -> str:
    return "ний" if day % 10 in (1, 4, 9) else "ны"


def article_text(url: str) -> str:
    try:
        r = requests.get(url, headers=UA, timeout=20)
        if "news.google.com" in r.url:
            return ""
        body = re.sub(r"(?is)<(script|style|nav|header|footer|aside)[^>]*>.*?</\1>", " ", r.text)
        paras = [html.unescape(re.sub(r"<[^>]+>", " ", p)) for p in re.findall(r"(?is)<p[^>]*>(.*?)</p>", body)]
        text = re.sub(r"\s+", " ", " ".join(p for p in paras if len(p.split()) > 6))
        return text[:3500]
    except requests.RequestException:
        return ""


def gather(cands: list[dict]) -> list[dict]:
    for c in cands:
        c["texts"] = []
        for u in c["urls"][:3]:
            t = article_text(u)
            if t:
                c["texts"].append({"url": u, "text": t})
            if len(c["texts"]) == 2:
                break
        print(f"{c['id']} {len(c['texts'])} texts  {c['title'][:70]}", flush=True)
    return [c for c in cands if c["texts"]]


def used_headlines() -> list[str]:
    files = list(ROOT.glob("editions/*/stories.json")) + list(ROOT.glob("archive/**/stories.json"))
    return sorted({s["headline"] for f in files for s in json.loads(f.read_text()) if s.get("headline")})


def write_prompt(cands: list[dict]) -> str:
    lines = []
    for c in cands:
        src = "\n".join(f"  [{t['url']}]\n  {t['text'][:1800]}" for t in c["texts"])
        lines.append(f"### {c['id']} (score {c['score']}, {len(c['domains'])} outlets{', trending' if c.get('trend') else ''})\n{c['title']}\n{src}")
    themes = "\n".join(f"{i + 1}. {t}" for i, t in enumerate(THEMES["mongol" if KIND.startswith("mongol") else "world"]))
    return f"""You edit a daily Mongolian-language news Reel. Below are today's candidate stories with their article texts.
Pick 15 stories: 5 for each theme below, ranked 5 (least) to 1 (most important/viral; score = how many outlets covered it).
No story twice. Do NOT pick any story already covered by one of these earlier headlines (same event):
{chr(10).join("- " + h for h in used_headlines())}
Use ONLY facts stated in the given texts. Skip a candidate that is opinion, advertising, or unclear.

Themes:
{themes}

For each story write:
- "cluster": the candidate id
- "rank": 5..1
- "category": one of: {CATS}
- "headline": Mongolian, at most 42 characters, digits allowed
- "caption": 1-3 short Mongolian sentences (what the subtitles show), digits allowed, about 100-140 characters
- "spoken": exactly the same sentences for a text-to-speech voice: EVERY number, date, %, currency and abbreviation
  written out in Mongolian words, NO digits and NO Latin letters (write foreign names in Mongolian Cyrillic as
  Mongolians say them; "АНУ" becomes "Америкийн Нэгдсэн Улс", "УИХ" becomes "Улсын Их Хурал"). Start with one tag:
  [serious] for deaths or harm (then no exclamation mark), otherwise [neutral], [warm] or [excited].
- ranks 3, 2 and 1: caption and spoken end with ONE more sentence of our own analysis (why it matters for people in
  Mongolia, what comes next, or the number in context). It follows from the texts, adds no new fact, takes no side and
  never describes what a picture shows (Meta demotes reels that only stitch clips or narrate the screen).
- "tone": "somber" for deaths or disasters, else ""
- "people": names of people or teams the caption names, in English as on Wikipedia (empty if none)
- "keywords": 2-3 English phrases to search free photos that illustrate the story (places, objects, events; no people)
- "urls": the article urls you used
Plain neutral news Mongolian: fact first, attribute unconfirmed claims ("гэж мэдээлжээ"), no opinion,
no names of suspects, victims or minors.

Return {{"editions": [{{"stories": [...5 stories, rank 5 first...]}}, {{...}}, {{...}}]}} in theme order.

Candidates:
{chr(10).join(lines)}"""


def check_prompt(stories: list[dict], by_id: dict) -> str:
    parts = []
    for s in stories:
        src = "\n".join(f"  [{t['url']}]\n  {t['text']}" for t in by_id[s["cluster"]]["texts"])
        parts.append(f"### rank {s['rank']}\nCAPTION: {s['caption']}\nSPOKEN: {s['spoken']}\nSOURCES:\n{src}")
    return f"""Fact-check these Mongolian news captions strictly against their sources only.
For each story list every factual claim of the CAPTION (each number, name, date, place, event).
The last sentence of ranks 3, 2 and 1 is the editor's analysis: list it as a claim only if it states a fact.
For each claim: "supported" true only if a source states it; "evidence" = a short exact quote from the source
(original language); "url" = which source. Also set "spoken_matches" false if SPOKEN says something CAPTION does not
or a number differs.
Return [{{"rank": 5, "claims": [{{"claim": "...", "supported": true, "evidence": "...", "url": "..."}}], "spoken_matches": true}}, ...]

{chr(10).join(parts)}"""


def hard_rules(s: dict) -> list[str]:
    bad = []
    if len(s["headline"]) > 42:
        bad.append(f"headline {len(s['headline'])} > 42 characters")
    spoken = re.sub(r"^\[[a-z ]+\]\s*", "", s["spoken"])
    if re.search(r"[0-9A-Za-z]", spoken):
        bad.append("digits or Latin letters in the spoken part: " + ", ".join(sorted(set(re.findall(r"[0-9A-Za-z]+", spoken)))))
    if not re.match(r"^\[[a-z ]+\]", s["spoken"]):
        bad.append("spoken part has no [tag]")
    if not 60 <= len(spoken) <= 260:
        bad.append(f"spoken part {len(spoken)} characters (aim 100-200)")
    return bad


def write_edition(n: int, stories: list[dict], checks: dict) -> list[str]:
    ed = ROOT / "editions" / f"{KIND}-{n}"
    old = {int(m.group(1)): m.group(2) for m in re.finditer(r"(?m)^(\d+):\s*(.*)$", (ed / "script.txt").read_text())}
    meta = json.loads((ed / "edition.json").read_text())
    meta["asOf"] = f"{TODAY:%Y.%m.%d}-{suffix(TODAY.day)} байдлаар"
    (ed / "edition.json").write_text(json.dumps(meta, ensure_ascii=False) + "\n")
    stories = sorted(stories, key=lambda s: -s["rank"])
    body = [f"0: {old[0]}"] + [f"{6 - s['rank']}: {s['caption']} | {s['spoken']}" for s in stories] + [f"6: {old[6]}"]
    head = f'# {meta["label"]}, ТОП 5, {meta["asOf"]}. "N: caption | spoken": 0 = hook, 1-5 = #5…#1, 6 = outro. Written by tools/auto_script.py ({llm.PROVIDER}).\n'
    (ed / "script.txt").write_text(head + "\n".join(body) + "\n")
    (ed / "stories.json").write_text(json.dumps(
        [{"rank": s["rank"], "category": s["category"], "headline": s["headline"], **({"tone": "somber"} if s.get("tone") == "somber" else {}), "media": []}
         for s in stories], ensure_ascii=False, indent=1) + "\n")
    (ed / "sources.json").write_text(json.dumps(
        {str(s["rank"]): {"people": s.get("people", []), "keywords": s.get("keywords", []), "urls": s.get("urls", []), "cluster": s["cluster"]} for s in stories},
        ensure_ascii=False, indent=1) + "\n")
    out = [f"## {KIND}-{n}: {meta['label']}\n"]
    for s in stories:
        c = checks.get(s["rank"], {})
        claims = c.get("claims", [])
        weak = [x for x in claims if not x.get("supported")] + ([{"claim": "SPOKEN ≠ CAPTION"}] if c.get("spoken_matches") is False else [])
        flags = hard_rules(s) + [f"unsupported: {x['claim']}" for x in weak]
        out.append(f"### #{s['rank']} {s['headline']} {'⚠️' if flags else '✅'}\n{s['caption']}\n")
        out += [f"- ⚠️ {f}" for f in flags]
        out += [f"- {'✓' if x.get('supported') else '✗'} {x['claim']} — «{x.get('evidence', '')}» {x.get('url', '')}" for x in claims]
        out += ["- " + " ".join(s.get("urls", [])), ""]
    return out


def main() -> None:
    cands = json.loads((RUN / f"{KIND}-candidates.json").read_text())
    cands = gather(cands[:30])
    if len(cands) < 15:
        raise SystemExit(f"only {len(cands)} candidates with fetchable text; need 15")
    by_id = {c["id"]: c for c in cands}
    eds = llm.ask_json(write_prompt(cands))["editions"]
    review = [f"# {KIND} {TODAY:%Y-%m-%d}: review before voicing\n",
              f"Written and fact-checked by {llm.PROVIDER}. ✗ = not found in the sources: fix or drop before voicing.\n"]
    picked = []
    for n, e in enumerate(eds[:3], 1):
        stories = [s for s in e["stories"] if s.get("cluster") in by_id][:5]
        if len(stories) < 5:
            raise SystemExit(f"theme {n}: only {len(stories)} usable stories")
        checks = {c["rank"]: c for c in llm.ask_json(check_prompt(stories, by_id))}
        review += write_edition(n, stories, checks)
        picked += [{"edition": f"{KIND}-{n}", "titles": by_id[s["cluster"]]["titles"] + [s["headline"]]} for s in stories]
    (RUN / f"{KIND}-picked.json").write_text(json.dumps(picked, ensure_ascii=False, indent=1) + "\n")
    (RUN / f"{KIND}-review.md").write_text("\n".join(review) + "\n")
    print(f"wrote editions/{KIND}-1..3 and {(RUN / f'{KIND}-review.md').relative_to(ROOT)}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--selftest"]:
        assert suffix(8) == "ны" and suffix(4) == "ний" and suffix(11) == "ний" and suffix(21) == "ний"
        assert hard_rules({"headline": "x" * 43, "spoken": "Арван 2 A"}) and not hard_rules(
            {"headline": "Тест", "spoken": "[neutral] " + "Арван хоёр хүн ирэв. " * 5})
        print("ok")
    else:
        main()
