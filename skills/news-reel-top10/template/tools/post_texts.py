"""Write an edition's CREDITS.md, caption.txt and comments.txt from its stories, sources.json and the picture record
tools/find_photos.py left in research/auto/media-<edition>.json.

  EDITION=mongol-1 python3 tools/post_texts.py
"""

import json

import edition
from credit_line import credit_line

ED = edition.NAME
media = json.loads((edition.ROOT / "research" / "auto" / f"media-{ED}.json").read_text())
sources = json.loads((edition.DIR / "sources.json").read_text())
meta = json.loads((edition.DIR / "edition.json").read_text())
stories = {s["rank"]: s for s in json.loads((edition.DIR / "stories.json").read_text())}
used = {m["file"] for s in stories.values() for m in s["media"]}
date = meta["asOf"].split("-")[0]
mongol = ED.startswith("mongol")

rows, credit_lines, pairs = [], [], []
for r in range(5, 0, -1):
    for m in media.get(str(r), []):
        if m["file"] not in used:
            continue
        pairs.append((m["author"], m["licence"]))
        tag = ("Архив" if m["kind"] == "file" else "Жишээ") + (" бичлэг" if m["file"].endswith(".mp4") else " зураг")
        lic = f"[{m['licence']}]({m['licence_url']})" if m.get("licence_url") else m["licence"]
        rows.append(f"| {r} | `{m['file']}` | {m.get('shows', '')} | {m['author']} | {lic} | {m['source_page']} | {tag} |")
        line = f"#{r} {m['author']} · {m['licence']}{' ' + m['licence_url'] if m.get('licence_url') else ''} · {m['source_page']}"
        if line not in credit_lines:
            credit_lines.append(line)

(edition.DIR / "CREDITS.md").write_text(
    f"# Picture credits\n\nEvery picture in the {ED} reel ({meta['label']}, {date}), found by tools/find_photos.py on "
    "Wikimedia Commons and Wikidata, licence-filtered by code. Each photo is cropped to 9:16, zoomed, darkened and "
    "overlaid with text; the modified versions are shared under the same licence as the original.\n\n"
    "| # | File | Shows | Author | Licence | Source | On screen |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")

first = f"Эх сурвалжууд ({date}):\n\n" + "\n\n".join(
    f"#{r} {stories[r]['headline']}\n" + "\n".join(f"{u.split('/')[2].removeprefix('www.')} {u}" for u in sources[str(r)]["urls"])
    for r in range(5, 0, -1))
parts, cur = [], "Зураг (бүгд чөлөөт лицензтэй, тайрч, бараантуулж, текст нэмсэн; өөрчилсөн хувилбар нь ижил лицензтэй):\n"
for line in credit_lines:
    if len(cur) + len(line) > 2150:
        parts.append(cur.strip())
        cur = "Зураг (үргэлжлэл):\n"
    cur += line + "\n"
notes = ("Тэмдэглэл:\nСкриптийг AI бичиж, ElevenLabs (elevenlabs.io)-ийн AI дуу хоолойгоор уншуулсан.\n"
         "Зарим мэдээ үргэлжилж байгаа тул нөхцөл байдал өөрчлөгдөж болно.\n"
         "Зураг, бичлэгийн зохиогч, лиценз: бусад коммент дээр.")
comments = [first[:2190]] + parts + [cur.strip(), notes]
(edition.DIR / "comments.txt").write_text(
    "\n\n".join(f"===== Коммент {k + 1} ({len(c)} тэмдэгт) =====\n{c}" for k, c in enumerate(comments)) + "\n")

caption = (f"{meta['label'].capitalize()} ТОП 5, {date}: " + " · ".join(stories[r]["headline"] for r in range(1, 6))
           + f"\n\n#мэдээ #{'монголмэдээ' if mongol else 'гадаадмэдээ'} #топ5\n\n{credit_line(pairs)}\n")
(edition.DIR / "caption.txt").write_text(caption)
print(f"{ED}: {len(rows)} pictures credited, {len(comments)} comments, caption {len(caption)} characters")
