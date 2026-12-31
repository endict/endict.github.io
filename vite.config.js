import { sveltekit } from '@sveltejs/kit/vite';
import adapter from '@sveltejs/adapter-static';
import { defineConfig } from 'vite';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { svelthon, python } from 'svelthon';

const at = (path) => fileURLToPath(new URL(path, import.meta.url));
// The most common words, which build.py lists: written at build with their article
const common = JSON.parse(readFileSync(at('./prerender.json'), 'utf8'));

export default defineConfig({
    plugins: [
        sveltekit({
            preprocess: [python({ path: [at('./src/lib')] })],
            // Scoping classes of four characters rather than « svelte-3c4251 », for lighter prerendered pages
            compilerOptions: { cssHash: ({ hash, css }) => 's' + hash(css).slice(0, 3) },
            moduleExtensions: ['.js', '.ts', '.py'],
            experimental: { compileModule: { extensions: ['.js', '.ts', '.py'] } },
            // A word's page is drawn in the browser from the dictionary's files: GitHub Pages serves the
            // fallback for every address that has no page of its own
            adapter: adapter({ fallback: '404.html' }),
            // One script and one style sheet for the whole site: each page lists them, not sixteen chunks
            output: { bundleStrategy: 'single' },
            // Registered by the layout, and only once the site is installed
            serviceWorker: { register: false },
            // The other words are left to the shared page: following links would prerender the whole dictionary
            prerender: { crawl: false, entries: ['*', ...common] }
        }),
        svelthon()
    ],
    // The dependency scanner would hand the Python of a component to a
    // JavaScript parser. SvelteKit adds its routes to `entries`, so the scan is
    // turned off with `noDiscovery` and the packages are named.
    optimizeDeps: { noDiscovery: true, include: ['svelte', 'svelthon > esm-env/browser'] }
});
