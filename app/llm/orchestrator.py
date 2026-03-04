from app.llm.client import client
from app.llm.tools import TOOLS
from app.sources.sciencedirect import ScienceDirectSource
from app.sources.springer import SpringerSource
from app.sources.scopus import ScopusSource

class Orchestrator:

    def __init__(self, browser_manager):
        self.sources = {
            "sciencedirect": ScienceDirectSource("sciencedirect", browser_manager),
            "springer": SpringerSource("springer", browser_manager),
            "scopus": ScopusSource("scopus", browser_manager),
        }

    async def run(self, user_message):
        messages = [{"role": "user", "content": user_message}]

        while True:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                tools=TOOLS,
                tool_choice="auto"
            )

            msg = response.choices[0].message

            if msg.tool_calls:
                for call in msg.tool_calls:
                    tool_name = call.function.name
                    args = eval(call.function.arguments)

                    if tool_name == "search":
                        result = await self.sources[args["platform"]].search(
                            args["query"],
                            args.get("limit", 10)
                        )

                    elif tool_name == "extract_fulltext":
                        result = await self.sources[args["platform"]].extract_fulltext(
                            args["url"]
                        )

                    messages.append(msg)
                    messages.append({
                        "role": "tool",
                        "tool_call_id": call.id,
                        "content": str(result)
                    })

                continue

            return msg.content