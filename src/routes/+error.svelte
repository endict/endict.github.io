<script lang="py">
importjs {page} from "$app/state"
</script>

<svelte:head>
    <title>Page not found · EnDict</title>
</svelte:head>

<div class="prose lost">
    <h1>Page not found</h1>
    <p>This page does not exist{#if page.status != 404} (error {page.status}){/if}.</p>
</div>

<style>
    .lost {
        text-align: center;
        margin-top: clamp(1rem, 6vh, 4rem);
    }
</style>
