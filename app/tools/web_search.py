
from tavily import TavilyClient

from app.config.settings import TAVILY_API_KEY


class WebSearchTool:

    def __init__(self):

        if not TAVILY_API_KEY:
            raise ValueError("TAVILY_API_KEY is missing")

        self.client = TavilyClient(
            api_key=TAVILY_API_KEY
        )

    def search(
        self,
        query: str,
        max_results: int = 5
    ) -> list[dict]:

        response = self.client.search(
            query=query,
            search_depth="basic",
            max_results=max_results
        )

        results = []

        for item in response.get("results", []):

            results.append({
                "title": item.get("title"),
                "url": item.get("url"),
                "content": item.get("content"),
                "score": item.get("score"),
                "source": "Tavily"
            })

        return results
