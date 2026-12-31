import endict

__js__ = {"@sveltejs/kit": ["redirect"]}

# The most common words are written at build with their article (vite.config.js lists them), the
# others drawn in the browser by the shared page
prerender = "auto"


async def load(event):
    answer = await endict.find(endict.asked(event["js"].url))
    if answer.get("go"):
        redirect(307, endict.href(answer["go"], answer.get("form"), answer.get("variant")))
    return answer
