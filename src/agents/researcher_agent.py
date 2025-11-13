from utils.env_config import TAVILY_API_KEY
import requests

class ResearcherAgent:
    def collect_data(self, topic: str):
        print(f"Collecting research data for: {topic}")
        url = "https://api.tavily.com/search"

        headers = {"Content-Type": "application/json"}
        payload = {
            "api_key": TAVILY_API_KEY,
            "query": topic,
            "search_depth": "basic",
            "max_results": 5
        }

        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            results = response.json()
            # Extract content, URLs, and titles from Tavily search results
            sources = []
            for result in results.get("results", []):
                content = result.get("content", "")
                url = result.get("url", "")
                title = result.get("title", url)
                if content:
                    sources.append({
                        "title": title,
                        "url": url,
                        "content": content
                    })
            return {"topic": topic, "sources": sources}
        except Exception as e:
            print("Tavily API error:", e)
            return {"topic": topic, "sources": []}
