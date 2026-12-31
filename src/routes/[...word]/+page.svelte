<script lang="py">
import endict
importjs {page} from "$app/state"
importjs {browser} from "$app/environment"
importjs Article from "#lib/Article.svelte"

# What load() found: the article, or the words spelt alike, or nothing
data: dict

word => endict.asked(page.url)
# A query is not read while prerendering: the form, variant or misspelling a page comes from is
# named in the browser. An absent parameter is JavaScript's null, not None: ask whether it is there
variant => (2 if page.url.searchParams.has("misspelling") else 1 if page.url.searchParams.has("variant") else 0) if browser else 0
form => next((page.url.searchParams.get(name) for name in ("misspelling", "variant", "from") if page.url.searchParams.has(name)), None) if browser else None
# The first definition, which previews and search engines show
description => next((sense["d"] for entry in data.get("entries") or [] for sense in entry.get("s", [])), None) or "Definition of “" + word + "”: senses, examples, pronunciation, synonyms, from the Wiktionary."
</script>

<svelte:head>
    <title>{word[:1].upper() + word[1:] + ", definition" if data.get("entries") else word} · EnDict</title>
    <meta name="description" content={description} />
    <meta property="og:description" content={description} />
</svelte:head>

{#if data.get("entries")}
    <Article word={data.word} entries={data.entries} before={data.before} after={data.after} also={data.get("also")} {form} {variant} />
{:else if data.get("choices")}
    <div class="prose">
        <h1>{word}</h1>
        <p>Several words are spelt so, but for an accent or a capital:</p>
        <ul class="choices">
            {#each data.choices as choice}<li><a href={endict.href(choice)}>{choice}</a></li>{/each}
        </ul>
    </div>
{:else}
    <div class="prose">
        <h1>{word}</h1>
        <p>This word is not in the dictionary.</p>
        {#if data.get("near")}
            <p>Perhaps:</p>
            <ul class="choices">
                {#each data.near as near}<li><a href={endict.href(near.word, near.get("form"), near.get("variant"))}>{near.word}</a></li>{/each}
            </ul>
        {/if}
    </div>
{/if}

<style>
    .choices {
        padding-left: 1.2rem;
        font: 600 1.15rem/1.8 var(--sans);
    }

    .choices a {
        text-decoration: none;
    }
</style>
