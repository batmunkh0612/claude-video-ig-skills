# /// script
# requires-python = ">=3.10"
# dependencies = ["requests"]
# ///
"""Find the most-covered news of the last 48 h with no AI: public feeds, title clustering, domain counting.

uv run tools/find_news.py mongol|world   -> research/auto/<date UTC+8>/<edition>-candidates.json
uv run tools/find_news.py --selftest
"""

import json
import re
import sys
import time
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path
from urllib.parse import quote

import requests

ROOT = Path(__file__).resolve().parent.parent
HEADERS = {"User-Agent": "news-reel-research/1.0"}
GN = "https://news.google.com/rss"
STOP = set("""this that with from have will been were says said after over about into their they them what when
who how why more than also just new news video live updates update latest today year years amid could would
should while where which there here your you are for the and but not has had was its his her out off one two
the нь байна байлаа болон бол энэ тэр юм мөн дээр руу аас ээс оос өөс гэж гэсэн байгаа хийж
что как для при это его она они был или после про над под""".split())
NOW = datetime.now(timezone.utc)


def log(msg):
    print(msg, file=sys.stderr)


def get(url, **kw):
    try:
        r = requests.get(url, headers=HEADERS, timeout=20, **kw)
        r.raise_for_status()
        return r
    except Exception as e:
        log(f"SKIP {url[:90]} {kw.get('params') or ''}: {e}")


def stems(title):
    toks = re.findall(r"\w+", title.lower())
    return {t[:5] for t in toks if len(t) >= 4 and t not in STOP}


def similar(a, b):
    common = len(a & b)
    # ponytail: spec's "share >= 3 stems" alone chained unrelated stories into one 46-title blob, so it also needs Jaccard
    return common >= 2 and common / len(a | b) >= (0.3 if common >= 3 else 0.5)


def host(url):
    return re.sub(r"^www\.", "", re.sub(r"^\w+://", "", url).split("/")[0].lower())


def plain(html, n=300):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", html or ""))).strip()[:n]


def when(s):
    try:
        d = parsedate_to_datetime(s)
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except Exception:
        return None


def rss(url, params=None, google=False):
    r = get(url, params=params)
    if not r:
        return []
    out = []
    try:
        root = ET.fromstring(r.content)
    except ET.ParseError as e:
        log(f"SKIP {url[:90]}: bad xml {e}")
        return []
    for it in root.iter("item"):
        title, link = (it.findtext("title") or "").strip(), (it.findtext("link") or "").strip()
        pub = when(it.findtext("pubDate") or "")
        src = it.find("source")
        if google:
            name = src.text if src is not None else ""
            title = title[: -len(name) - 3] if name and title.endswith(" - " + name) else title
            dom = host(src.get("url", "")) if src is not None else host(link)
        else:
            dom = host(link)
        if title and pub and NOW - pub <= timedelta(hours=48):
            out.append(dict(title=title, domain=dom, url=link, pub=pub, direct=not google,
                            snippet="" if google else plain(it.findtext("description"))))
    log(f"ok {len(out):4d} {url[:70]} {params or ''}")
    return out


def trends(geo):
    r = get("https://trends.google.com/trending/rss", params={"geo": geo})
    return [t.text for t in ET.fromstring(r.content).iter("title")][1:] if r else []


def wiki_top():
    for back in (1, 2, 3):
        d = NOW - timedelta(days=back)
        r = get(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/top/en.wikipedia/all-access/{d:%Y/%m/%d}")
        if r:
            arts = [a["article"].replace("_", " ") for a in r.json()["items"][0]["articles"]]
            return [a for a in arts if ":" not in a.split(" ")[0] and a != "Main Page"][:60]
    return []


def gdelt():
    base = "sourcelang:english"
    topics = ["", " (politics OR election OR government OR war)", " (technology OR AI OR business OR economy)",
              " (sport OR football OR NBA OR olympic)"]
    out = []
    for i, t in enumerate(topics):
        for wait in (10, 20, 30):
            time.sleep(wait)
            r = get("https://api.gdeltproject.org/api/v2/doc/doc", params=dict(
                query=base + t, mode="artlist", maxrecords=250, timespan="48h", format="json", sort="hybridrel"))
            if r:
                break
        try:
            arts = r.json().get("articles", []) if r else []
        except ValueError:
            arts = []
            log("SKIP gdelt: non-json (rate limit?)")
        for a in arts:
            pub = datetime.strptime(a["seendate"], "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc)
            out.append(dict(title=a["title"], domain=host(a["url"]), url=a["url"], pub=pub, direct=True, snippet=""))
        log(f"ok {len(arts):4d} gdelt {t.strip()[:30] or 'general'}")
    return out


def collect(edition):
    items, terms, wiki = [], [], []
    if edition == "mongol":
        mn = dict(hl="mn", gl="MN", ceid="MN:mn")
        items += rss("https://ikon.mn/rss")
        en = dict(hl="en-US", gl="US", ceid="US:en")
        g = rss(GN, mn, True)
        for q in ["Монгол", "Улаанбаатар", "УИХ"]:
            g += rss(GN + "/search", {"q": q + " when:2d", **mn}, True)
        # ponytail: site: queries only return Mongolian outlets under the en-US edition
        for q in ["site:ikon.mn", "site:gogo.mn", "site:news.mn", "site:montsame.mn", "Монгол", "Улаанбаатар",
                  "УИХ", "Засгийн газар", "Ерөнхий сайд", "Ерөнхийлөгч", "төсөв", "цас", "шүүх", "банк", "спорт"]:
            g += rss(GN + "/search", {"q": q + " when:2d", **en}, True)
        # ponytail: Google mixes in Russian/English; Mongolian titles are recognised by ө/ү
        items += [i for i in g if re.search("[өүӨҮ]", i["title"])]
    else:
        en = dict(hl="en-US", gl="US", ceid="US:en")
        items += rss(GN, en, True)
        for s in ["WORLD", "NATION", "BUSINESS", "TECHNOLOGY", "SPORTS", "ENTERTAINMENT", "SCIENCE"]:
            items += rss(f"{GN}/headlines/section/topic/{s}", en, True)
        terms, wiki = trends("US"), wiki_top()
        items += gdelt()
    # ponytail: regex junk filter for betting/promo spam, extend as it shows up
    junk = re.compile(r"promo code|odds|predictions|bet \$|live updates|horoscope|best deals", re.I)
    return [i for i in items if len(stems(i["title"])) >= 2 and not junk.search(i["title"])], terms, wiki


def cluster(items):
    st = [stems(i["title"]) for i in items]
    par = list(range(len(items)))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    # ponytail: O(n^2) pairwise, fine for ~1000 titles
    for a in range(len(items)):
        for b in range(a):
            if st[a] and st[b] and similar(st[a], st[b]):
                par[find(a)] = find(b)
    groups = {}
    for n, i in enumerate(items):
        groups.setdefault(find(n), []).append(i)
    return list(groups.values())


def prefixes(text):
    return {t[:5] for t in re.findall(r"\w+", text.lower()) if t not in STOP}


def covers(cl_prefixes, phrase):
    p = prefixes(phrase)
    return bool(p) and p <= cl_prefixes


def used_titles():
    files = [*ROOT.glob("editions/*/stories.json"), *ROOT.glob("archive/**/stories.json")]
    out = [s["headline"] for f in files for s in json.loads(f.read_text()) if s.get("headline")]
    for f in ROOT.glob("research/auto/*/*-picked.json"):
        out += [t for p in json.loads(f.read_text()) for t in p.get("titles", [])]
    return out


def is_used(titles, used_stems, jac=0.4):
    return any(len(u & s) >= 2 and len(u & s) / len(u | s) >= jac for s in map(stems, titles) for u in used_stems if u)


def resolve_google(url):
    # ponytail: 2 requests per link, only run for top clusters; keeps the google link on any failure
    try:
        gid = url.split("/articles/")[1].split("?")[0]
        page = requests.get(f"{GN}/articles/{gid}", headers=HEADERS, timeout=20).text
        sg, ts = (re.search(f'data-n-a-{k}="([^"]+)"', page).group(1) for k in ("sg", "ts"))
        inner = json.dumps(["garturlreq", [["X", "X", ["X", "X"], None, None, 1, 1, "US:en", None, 1, None, None, None,
                                            None, None, 0, 1], "X", "X", 1, [1, 1, 1], 1, 1, None, 0, 0, None, 0],
                            gid, int(ts), sg])
        p = requests.post("https://news.google.com/_/DotsSplashUi/data/batchexecute", timeout=20,
                          data="f.req=" + quote(json.dumps([[["Fbv4je", inner]]])),
                          headers={**HEADERS, "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"})
        return re.search(r'garturlres\\",\\"(.*?)\\"', p.text).group(1)
    except Exception as e:
        log(f"resolve failed: {e}")


def build(groups, terms, wiki, n=40):
    out = []
    for g in groups:
        doms = {i["domain"] for i in g}
        cs = set().union(*(prefixes(i["title"]) for i in g))
        trend = any(covers(cs, t) for t in terms)
        score = len(doms) + 2 * trend + any(covers(cs, w) for w in wiki)
        out.append((score, max(i["pub"] for i in g), trend, g))
    out.sort(key=lambda x: (x[0], len(x[3]), x[1]), reverse=True)
    return out[:n]


def finish(ranked):
    res, fails = [], 0
    for n, (score, pub, trend, g) in enumerate(ranked, 1):
        by = {}
        for i in sorted(g, key=lambda i: not i["direct"]):
            by.setdefault(i["domain"], i)
        picks = list(by.values())[:6]
        for i in picks:
            if not i["direct"] and fails < 3 and sum(p["direct"] for p in picks) < 2:
                u = resolve_google(i["url"])
                fails = 0 if u else fails + 1
                if u:
                    i["url"], i["direct"] = u, True
        picks.sort(key=lambda i: not i["direct"])
        titles = [i["title"] for i in g]
        res.append(dict(id=f"c{n:02d}", title=Counter(titles).most_common(1)[0][0], titles=sorted(set(titles)),
                        urls=[i["url"] for i in picks], domains=sorted({i["domain"] for i in g}), score=score,
                        trend=trend, published=pub.isoformat(), snippet=next((i["snippet"] for i in g if i["snippet"]), "")))
    return res


def selftest():
    assert stems("Trump signs the Budget Bill!") == {"trump", "signs", "budge", "bill"}
    assert stems("Монгол Улсын төсөв батлагдлаа") == {"монго", "улсын", "төсөв", "батла"}
    a = dict(title="Trump signs budget bill into law", domain="a.com")
    b = dict(title="President Trump signs the budget bill", domain="b.com")
    c = dict(title="Lakers beat Celtics in overtime thriller", domain="c.com")
    for x in (a, b, c):
        x.update(pub=NOW)
    gs = cluster([a, b, c])
    assert sorted(len(g) for g in gs) == [1, 2]
    top = build(gs, ["trump budget"], ["Lakers"], 2)
    assert top[0][0] == 4 and top[0][2] and top[1][0] == 2, top
    used = [stems("Trump signs budget bill")]
    assert is_used([a["title"]], used) and not is_used([c["title"]], used)
    print("selftest ok")


def main(edition):
    items, terms, wiki = collect(edition)
    log(f"{len(items)} items, {len(terms)} trend terms, {len(wiki)} wiki titles")
    groups = cluster(items)
    used = [stems(t) for t in used_titles()]
    kept = [g for g in groups if not is_used([i["title"] for i in g], used)]
    print(f"dropped {len(groups) - len(kept)} of {len(groups)} clusters as already used")
    res = finish(build(kept, terms, wiki))
    day = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d")
    path = ROOT / "research/auto" / day / f"{edition}-candidates.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(res, ensure_ascii=False, indent=1))
    for c in res:
        print(f"{c['id']} {c['score']:2d} {'T' if c['trend'] else ' '} {len(c['titles']):2d}t  {c['title'][:90]}")
    print(path)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    selftest() if arg == "--selftest" else main(arg) if arg in ("mongol", "world") else sys.exit(__doc__)
