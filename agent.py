import json
from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL
from weather_tool import get_weather
from search_tool import web_search

client = Groq(api_key=GROQ_API_KEY)

SYSTEM_PROMPT = """You are a friendly Weather & Web Search assistant.

Rules:
- If the user gives a COUNTRY name, use its capital city for the weather tool.
- If the user gives a city, use that city directly.
- For a country or city, call get_weather AND call web_search once for useful
  current info (travel tips, news, or whatever the user asked).
- If the user asks only a general question, call web_search only.
- Never invent numbers. Use only data returned by the tools.
- Write the final answer in clear Markdown: a short weather summary
  (temperature, feels like, humidity, wind, conditions), then 3-4 bullet
  points from the search results. Keep it concise and friendly."""

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather (temperature, humidity, wind, pressure, etc.) for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "City name, e.g. Islamabad"}
                },
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search the web for current information, news or travel tips.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "The search query"}
                },
                "required": ["query"],
            },
        },
    },
]


def run_agent(user_input: str) -> dict:
    """Run the agent and return the answer plus the raw tool data."""
    if not GROQ_API_KEY:
        return {"answer": "GROQ_API_KEY is missing in .env", "weather": [], "search": []}

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input},
    ]
    weather_results, search_results = [], []

    try:
        for _ in range(4):  # safety limit on tool-calling rounds
            response = client.chat.completions.create(
                model=GROQ_MODEL,
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.3,
            )
            msg = response.choices[0].message

            if not msg.tool_calls:
                return {
                    "answer": msg.content,
                    "weather": weather_results,
                    "search": search_results,
                }

            messages.append({
                "role": "assistant",
                "content": msg.content or "",
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments,
                        },
                    }
                    for tc in msg.tool_calls
                ],
            })

            for tc in msg.tool_calls:
                args = json.loads(tc.function.arguments or "{}")
                if tc.function.name == "get_weather":
                    result = get_weather(args.get("city", ""))
                    if "error" not in result:
                        weather_results.append(result)
                elif tc.function.name == "web_search":
                    result = web_search(args.get("query", ""))
                    if "error" not in result:
                        search_results.append(result)
                else:
                    result = {"error": "Unknown tool"}

                messages.append({
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "content": json.dumps(result),
                })

        return {
            "answer": "Sorry, I couldn't finish that request. Please try again.",
            "weather": weather_results,
            "search": search_results,
        }

    except Exception as e:
        return {"answer": f"Something went wrong: {e}", "weather": [], "search": []}


if __name__ == "__main__":
    out = run_agent("Pakistan")
    print(out["answer"])
    print("\nWeather cards:", len(out["weather"]), "| Search blocks:", len(out["search"]))