import requests
from config import NIMBLE_API_KEY

SEARCH_URL = "https://sdk.nimbleway.com/v1/search"


def web_search(query: str, max_results: int = 5) -> dict:
    """Search the web with Nimble and return clean, short results."""
    if not NIMBLE_API_KEY:
        return {"error": "NIMBLE_API_KEY is missing in .env"}

    headers = {
        "Authorization": f"Bearer {NIMBLE_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "query": query,
        "max_results": max_results,
        "search_depth": "lite",
        "include_answer": True,
    }

    try:
        response = requests.post(SEARCH_URL, headers=headers, json=payload, timeout=30)
    except requests.RequestException as e:
        return {"error": f"Network error: {e}"}

    if response.status_code == 401:
        return {"error": "Invalid Nimble API key. Check NIMBLE_API_KEY in .env."}
    if response.status_code == 402:
        return {"error": "Nimble account is out of credits."}
    if response.status_code != 200:
        return {"error": f"Nimble error {response.status_code}: {response.text[:300]}"}

    data = response.json()
    results = []
    for item in data.get("results", [])[:max_results]:
        results.append({
            "title": item.get("title", ""),
            "url": item.get("url", ""),
            "description": item.get("description", ""),
            "content": (item.get("content") or "")[:600],
        })

    return {
        "query": query,
        "answer": data.get("answer"),
        "results": results,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(web_search("Pakistan tourism best places to visit"), indent=2))