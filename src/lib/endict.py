# The dictionary's files, as the build cut and gzipped them, each fetched once and kept:
# headwords and inflected forms by their first letters, articles by the hundred.

__js__ = {"#lib/stats.json?raw": ["default as stats"], "#lib/files.js": ["serverFile as server_file"]}

STATS = from_json(stats)
WIKTIONARY = "https://en.wiktionary.org/wiki/"
# How a page reached from another spelling names it, by the kind the build gave that spelling
FROM = {0: "?from=", 1: "?variant=", 2: "?misspelling="}
COMMONS = "https://upload.wikimedia.org/wikipedia/commons/transcoded/"
FILES = {}


def key(word):
    """A word as the search compares it: lower case, no accents, ligatures spelt out."""
    # Nothing to strip from a plain ASCII word, 99 % of them: the builds' busiest call
    if word.isascii():
        return word.lower()
    text = word.lower().replace("œ", "oe").replace("æ", "ae").replace("’", "'")
    text = js.String.new(text).normalize("NFKD")
    return "".join(c for c in text if not "̀" <= c <= "ͯ")


def bucket(word, size):
    """The file a word's index line lives in: its first letters, anything else as « _ »."""
    k = key(word)
    return "".join(c if "a" <= c <= "z" else "_" for c in (k + "___")[:size])


def href(word, form=None, variant=0):
    """A word's page, at the root of the site; reached from an inflected form, a variant or a
    misspelling, which the page then names."""
    link = "/" + js.encodeURIComponent(word) + "/"
    if not form:
        return link
    return link + FROM[variant or 0] + js.encodeURIComponent(form)


def asked(url):
    """The word of a page's address, the whole path: a word may hold a slash (km/h), which the
    router turns back into a real one."""
    return js.decodeURIComponent(url.pathname).strip("/")


def wiktionary(word):
    return WIKTIONARY + js.encodeURIComponent(word.replace(" ", "_")) + "#English"


def audio(path):
    """A recording on Wikimedia Commons, transcoded to MP3: a/a9/En-us-cat.ogg."""
    return COMMONS + path + "/" + path.split("/")[-1] + ".mp3"


async def fetch(path):
    """A gzipped JSON file of the dictionary, unpacked, read from the disk while the site is built;
    None if it does not exist."""
    if path in FILES:
        return FILES[path]
    # Prerendering reads its way through the whole dictionary: only the latest files are kept
    if len(FILES) > 64:
        FILES.clear()
    response = await server_file(path)
    if response is False:
        response = await js.fetch(path)
    if not response.ok:
        FILES[path] = None
        return None
    buffer = await response.arrayBuffer()
    head = js.Uint8Array.new(buffer, 0, 2)
    # A server may have unpacked it already, if it took the file for a compressed transfer
    if head[0] == 0x1F and head[1] == 0x8B:
        stream = js.Response.new(buffer).body.pipeThrough(js.DecompressionStream.new("gzip"))
        text = await js.Response.new(stream).text()
    else:
        text = js.TextDecoder.new().decode(buffer)
    # A server may answer a missing file with a page of its own
    try:
        FILES[path] = from_json(text)
    except Exception:
        FILES[path] = None
    return FILES[path]


def first(lines, k):
    """Where the first line at or after a key sits, in lines sorted by key."""
    low, high = 0, len(lines)
    while low < high:
        middle = (low + high) // 2
        if key(lines[middle][0]) < k:
            low = middle + 1
        else:
            high = middle
    return low


def same(lines, k, start=None):
    """The lines whose word has exactly this key."""
    out = []
    i = first(lines, k) if start is None else start
    while i < len(lines) and key(lines[i][0]) == k:
        out.append(lines[i])
        i += 1
    return out


async def headwords(k):
    return await fetch(f"/_/i/{bucket(k, 2)}.json.gz") or []


# The index files in the dictionary's order
INDEX = list(STATS["index"])
# The least weight of a word the running head names: rarer words and locutions (with a space) are
# passed over, as a paper dictionary would have them under their word
NOTABLE = 3


async def neighbour(k, place, step):
    """The nearest word common enough for the running head, before (step -1) or after (step 1) the
    word at this place of its index file; not one spelt alike but for capitals or accents, which the
    capitals of the head would show the same (cat, CAT)."""
    at = INDEX.index(bucket(k, 2))
    lines = await headwords(k)
    i = place + step
    while True:
        while 0 <= i < len(lines):
            if lines[i][2] >= NOTABLE and " " not in lines[i][0] and key(lines[i][0]) != k:
                return lines[i][0]
            i += step
        at += step
        if not 0 <= at < len(INDEX):
            return None
        lines = await fetch(f"/_/i/{INDEX[at]}.json.gz") or []
        i = 0 if step > 0 else len(lines) - 1


async def forms(k):
    return await fetch(f"/_/f/{bucket(k, 3)}.json.gz") or []


def rank(line):
    """Common words first, then short ones; acronyms and capitalised words after their equals."""
    word = line[0]
    return (-line[2], word != word.lower(), len(word), word)


def one_spelling(lines):
    """Lines in their order, keeping one of the spellings that differ only by capitals or
    separators (Write-Up, write-up), the lower-case one if there is one."""
    kept = {}
    order = []
    for line in lines:
        same_word = "".join(c for c in line[0].lower() if c.isalnum())
        if same_word not in kept:
            kept[same_word] = line
            order.append(same_word)
        elif kept[same_word][0] != kept[same_word][0].lower() and line[0] == line[0].lower():
            kept[same_word] = line
    return [kept[w] for w in order]


async def suggest(text, limit=8):
    """The headwords that begin as the text does, the most common first; every headword spelt as
    typed comes first, however rare (OK, then KO and the go term ko), the one written exactly so
    leading, capitals counted only if some were typed; an inflected form typed whole leads to its
    headword."""
    typed = text.strip()
    capitals = typed != typed.lower()
    k = key(typed)
    if not k:
        return []
    lines = await headwords(k)
    start = first(lines, k)
    exact = same(lines, k, start)
    rest = lines[start + len(exact):first(lines, k + "￿")]
    # A short beginning matches thousands of words: the rarest are left out of the ranking
    if len(rest) > 2000:
        rest = [line for line in rest if line[2] >= 3] or rest[:2000]
    # Typed in lower case, a word chooses no capitals: « ko » finds the boxer's KO before the go term
    exact = sorted(exact, key=lambda line: ((line[0] if capitals else line[0].lower()) != typed, rank(line)))
    found = [{"word": line[0]} for line in exact + one_spelling(sorted(rest, key=rank)[:limit * 2])][:limit]
    if len(k) >= 3:
        inflected = await forms(k)
        # A form typed whole leads to its word, after the headwords spelt so (saw, then saw → see)
        for line in reversed(same(inflected, k)):
            found.insert(len(exact), {"word": line[1], "form": line[0], "variant": line[2] if len(line) > 2 else 0})
        # The other spellings of a headword begin as typed too (colo… for colour, which leads to color)
        start = first(inflected, k)
        shown = {item["word"] for item in found}
        for line in inflected[start:first(inflected, k + "￿")]:
            if len(line) > 2 and line[1] not in shown and len(found) < limit:
                found.append({"word": line[1], "form": line[0], "variant": line[2]})
                shown.add(line[1])
    return found[:limit]


async def find(word, neighbours=True):
    """A word's article, or where to go instead: the headword of an inflected form, the words
    spelt alike but for accents or capitals, or nothing."""
    k = key(word)
    lines = await headwords(k)
    start = first(lines, k)
    alike = same(lines, k, start)
    exact = next((line for line in alike if line[0] == word), None)
    inflected = same(await forms(k), k)
    written = next((line for line in inflected if line[0] == word), None)
    if exact:
        n = exact[1]
        shard = await fetch(f"/_/a/{n}.json.gz")
        if not neighbours:
            return {"word": word, "entries": shard[word]}
        # A word that is also a form of another says so (saw: see)
        also = written[1] if written and len(written) == 2 else None
        place = start + alike.index(exact)
        return {"word": word, "entries": shard[word], "also": also,
                "before": await neighbour(k, place, -1), "after": await neighbour(k, place, 1)}
    # A form or a variant written exactly so leads to its word before the words spelt alike (colour: color)
    if written:
        return {"go": written[1], "form": written[0], "variant": written[2] if len(written) > 2 else 0}
    if len(alike) == 1:
        return {"go": alike[0][0]}
    if alike:
        return {"choices": [line[0] for line in alike]}
    if inflected:
        line = inflected[0]
        return {"go": line[1], "form": line[0], "variant": line[2] if len(line) > 2 else 0}
    return {"missing": True, "near": await suggest(word)}


PREVIEWS = {}
# Beyond this, a definition in a preview stops on an ellipsis
PREVIEW_LENGTH = 220


async def preview(word):
    """What a linked word's preview shows: its headword, part of speech and first sense; an
    inflected form or a spelling without accents shows its headword's. None if it has no article."""
    if word in PREVIEWS:
        return PREVIEWS[word]
    found = await find(word, False)
    if found.get("go"):
        found = await find(found["go"], False)
    elif found.get("choices"):
        found = await find(found["choices"][0], False)
    shown = None
    if found.get("entries"):
        entry = found["entries"][0]
        sense = entry["s"][0]
        gloss = sense["d"]
        if len(gloss) > PREVIEW_LENGTH:
            gloss = gloss[:PREVIEW_LENGTH].rsplit(" ", 1)[0] + "…"
        shown = {"word": found["word"], "pos": entry["p"], "labels": sense.get("l", []), "gloss": gloss}
    PREVIEWS[word] = shown
    return shown


def count(n):
    """A number as English prints it, with commas between thousands."""
    digits = str(n)
    groups = []
    while digits:
        groups.insert(0, digits[-3:])
        digits = digits[:-3]
    return ",".join(groups)
