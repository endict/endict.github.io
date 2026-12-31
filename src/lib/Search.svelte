<script lang="py">
import endict
importjs {goto} from "$app/navigation"

big: bool = False
autofocus: bool = False

# Two searches may share a page, the masthead's and the missing word's: ids of their own
uid = props_id()
query = ""
found = []
active = 0
open = False
field = None
raised = False


def rise():
    """On a phone the home page's search goes up under the masthead, so that its list opens above
    the keyboard."""
    if big and not raised and js.matchMedia("(max-width: 40rem)").matches:
        raised := True
        js.setTimeout(lambda: field.form.scrollIntoView({"block": "start", "behavior": "smooth"}), 50)


def lower():
    open := False
    raised := False


async def on_input():
    rise()
    asked = query
    results = await endict.suggest(asked)
    # A slower answer to an older query is let go
    if asked == query:
        found := results
        active := 0
        open := len(results) > 0


def go(item):
    open := False
    query := ""
    field.blur()
    goto(endict.href(item["word"], item.get("form"), item.get("variant")))


def submit(event):
    event.preventDefault()
    if open and found:
        go(found[active])
    elif query.strip():
        go({"word": query.strip()})


def on_key(event):
    if event.key == "ArrowDown" and open:
        event.preventDefault()
        active := (active + 1) % len(found)
    elif event.key == "ArrowUp" and open:
        event.preventDefault()
        active := (active - 1) % len(found)
    elif event.key == "Escape":
        open := False


def on_blur():
    # The list stays the time a click on it takes to land
    js.setTimeout(lower, 150)
</script>

<form class="search" class:big role="search" onsubmit={submit}>
    <svg class="glass" viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5" /><path d="M12.8 12.8 L 17 17" /></svg>
    <input
        bind:this={field}
        bind:value={query}
        oninput={on_input}
        onkeydown={on_key}
        onpointerdown={rise}
        onfocus={lambda: (open := len(found) > 0 and query != "")}
        onblur={on_blur}
        type="search"
        placeholder="Look up a word"
        aria-label="Look up a word"
        autocomplete="off"
        autocapitalize="off"
        spellcheck="false"
        enterkeyhint="search"
        role="combobox"
        aria-expanded={open}
        aria-controls="{uid}-list"
        aria-autocomplete="list"
        {autofocus}
    />
    {#if open}
        <ul id="{uid}-list" class="list" role="listbox">
            {#each found as item, i}
                <li role="option" aria-selected={i == active}>
                    <a href={endict.href(item.word, item.get("form"), item.get("variant"))} class:active={i == active} onmousedown={lambda event: event.preventDefault()} onclick={lambda event: (event.preventDefault(), go(item))}>
                        {#if item.get("form")}<span class="form">{item.form}</span><span class="to">→</span>{/if}
                        <span class="word">{item.word}</span>
                    </a>
                </li>
            {/each}
        </ul>
    {/if}
</form>
{#if raised}<div class="room" aria-hidden="true"></div>{/if}

<style>
    .search {
        position: relative;
        width: 100%;
    }

    .glass {
        position: absolute;
        left: 0.8rem;
        top: 50%;
        width: 1.05rem;
        height: 1.05rem;
        transform: translateY(-50%);
        fill: none;
        stroke: var(--ink-faint);
        stroke-width: 1.8;
        stroke-linecap: round;
        pointer-events: none;
    }

    input {
        width: 100%;
        font: 400 1.05rem/1.2 var(--sans);
        color: var(--ink);
        background: var(--white);
        border: 1px solid var(--rule-strong);
        border-radius: 999px;
        padding: 0.55rem 1rem 0.6rem 2.4rem;
        outline: none;
        transition: border-color 0.15s, box-shadow 0.15s;
        -webkit-appearance: none;
        appearance: none;
    }

    input::placeholder {
        color: var(--ink-faint);
    }

    input:focus {
        border-color: var(--accent);
        box-shadow: 0 0 0 3px var(--accent-haze);
    }

    input::-webkit-search-cancel-button {
        display: none;
    }

    .big input {
        font-size: 1.35rem;
        padding: 0.9rem 1.4rem 0.95rem 3.1rem;
        box-shadow: 0 1px 2px rgba(28, 27, 25, 0.06), 0 8px 28px rgba(28, 27, 25, 0.07);
    }

    /* Raised, it stops under the sticky masthead */
    .big {
        scroll-margin-top: 5.5rem;
    }

    /* The room the home page lacks to scroll the search up */
    .room {
        height: 100dvh;
    }

    .big .glass {
        left: 1.15rem;
        width: 1.35rem;
        height: 1.35rem;
    }

    .list {
        position: absolute;
        z-index: 20;
        left: 0;
        right: 0;
        top: calc(100% + 0.4rem);
        margin: 0;
        padding: 0.35rem;
        list-style: none;
        background: var(--white);
        border: 1px solid var(--rule);
        border-radius: 0.8rem;
        box-shadow: 0 12px 32px rgba(28, 27, 25, 0.12);
        text-align: left;
    }

    .list a {
        display: flex;
        align-items: baseline;
        gap: 0.5rem;
        padding: 0.4rem 0.75rem;
        border-radius: 0.5rem;
        color: var(--ink);
        text-decoration: none;
        font-family: var(--sans);
    }

    .list a.active {
        background: var(--accent-haze);
    }

    .word {
        font-weight: 600;
    }

    .big .list a {
        font-size: 1.15rem;
    }

    .form {
        color: var(--ink-soft);
    }

    .to {
        color: var(--accent);
    }
</style>
