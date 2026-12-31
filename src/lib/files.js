// While the site is built, the dictionary's files are read from the disk: SvelteKit would copy into
// each prerendered page whatever a load() fetches. In the browser this gives false, and the files
// are fetched as usual.
export async function serverFile(path) {
    if (import.meta.env.SSR) {
        const { readFile } = await import('node:fs/promises');
        const { join } = await import('node:path');
        try {
            return new Response(await readFile(join(process.cwd(), 'static', path)));
        } catch {
            return new Response(null, { status: 404 });
        }
    }
    return false;
}
