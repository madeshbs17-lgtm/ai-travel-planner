
from tavily import TavilyClient

from app.config.settings import TAVILY_API_KEY

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY is missing")

client = TavilyClient(api_key=TAVILY_API_KEY)

response = client.search(
    query="Upcoming events and festivals in Chennai",
    search_depth="basic",
    max_results=3
)

for result in response.get("results", []):

    print("\nTitle:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"][:300])
    print("-" * 50)

print("\nTavily API test completed!")
