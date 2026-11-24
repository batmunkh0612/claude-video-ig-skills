import re
import sys
from pathlib import Path

ORDER = ["CC BY-SA 4.0", "CC BY 4.0", "CC BY-SA 3.0", "CC BY 3.0", "CC BY-SA 2.5", "CC BY 2.5", "CC BY-SA 2.0", "CC BY 2.0"]
AI_NOTE = "Скрипт, дуу хоолой: AI (elevenlabs.io)"


def split_author(author):
    title = re.search(r"«([^»]+)»", author)
    name = re.sub(r"\s*\([^)]*\)", "", author.split(", «")[0]).strip()
    return name, (re.sub(r"\.(jpe?g|png|tiff?|webm|mp4)$", "", title.group(1), flags=re.I) if title else None)


def credit_line(pairs):
    groups = {}
    for author, licence in pairs:
        if not licence.startswith("CC BY"):
            continue
        name, title = split_author(author)
        entry = f"{name} «{title}»" if title and not licence.endswith("4.0") else name
        groups.setdefault(licence, [])
        if entry not in groups[licence]:
            groups[licence].append(entry)
    ranked = sorted(groups, key=lambda lic: ORDER.index(lic) if lic in ORDER else len(ORDER))
    credits = "; ".join(f"{', '.join(groups[lic])} ({lic})" for lic in ranked)
    return f"Зураг (Wikimedia Commons, засварласан): {credits} · {AI_NOTE}" if credits else AI_NOTE


def pairs_from_credits(path):
    pairs = []
    for row in Path(path).read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in row.strip().strip("|").split(" | ")]
        if len(cells) == 7 and cells[0].isdigit():
            licence = re.sub(r"^\[([^\]]+)\]\(.*\)$", r"\1", cells[4])
            pairs.append((cells[3], licence))
    return pairs


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    print(credit_line(pairs_from_credits(root / "editions" / sys.argv[1] / "CREDITS.md")))
