"""After the build, every word that has no page of its own gets a symbolic link to the shared page
(404.html), so that its address answers as any page does: GitHub's action that packs the site turns
each link into a copy, which counts in the site's size (build.py leaves room for them)."""
import gzip
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
DATA = ROOT / "static" / "_"


def addressable(word):
    """Whether a word's address can be a path of the site: no empty, . or .. step in it."""
    return all(step not in ("", ".", "..") for step in word.split("/"))


def main():
    made = skipped = 0
    for path in sorted((DATA / "i").glob("*.json.gz")):
        for word, _, _ in json.loads(gzip.decompress(path.read_bytes())):
            page = BUILD / word / "index.html"
            if not addressable(word) or set(word) & set("%?#\\") or word.startswith("_") or page.exists() or page.is_symlink():
                continue
            try:
                page.parent.mkdir(parents=True, exist_ok=True)
                page.symlink_to(os.path.relpath(BUILD / "404.html", page.parent))
                made += 1
            except OSError:
                # A name too long for the disk, or a step that is already a file
                skipped += 1
    print(made, "links to the shared page,", skipped, "addresses left out")


main()
