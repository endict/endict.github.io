import endict

__js__ = {"@sveltejs/kit": ["redirect"]}

# Every word is written at build with its article (vite.config.js lists them); forms and variants
# are drawn in the browser by the shared page, which sends them on to their word
prerender = "auto"


async def load(event):
    answer = await endict.find(endict.asked(event["js"].url))
    if answer.get("go"):
        redirect(307, endict.href(answer["go"], answer.get("form"), answer.get("variant")))
    return answer
