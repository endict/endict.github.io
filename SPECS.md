# What Dict adds to its sources

Dict starts from the extraction of the English Wiktionary made by
[kaikki.org](https://kaikki.org) (wiktextract). It mends what the extraction spoils, then edits
the Wiktionary as a paper dictionary. This document lists these improvements; the README
describes the format of the data.

## Improvements on the Wiktionary

### Entries

- **Proper nouns that belong in a dictionary.** People and places are left out, as paper
  dictionaries do, but not the other proper nouns: months, languages, festivals, planets
  (January, English, Christmas, Earth). 9,408 kept.
- **Other spellings lead to their word.** A word the Wiktionary gives only as a variant or a
  misspelling of another sends to it, and the page names what was typed (“colour”, variant of
  color; “hydrolize”, misspelling of hydrolyze): 101,136 spellings. A spelling in use is named
  after the headword (color or colour), not one that is obsolete, archaic, nonstandard or a
  misspelling. An abbreviation keeps its own entry.
- **A form that is also a word says so.** Many forms of irregular verbs are words of their own
  (saw, left, found, rose): their page says “saw” is also a form of see, with a link.

### Search

- **Without accents, capitals or ligatures**: “cafe” finds café.
- **A form leads to its word**: “children” opens child, “hydrolize” opens hydrolyze; “saw” offers
  saw, then see.
- **Common words first**, by their frequency in wordfreq: “ca” offers cat before catachresis.
- **The word typed whole first**, however rare: OK and KO come first.
- **Case only counts if a capital is typed**: “ko” offers KO, the boxer's, before the ko of go.

### Pronunciation and forms

- **The British and American transcriptions on the headword's line**, said once when they are
  alike; the phonemic transcriptions of the other accents (Australia, Scotland, India…) on a
  line below, those said alike sharing a label, and only when they differ from the first ones.
- **A recording per accent**, each one click away and labelled, the British and American beside
  their transcriptions, the others (Australia, Canada, Texas…) on the line below: a word recorded
  only in one of them is heard too.
- **Homophones**, linked, with the accents where they hold when they do not always
  (“hare (cheer–chair merger)”), and not the word itself in other capitals.
- **The forms after the headword**, as a paper dictionary gives them: a verb's four (runs,
  running, ran, run), an adjective's comparative and superlative when they are single words, a
  plural that does not only add s or es.

### Etymology

- **The first paragraph only**: the Wiktionary goes on with discussions and lists of cognates
  (cat: two pages of them).
- **The words it cites are linked**, when Dict holds them.

### Examples

- **Every example, in the open**: the Wiktionary's usage examples before its quotations, which it
  hides behind a click, and no quotation over 500 characters.
- **Quotations signed as on paper**: the author and the year, the title when there is no author,
  the paper for an unsigned article.
- **Nothing is lost**: hovering the signature shows the full reference, without its links to
  catalogues (→ISBN, →OCLC) and archive dates.

### Links and text

- **Links only to Dict's words**, as a paper dictionary only sends to its own entries: a
  synonym, a derived or related term without an article stays written, in grey, without a link.
- **The neighbouring words**, at the top of an article, name only common words, without phrases
  or the same word with other capitals.
- **The commonest labels left unsaid**: countable, not comparable.
- **Maintenance notes removed**: “(This etymology is missing or incomplete…)”, “(Can we date this
  quote?)”, “(Please provide the book title or journal name)” speak to the contributors, not to
  the readers.

## Fixes to the kaikki extraction

- **The etymology tree.** kaikki writes the text of the Wiktionary's tree template before the
  etymology (“Etymology tree Proto-Germanic *kattuz Proto-West Germanic *kattu Old English catt
  Middle English cat English cat From Middle English cat…”): Dict removes it.
- **Leftovers in lists.** Synonyms and derived terms such as “pantherine[Pantherinae”, “See
  Thesaurus:yay” or “Idioms:” are dropped, and so are the synonyms kaikki copies from a Thesaurus
  page, which the entry does not show.
- **False examples.** Lines kaikki takes for usage examples (“Holonyms: …”, “Coordinate term: …”,
  “See also: …”), raw templates (“{{quote-book|…”) and citations given as examples are dropped.
- **Bold given twice.** When kaikki marks a word in bold twice at the same place (“cat” and
  “cats”), the spans are merged, which kept the page from writing “catcats”.
- **Unmarked variants.** A definition that only sends to another spelling without kaikki marking
  it as a variant (colour: “Commonwealth and Ireland standard spelling of color.”) is recognized
  as one.
