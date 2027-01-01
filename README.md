# [Dict](https://endict.github.io)

The free English dictionary, every word and every sense, from the Wiktionary.

<div align="center">
    <img src="static/img/dict-512.png" alt="Dict logo" width="135"/>
</div>

The site is written in Python with [Svelthon](https://svelthon.dev), Svelte components written
in Python, and served as static files. It is the English sibling of
[Dico](https://dico.forge.apps.education.fr), the free French dictionary, and of
[Diccio](https://diccio.github.io), the Spanish one.

What Dict adds to the Wiktionary and fixes in its extraction by kaikki is listed in
[SPECS.md](SPECS.md).

## Running the site

```sh
npm install
npm run dev       # http://localhost:5173
npm run build     # the static site, in build/
npm run check     # checks that the dictionary's files agree
```

## The dictionary's files

The dictionary lies in the gzipped JSON files of `static/_/`, which the browser reads when it
needs them. `i/` sorts the headwords by their first two letters, each with the number of the
file of `a/` that holds its article and its weight, which says how common it is after the
frequencies of wordfreq. `a/` holds the articles, in alphabetical order: for each word, its
entries, with their part of speech (`p`), their pronunciations (`i`, a list of [accent,
transcription], the accent UK, US, empty when both are alike, or another region), recordings on
Wikimedia Commons (`a`, [accent, file]) and homophones (`ho`, [word, the accents where it holds]),
the forms after the headword (`fm`: a verb's four, an
adjective's comparative and superlative, an irregular plural), the other spellings it names
(`va`), the etymology (`e`, a text, or a list of pieces where each linked word is a list: the
word as written and, if it differs, its entry) and the senses (`s`). Each sense has its
definition (`d`), a mark for a subsense, lettered under the sense before it (`u`), its labels
(`l`), its examples (`x`: the text, the source signed as on paper,
the bold passages and, when it says more, the full reference the bubble shows), its synonyms
(`sy`) and antonyms (`an`); the entry has its own too, with the derived terms (`de`) and the
related terms (`ap`). A word without an article there is put in a list of its own, and the site
writes it without a link. `f/` sorts by their first three letters the inflected forms and the
other spellings, each with its word, a third field set to 1 for a variant and 2 for a
misspelling. `src/lib/stats.json` gives the numbers of words, forms and senses, the date of the
Wiktionary's version and the digest of the files.

The articles come from the English Wiktionary, in its version of October 1, 2026, through the
extraction of [kaikki.org](https://kaikki.org/dictionary/English/). The site serves the files as
they are, under `/_/`.

## Licences

The dictionary's data, drawn from the Wiktionary and from wordfreq, is under the
[CC BY-SA 4.0 licence](https://creativecommons.org/licenses/by-sa/4.0/).

Made by [Florent Gallaire](https://f.gallai.re) on [GitHub](https://github.com/endict/endict.github.io) under the [MIT licence](LICENSE).
