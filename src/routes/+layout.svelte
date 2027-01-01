<script lang="py">
importjs "@fontsource/spectral/400.css"
importjs "@fontsource/spectral/400-italic.css"
importjs "@fontsource/spectral/600.css"
importjs "@fontsource/spectral/600-italic.css"
importjs "@fontsource/spectral-sc/400.css"
importjs "@fontsource/spectral-sc/500.css"
importjs "@fontsource/fira-sans/400.css"
importjs "@fontsource/fira-sans/600.css"
importjs "@fontsource/fira-sans-condensed/400.css"
importjs "@fontsource/fira-sans-condensed/700.css"
importjs "#lib/style.css"
importjs {page} from "$app/state"
importjs {dev} from "$app/env"
importjs Search from "#lib/Search.svelte"

children: object

home =>page.url.pathname == "/"
# The page's text column, which the search box tops
COLUMN = "41rem"


def register_offline():
    """Once installed, the whole dictionary is kept for offline use."""
    if js.navigator.serviceWorker:
        js.navigator.serviceWorker.register("/service-worker.js", {"type": "module" if dev else "classic"})


def on_mount():
    if js.matchMedia("(display-mode: standalone)").matches:
        register_offline()
</script>

<svelte:window onappinstalled={register_offline} />

<header class="masthead">
    <div class="wrap bar" style:--column={COLUMN}>
        <div class="brand">
            <a href="/" aria-label="Dict, home">
                <!-- Drawn from a file every page shares, rather than written into each of them -->
                <svg class="logo" viewBox="0 0 200 200" aria-hidden="true"><use href="/img/dict-logo.svg#logo" /></svg>
            </a>
            <div class="name">
                <span class="title">Dict</span>
                <span class="tagline">The free dictionary</span>
            </div>
        </div>
        {#if not home}<div class="find"><Search /></div>{/if}
        <nav aria-label="Menu">
            <a href="/about-dict/" class:current={page.url.pathname.startswith("/about-dict/")}>About</a>
        </nav>
    </div>
</header>

<main class="wrap">
    {@render children()}
</main>

{#if home}
    <footer class="colophon">
        <div class="wrap">
            <p>
                Made by <a href="https://f.gallai.re" target="_blank">Florent Gallaire</a> on
                <a href="https://github.com/endict/endict.github.io" target="_blank">GitHub</a>.
            </p>
        </div>
    </footer>
{/if}

<style>
    .masthead {
        position: sticky;
        top: 0;
        z-index: 10;
        background: rgba(249, 248, 245, 0.92);
        backdrop-filter: blur(8px);
        border-bottom: 1px solid var(--rule);
    }

    /* The search box tops the page's text column when the margin beside it holds the name, and
       follows the name otherwise */
    .bar {
        display: grid;
        grid-template-columns: minmax(max-content, 1fr) minmax(0, var(--column)) minmax(max-content, 1fr);
        align-items: center;
        column-gap: 1.5rem;
        padding-top: 0.8rem;
        padding-bottom: 0.7rem;
    }

    .brand {
        grid-column: 1;
        justify-self: start;
        display: inline-flex;
        align-items: center;
        gap: 0.8rem;
    }

    .brand a {
        display: block;
    }

    /* As tall as the two lines of text beside it: title and tagline */
    .logo {
        display: block;
        width: calc(2.1rem + 1rem * 1.25);
        height: calc(2.1rem + 1rem * 1.25);
    }

    /* The green edge outside the white frame turns gold, like the letter */
    .brand a:hover .logo {
        --rim: #e3b341;
    }

    .name {
        display: flex;
        flex-direction: column;
    }

    .title {
        font: 700 2.1rem/1 var(--narrow);
        letter-spacing: -0.01em;
    }

    .tagline {
        font-size: 1rem;
        line-height: 1.25;
        font-style: italic;
        color: var(--ink-soft);
    }

    .find {
        grid-column: 2;
        width: 100%;
        max-width: 30rem;
    }

    /* The menu in true small capitals, as on the family's sites */
    .bar nav {
        grid-column: 3;
        justify-self: end;
        font-family: var(--small-caps);
        font-weight: 500;
        font-size: 1.2rem;
        letter-spacing: 0.08em;
    }

    .bar nav a {
        color: var(--ink-soft);
        text-decoration: none;
        padding: 0.1rem 0;
        border-bottom: 1px solid transparent;
    }

    .bar nav a:hover,
    .bar nav a.current {
        color: var(--accent);
        border-bottom-color: currentColor;
    }

    main {
        display: block;
        flex: 1 0 auto;
        padding-top: clamp(1.6rem, 5vw, 3rem);
        padding-bottom: 3rem;
    }

    .colophon {
        padding: 1rem 0 1.4rem;
        border-top: 1px solid var(--rule);
        font-size: 1.125rem;
        line-height: 1.65;
        color: var(--ink-soft);
        text-align: center;
    }

    .colophon p {
        margin: 0;
    }

    .colophon a {
        font-weight: 600;
        color: inherit;
    }

    /* On a phone the search box goes under the name and the menu */
    @media (max-width: 40rem) {
        .bar {
            grid-template-columns: 1fr auto;
            row-gap: 0.6rem;
        }

        .find {
            grid-column: 1 / -1;
            grid-row: 2;
            max-width: none;
        }

        .bar nav {
            grid-column: 2;
        }

        .title {
            font-size: 1.7rem;
        }

        .logo {
            width: calc(1.7rem + 1rem * 1.25);
            height: calc(1.7rem + 1rem * 1.25);
        }
    }
</style>
