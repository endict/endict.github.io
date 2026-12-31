# Checks that the dictionary's files are all there and agree: every index file the stats name,
# every article file an index line points to, every word a form leads to.

import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "static" / "_"
stats = json.loads((ROOT / "src" / "lib" / "stats.json").read_text(encoding="utf-8"))
problems = []

articles, headwords = set(), set()
for name in stats["index"]:
    path = STATIC / "i" / f"{name}.json.gz"
    if not path.exists():
        problems.append(f"missing index file {path.name}")
        continue
    lines = json.load(gzip.open(path, "rt", encoding="utf-8"))
    headwords.update(line[0] for line in lines)
    articles.update(line[1] for line in lines)
for shard in sorted(articles):
    if not (STATIC / "a" / f"{shard}.json.gz").exists():
        problems.append(f"missing article file {shard}")
if len(headwords) != stats["words"]:
    problems.append(f"{len(headwords)} headwords in the index, {stats['words']} in the stats")

forms = 0
for path in sorted((STATIC / "f").glob("*.json.gz")):
    for line in json.load(gzip.open(path, "rt", encoding="utf-8")):
        forms += 1
        if line[1] not in headwords:
            problems.append(f"« {line[0]} » leads to « {line[1]} », which has no article")

if problems:
    print("\n".join(problems[:20]))
    raise SystemExit(1)
print(f"{len(headwords)} words in {len(stats['index'])} index files, {len(articles)} article files, {forms} forms: OK")
