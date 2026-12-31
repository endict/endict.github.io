// Registered only once the site is installed (see +layout.svelte): it then keeps the whole
// dictionary available offline, its files included.
import { immutable, assets } from '$app/manifest';

const absolute = (path) => (path.startsWith('/') ? path : `/${path}`);

// The pages are not cached one by one: the fallback shell draws any page from its URL and the
// dictionary's files.
const ASSETS = [...immutable, ...assets].map(({ path }) => absolute(path)).concat('/404.html');
const KEPT = new Set(ASSETS);

// The cache is named after the hashed file names of the build. The dictionary's files keep their
// names, but stats.json, which is in the code, carries their digest: a new dictionary renames the code.
let hash = 0;
for (const char of ASSETS.join()) hash = (hash * 31 + char.charCodeAt(0)) | 0;
const CACHE = `endict-${(hash >>> 0).toString(36)}`;

self.addEventListener('install', (event) => {
    event.waitUntil(
        (async () => {
            const cache = await caches.open(CACHE);
            await cache.addAll(ASSETS);
            await self.skipWaiting();
        })()
    );
});

self.addEventListener('activate', (event) => {
    event.waitUntil(
        (async () => {
            for (const key of await caches.keys()) {
                if (key !== CACHE) await caches.delete(key);
            }
            await self.clients.claim();
        })()
    );
});

self.addEventListener('fetch', (event) => {
    const { request } = event;
    if (request.method !== 'GET') return;

    const url = new URL(request.url);
    if (url.origin !== location.origin) return;

    event.respondWith(
        (async () => {
            const cache = await caches.open(CACHE);

            if (KEPT.has(url.pathname)) {
                return (await cache.match(url.pathname)) ?? fetch(request);
            }

            try {
                return await fetch(request);
            } catch {
                const page = request.mode === 'navigate' ? await cache.match('/404.html') : undefined;
                return page ?? Response.error();
            }
        })()
    );
});
