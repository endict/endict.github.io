<script lang="py">
import endict
from browser import aio
importjs {browser as in_browser} from "$app/environment"

word: str
entries: list
before: str = None
after: str = None
form: str = None
# How the page was reached from another spelling: 1 a variant, 2 a misspelling, 0 an inflected form
variant: int = 0
# The word this one is also a form of (saw: see)
also: str = None

# A linked word's preview, opened once the pointer rests on it, and the word being waited for
peek = None
hovered = None
# Only where a pointer can hover: on a phone, a touch follows the link
HOVER = in_browser and js.matchMedia("(hover: hover)").matches
# How long the pointer rests on a word before its preview opens, in seconds
REST = 0.3

many => len(entries) > 1
recordings => next((e["a"] for e in entries if e.get("a")), [])


def escape(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def links(words):
    """Words as links, in plain HTML to keep the prerendered pages light; a word without an
    article is written grey, without a link."""
    return ", ".join(f'<span class="unlinked">{escape(w[0])}</span>' if isinstance(w, list)
                     else f'<a href="{endict.href(w)}">{escape(w)}</a>' for w in words)


# British, American or unnamed: the accents the headword's line gives, the others on a line below it
MAIN = ("", "UK", "US")


def main(said):
    return [s for s in said or [] if s[0] in MAIN]


def others(said):
    return [s for s in said or [] if s[0] not in MAIN]


def alike(homophones):
    """Homophones as links, each with the accents it holds in when it does not always (« non-rhotic »)."""
    return ", ".join(links([w]) + (f' <span class="note">({escape(note)})</span>' if note else "") for w, note in homophones)


def emphasize(example):
    """An example with the headword's occurrences set apart, as the Wiktionary marks them."""
    text, spans = example[0], example[2]
    out, last = "", 0
    for start, end in spans:
        out += escape(text[last:start]) + "<b>" + escape(text[start:end]) + "</b>"
        last = end
    return out + escape(text[last:])


def signature(source):
    """A quotation's source as (author, year): « Charles Dickens, 1842 »."""
    author, _, year = source.rpartition(", ")
    return (author, year) if author and year.isdigit() else (source, "")


def numbers(senses):
    """The senses' marks: 1, 2, 3… and a, b, c… for the subsenses of a sense, as on paper."""
    out, top, sub = [], 0, 0
    for sense in senses:
        if sense.get("u") and top:
            sub += 1
            out.append("abcdefghijklmnopqrstuvwxyz"[min(sub, 26) - 1])
        else:
            top, sub = top + 1, 0
            out.append(str(top))
    return out


def told(n, field):
    """A pronunciation or an etymology, said once for homographs that share it."""
    value = entries[n].get(field)
    return value if value and (n == 0 or entries[n - 1].get(field) != value) else None


def play(path):
    js.Audio.new(endict.audio(path)).play()


def linked(element):
    """The link an event happened in and the word it leads to, if it leads to another word: a
    lone link names its word, a list's link only by its address, as words live at the root."""
    # Away from any link, closest() raises rather than answering nothing
    try:
        link = element.closest("a[data-word], .see a, .tail a")
    except KeyError:
        return None, None
    if not link:
        return None, None
    return link, link.getAttribute("data-word") or js.decodeURIComponent(link.pathname).strip("/")


def cited(element):
    """The signature an event happened in and its quotation's full reference, if it has one."""
    try:
        source = element.closest("[data-ref]")
    except KeyError:
        return None, None
    return (source, source.getAttribute("data-ref")) if source else (None, None)


async def open_peek(link, target, ref=None):
    """A word's preview, or a quotation's full reference, once the pointer rests on it."""
    waited = ref or target
    if not waited or waited == hovered:
        return
    hovered := waited
    peek := None
    await aio.sleep(REST)
    if hovered != waited:
        return
    shown = None if ref else await endict.preview(target)
    if hovered != waited or not (ref or shown):
        return
    # Below the link, or above it near the bottom of the window; never past its right edge
    box = link.getBoundingClientRect()
    below = box.bottom + 190 < js.window.innerHeight
    left = max(8, min(box.left, js.window.innerWidth - 352))
    top = box.bottom + 8 if below else None
    bottom = None if below else js.window.innerHeight - box.top + 8
    if ref:
        peek := {"ref": ref, "left": left, "top": top, "bottom": bottom}
    else:
        peek := {"ref": None, "word": shown["word"], "pos": shown["pos"], "labels": shown["labels"],
                 "gloss": shown["gloss"], "left": left, "top": top, "bottom": bottom}


async def on_over(event):
    if HOVER:
        link, target = linked(event.target)
        if link:
            await open_peek(link, target)
        else:
            source, ref = cited(event.target)
            await open_peek(source, None, ref)


async def on_focus(event):
    link, target = linked(event.target)
    await open_peek(link, target)


def close():
    hovered := None
    peek := None


def on_out(event):
    link, target = linked(event.target)
    if not link:
        link, target = cited(event.target)
    # Moving from a link to the bold or italic inside it is not leaving it
    if target and not (event.relatedTarget and link.contains(event.relatedTarget)):
        close()
</script>

<svelte:window onscroll={close} />

<article class="article" lang="en" onmouseover={on_over} onmouseout={on_out} onfocusin={on_focus} onfocusout={on_out}>
    {#if before or after}
        <nav class="running" aria-label="Neighbouring words">
            {#if before}<a href={endict.href(before)} data-word={before} rel="prev">‹ {before}</a>{:else}<span></span>{/if}
            {#if after}<a href={endict.href(after)} data-word={after} rel="next">{after} ›</a>{/if}
        </nav>
    {/if}
    {#if form}<p class="from">“{form}”, {"misspelling" if variant == 2 else "variant" if variant else "form"} of:</p>{/if}
    {#if also and not form}<p class="from">“{word}” is also a form of <a href={endict.href(also, word)} data-word={also}>{also}</a>.</p>{/if}

    {#each entries as entry, n}
        {sound => told(n, "i")}
        {said_alike => told(n, "ho")}
        {etymology => told(n, "e")}
        {numbered => len(entry.s) > 1}
        {marks => numbers(entry.s)}
        <section class="entry" class:numbered>
            <p class="lemma">
                {#if many}<span class="homograph">{n + 1}.</span>{/if}<span class="headword">{word}</span>{#if entry.get("va")}{" "}<i>or</i>{" "}{#each entry.va as other, j}{", " if j else ""}<span class="headword variant">{other}</span>{/each}{/if}
                {#each main(sound) as said}<span class="phon">{#if said[0]}<span class="accent">{said[0]}</span>{" "}{/if}{said[1]}</span>{" "}{/each}
                {#if n == 0}
                    {#each main(recordings) as heard}
                        <button class="play" onclick={lambda: play(heard[1])} aria-label={"Listen" + (f" ({heard[0]})" if heard[0] else "")}>
                            <svg viewBox="0 0 20 20" aria-hidden="true"><path class="cone" d="M3 7.5 H 6 L 10 4 V 16 L 6 12.5 H 3 Z" /><path d="M13 7 Q 14.6 10 13 13 M15.5 5 Q 18.4 10 15.5 15" /></svg>{#if heard[0]}<span class="accent">{heard[0]}</span>{/if}
                        </button>
                    {/each}
                {/if}
                <span class="pos">{entry.p}</span>
                {#if entry.get("fm")}<span class="forms">({#each entry.fm as other, j}{", " if j else ""}<b>{other}</b>{/each})</span>{/if}
                {#if etymology}<span class="etymology">— {#if isinstance(etymology, list)}{#each etymology as part}{#if isinstance(part, list)}<a href={endict.href(part[-1])} data-word={part[-1]}>{part[0]}</a>{:else}{part}{/if}{/each}{:else}{etymology}{/if}</span>{/if}
            </p>
            {#if others(sound) or (n == 0 and others(recordings))}
                <p class="accents">
                    {#each others(sound) as said}<span class="phon"><span class="accent">{said[0]}</span>{" "}{said[1]}</span>{" "}{/each}
                    {#if n == 0}
                        {#each others(recordings) as heard}
                            <button class="play" onclick={lambda: play(heard[1])} aria-label={f"Listen ({heard[0]})"}>
                                <svg viewBox="0 0 20 20" aria-hidden="true"><path class="cone" d="M3 7.5 H 6 L 10 4 V 16 L 6 12.5 H 3 Z" /><path d="M13 7 Q 14.6 10 13 13 M15.5 5 Q 18.4 10 15.5 15" /></svg><span class="accent">{heard[0]}</span>
                            </button>
                        {/each}
                    {/if}
                </p>
            {/if}

            {#each entry.s as sense, i}
                <p class="sense" class:sub={sense.get("u") and not marks[i].isdigit()}>
                    {#if numbered}<b class="number">{marks[i]}</b>{/if}
                    {#if sense.get("l")}<span class="label">{", ".join(sense.l)}</span>{/if}
                    {sense.d}
                    {#if sense.get("sy")}<span class="see">➙ {@html links(sense.sy)}</span>{/if}
                    {#each sense.get("x", []) as example, j}
                        {" "}{#if j}<span class="diamond">◆</span>{" "}{/if}{#if example[1]}
                            <span class="quote">“<i>{@html emphasize(example)}</i>”</span> <span class="source" data-ref={example[3] if len(example) > 3 else None}><span class="author">{signature(example[1])[0]}</span>{#if signature(example[1])[1]}<span class="year">{", " + signature(example[1])[1]}</span>{/if}</span>
                        {:else}
                            <i class="example">{@html emphasize(example)}</i>
                        {/if}
                    {/each}
                    {#if sense.get("an")}<span class="see"><span class="label">ant.</span> {@html links(sense.an)}</span>{/if}
                </p>
            {/each}

            {#if said_alike}<p class="tail"><span class="label">homophones</span> {@html alike(said_alike)}</p>{/if}
            {#if entry.get("sy")}<p class="tail"><span class="label">syn.</span> {@html links(entry.sy)}</p>{/if}
            {#if entry.get("an")}<p class="tail"><span class="label">ant.</span> {@html links(entry.an)}</p>{/if}
            {#if entry.get("de")}<p class="tail derived"><span class="label">derived terms</span> {@html links(entry.de)}</p>{/if}
            {#if entry.get("ap")}<p class="tail"><span class="label">related terms</span> {@html links(entry.ap)}</p>{/if}
        </section>
    {/each}

    <p class="credit">
        From the <a href={endict.wiktionary(word)} target="_blank" rel="noopener">Wiktionary entry “{word}”</a>,
        which anyone can correct or complete.
    </p>
</article>

{#if peek}
    <div class="peek" role="tooltip" style:left="{peek.left}px" style:top={f"{peek.top}px" if peek.top is not None else None} style:bottom={f"{peek.bottom}px" if peek.bottom is not None else None}>
        {#if peek.ref}
            <p>{peek.ref}</p>
        {:else}
            <p><span class="peek-word">{peek.word}</span> <span class="pos">{peek.pos}</span></p>
            <p>{#if peek.labels}<span class="label">{", ".join(peek.labels)}</span>{" "}{/if}{peek.gloss}</p>
        {/if}
    </div>
{/if}

<style>
    /* A dictionary column: justified, hyphenated, its headwords and numbers in the second colour */
    .article {
        max-width: 41rem;
        margin: 0 auto;
        font-size: 1.1rem;
        line-height: 1.55;
    }

    .running {
        display: flex;
        justify-content: space-between;
        gap: 1rem;
        margin: 0 0 1.8rem;
        padding-bottom: 0.45rem;
        border-bottom: 1px solid var(--ink);
        font-family: var(--small-caps);
        text-transform: lowercase;
        letter-spacing: 0.03em;
        font-size: 0.98rem;
    }

    .running a {
        color: var(--ink-soft);
        text-decoration: none;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }

    .running a:hover {
        color: var(--accent);
    }

    .from {
        margin: 0 0 0.3rem;
        font-style: italic;
        color: var(--ink-soft);
    }

    .entry {
        margin: 0 0 1.9rem;
    }

    .lemma {
        margin: 0 0 0.55rem;
        text-align: left;
        hyphens: manual;
    }

    .homograph,
    .headword {
        font-family: var(--narrow);
        font-weight: 700;
        color: var(--accent);
    }

    .homograph {
        font-size: 1.15rem;
        margin-right: 0.3rem;
    }

    .headword {
        font-size: 1.55rem;
        line-height: 1.2;
        text-transform: uppercase;
        letter-spacing: 0.015em;
    }

    .variant {
        font-size: 1.2rem;
    }

    .phon {
        font-family: var(--narrow);
        font-size: 1.05rem;
        letter-spacing: 0.01em;
        white-space: nowrap;
    }

    .play {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 1.6rem;
        height: 1.6rem;
        margin: 0 0.1rem;
        padding: 0;
        vertical-align: -0.35rem;
        border: 0;
        border-radius: 50%;
        background: none;
        color: var(--accent);
        cursor: pointer;
    }

    .play:hover {
        background: var(--accent-haze);
    }

    .play svg {
        width: 1.1rem;
        height: 1.1rem;
        fill: none;
        stroke: currentColor;
        stroke-width: 1.5;
        stroke-linecap: round;
        stroke-linejoin: round;
    }

    .play .cone {
        fill: currentColor;
    }

    .pos {
        font-style: italic;
    }

    /* The accent before a transcription or on a recording's button (UK, US, Australia…), in small capitals */
    .accent {
        font-family: var(--small-caps);
        font-size: 0.8rem;
        letter-spacing: 0.04em;
        color: var(--ink-soft);
    }

    .play:has(.accent) {
        width: auto;
        gap: 0.15rem;
        padding: 0 0.35rem 0 0.2rem;
        border-radius: 999px;
    }

    .play .accent {
        color: var(--accent);
    }

    .accents {
        margin: -0.3rem 0 0.55rem;
        text-align: left;
    }

    .accents .phon {
        margin-right: 0.3rem;
    }

    .forms b {
        font-weight: 600;
    }

    .etymology {
        font-size: 0.93em;
        color: var(--ink-soft);
    }

    .sense,
    .tail {
        margin: 0 0 0.45rem;
        text-align: justify;
        hyphens: auto;
    }

    .numbered .sense,
    .numbered .tail {
        position: relative;
        padding-left: 1.7rem;
    }

    .number {
        position: absolute;
        left: 0;
        width: 1.15rem;
        text-align: right;
        font-family: var(--narrow);
        font-weight: 700;
        color: var(--accent);
    }

    /* A subsense, lettered under its sense */
    .numbered .sub {
        padding-left: 3rem;
    }

    .sub .number {
        left: 1.3rem;
        font-style: italic;
        font-weight: 600;
    }

    /* Labels, authors and cross-references in true small capitals, as on paper: the authors keep
       their capitals, the rest is all small capitals */
    .label,
    .author,
    .see :global(a) {
        font-family: var(--small-caps);
        font-size: 0.92em;
        letter-spacing: 0.025em;
    }

    .label,
    .see :global(a) {
        text-transform: lowercase;
    }

    .label {
        color: var(--ink-soft);
        margin-right: 0.15em;
    }

    .see {
        color: var(--accent);
    }

    .see :global(a),
    .tail :global(a),
    .etymology a {
        color: var(--accent);
        text-decoration: none;
    }

    .see :global(a:hover),
    .tail :global(a:hover),
    .etymology a:hover {
        text-decoration: underline;
        text-underline-offset: 0.18em;
    }

    .quote :global(b),
    .example :global(b) {
        font-weight: 600;
    }

    .diamond {
        font-size: 0.7em;
        vertical-align: 0.12em;
        color: var(--accent);
    }

    .year {
        color: var(--ink-soft);
    }

    /* A word the dictionary has no article for: written, not linked, and seen to be so */
    .article :global(.unlinked) {
        color: var(--ink-soft);
    }

    .tail :global(.note) {
        color: var(--ink-soft);
        font-style: italic;
    }

    .see :global(.unlinked) {
        font-family: var(--small-caps);
        font-size: 0.92em;
        text-transform: lowercase;
        letter-spacing: 0.025em;
    }

    .derived :global(a),
    .derived :global(.unlinked) {
        font-weight: 600;
    }

    .derived :global(a) {
        color: var(--ink);
    }

    .derived :global(a:hover) {
        color: var(--accent);
    }

    /* A linked word's first sense, as a slip laid on the page */
    .peek {
        position: fixed;
        z-index: 30;
        width: max-content;
        max-width: min(21rem, calc(100vw - 16px));
        padding: 0.6rem 0.85rem 0.7rem;
        background: var(--white);
        border: 1px solid var(--rule-strong);
        border-radius: 0.45rem;
        box-shadow: 0 10px 30px rgba(28, 27, 25, 0.14);
        font-size: 1rem;
        line-height: 1.45;
        pointer-events: none;
        animation: peek 0.14s ease-out;
    }

    .peek p {
        margin: 0;
    }

    .source[data-ref] {
        cursor: help;
    }

    .peek-word {
        font: 700 1.08rem/1.2 var(--narrow);
        text-transform: uppercase;
        letter-spacing: 0.015em;
        color: var(--accent);
    }

    @keyframes peek {
        from {
            opacity: 0;
            transform: translateY(3px);
        }
    }

    .credit {
        margin-top: 2.2rem;
        padding-top: 0.8rem;
        border-top: 1px solid var(--rule);
        font-size: 0.92rem;
        color: var(--ink-faint);
    }

    .credit a {
        color: inherit;
    }

    @media (max-width: 560px) {
        /* A narrow column justified opens holes between its words: it stays ragged */
        .article {
            font-size: 1.04rem;
        }

        .sense,
        .tail {
            text-align: left;
        }

        .headword {
            font-size: 1.3rem;
        }

        .numbered .sense,
        .numbered .tail {
            padding-left: 1.4rem;
        }

        .number {
            width: 0.95rem;
        }

        .numbered .sub {
            padding-left: 2.5rem;
        }

        .sub .number {
            left: 1.1rem;
        }
    }
</style>
