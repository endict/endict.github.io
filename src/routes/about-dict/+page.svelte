<script lang="py">
import endict

S = endict.STATS
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
# The Wiktionary's version, as English writes a date: October 1, 2026
VERSION = MONTHS[int(S["date"][5:7]) - 1] + " " + S["date"][8:].lstrip("0") + ", " + S["date"][:4]
DESCRIPTION = "Dict, a free English dictionary without ads, made from the Wiktionary: where its entries come from, what it holds, how to correct them."
</script>

<svelte:head>
    <title>About · Dict</title>
    <meta name="description" content={DESCRIPTION} />
    <meta property="og:description" content={DESCRIPTION} />
</svelte:head>

<div class="prose">
    <h1>About</h1>

    <h2>The dictionary</h2>
    <p>
        Dict gives each word what one expects of a paper dictionary: its part of speech and its
        forms, its British and American pronunciations with recordings to hear, its numbered senses
        with their examples, its synonyms and antonyms, the terms derived from it and the related
        ones. It holds {endict.count(S.words)} words and {endict.count(S.senses)} senses; the search
        also knows {endict.count(S.forms)} other forms and spellings, such as <i>ran</i> or
        <i>colour</i>, and leads to their word. There are no ads, no account, nothing that slows the
        page down.
    </p>

    <h2>Where the entries come from</h2>
    <p>
        The entries are those of the <a href="https://en.wiktionary.org" target="_blank" rel="noopener">Wiktionary</a>,
        the free dictionary thousands of volunteers have been writing since 2002, in its version of
        {VERSION}. Dict presents them otherwise: English words only, the definition first, one or
        two examples for each sense, the pronunciation and the etymology at the top.
    </p>

    <h2>Correcting an entry</h2>
    <p>
        A mistake, a missing sense? Every entry links to its Wiktionary page, where anyone can correct
        it. The correction serves all its readers, and Dict will take it up at its next update.
    </p>

    <h2>History</h2>
    <p>
        Dict is the English sibling of <a href="https://dico.forge.apps.education.fr" target="_blank" rel="noopener">Dico</a>,
        the free French dictionary, and of <a href="https://diccio.github.io" target="_blank" rel="noopener">Diccio</a>,
        the Spanish one. It is developed with the
        <a href="https://svelthon.dev" target="_blank" rel="noopener">Svelthon</a> framework.
    </p>

    <h2>Licences</h2>
    <p>
        The Wiktionary's entries are under the
        <a href="https://creativecommons.org/licenses/by-sa/4.0/" target="_blank" rel="noopener">CC BY-SA 4.0</a>
        licence, and so are the word frequencies of
        <a href="https://github.com/rspeer/wordfreq" target="_blank" rel="noopener">wordfreq</a>, which
        order the search. The site's code is under the
        <a href="https://github.com/endict/endict.github.io/blob/main/LICENSE" target="_blank" rel="noopener">MIT licence</a>.
    </p>
</div>
