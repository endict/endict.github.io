<script lang="py">
import endict
importjs Search from "#lib/Search.svelte"

DESCRIPTION = "The free English dictionary, every word and every sense, from the Wiktionary."
</script>

<svelte:head>
    <title>EnDict · The free English dictionary</title>
    <meta name="description" content={DESCRIPTION} />
    <meta property="og:title" content="EnDict" />
    <meta property="og:url" content="https://endict.github.io" />
    <meta property="og:description" content={DESCRIPTION} />
</svelte:head>

<!-- The site says what it is in its own typography: as one of its entries -->
<section class="home" lang="en">
    <h1 class="lemma">
        <span class="headword">EnDict</span>
        <span class="phon">/ˈɛn.dɪkt/</span>
        <span class="pos">n.</span>
        <span class="etymology">— Blend of English and dictionary.</span>
    </h1>
    <p class="sense">
        <span class="label">informal</span> An English <a class="word" href={endict.href("dictionary")}>dictionary</a>.
        <span class="diamond">◆</span>
        <i>EnDict, every English word and every sense!</i>
    </p>
    <div class="find"><Search big autofocus /></div>
    <p class="count">
        {endict.count(endict.STATS.words)} words, {endict.count(endict.STATS.senses)} senses,
        {endict.count(endict.STATS.forms)} other forms and spellings.
    </p>
</section>

<style>
    .home {
        max-width: 38rem;
        margin: clamp(1.5rem, 9vh, 6rem) auto 0;
    }

    .lemma {
        margin: 0;
        font-weight: 400;
        font-size: clamp(1.2rem, 3.6vw, 1.6rem);
        line-height: 1.4;
    }

    .headword {
        font: 700 clamp(3.2rem, 12vw, 5rem)/1 var(--narrow);
        text-transform: uppercase;
        letter-spacing: 0.01em;
        color: var(--accent);
        margin-right: 0.25rem;
    }

    .phon {
        font-family: var(--narrow);
        white-space: nowrap;
    }

    .pos {
        font-style: italic;
    }

    .etymology {
        color: var(--ink-soft);
        font-size: 0.82em;
    }

    .sense {
        margin: 1rem 0 2.4rem;
        font-size: clamp(1.15rem, 3.2vw, 1.35rem);
        line-height: 1.5;
    }

    .label {
        font-family: var(--small-caps);
        font-size: 0.92em;
        text-transform: lowercase;
        letter-spacing: 0.025em;
        color: var(--ink-soft);
        margin-right: 0.15em;
    }

    .word {
        color: inherit;
        text-decoration: underline 1px var(--accent-line);
        text-underline-offset: 0.18em;
    }

    .word:hover {
        color: var(--accent);
        text-decoration-color: currentColor;
    }

    .diamond {
        font-size: 0.7em;
        vertical-align: 0.12em;
        color: var(--accent);
    }

    .count {
        margin-top: 1.2rem;
        text-align: center;
        font: 400 0.95rem/1.5 var(--sans);
        color: var(--ink-faint);
    }
</style>
