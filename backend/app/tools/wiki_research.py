import requests
from .base import Tool


class WikiResearchTool(Tool):
    name = "wiki_research"
    description = "Fetches factual data from Wikipedia pages"

    """
    Dumb tool:
    - Fetches raw factual data from Wikipedia
    - No LLM
    - No summarization
    - Server will decide everything
    """

    SEARCH_URL = "https://en.wikipedia.org/w/api.php"
    SUMMARY_URL = "https://en.wikipedia.org/api/rest_v1/page/summary/{}"

    def run(self, input: dict) -> str:
        query = input.get("query")
        if not query:
            raise ValueError("query is required")

        try:
            # First, search for the best matching page
            search_params = {
                "action": "query",
                "list": "search",
                "srsearch": query,
                "format": "json",
                "srlimit": 1
            }

            search_resp = requests.get(
                self.SEARCH_URL,
                params=search_params,
                headers={"User-Agent": "AURA-MCP/1.0"}
            )

            if search_resp.status_code != 200:
                raise RuntimeError(f"Wikipedia search failed: {search_resp.status_code}")

            search_data = search_resp.json()
            search_results = search_data.get("query", {}).get("search", [])

            if not search_results:
                raise RuntimeError("No Wikipedia pages found for this query")

            # Get the best matching page title
            page_title = search_results[0]["title"]
            title_clean = page_title.replace(" ", "_")

            # Now get the summary
            summary_url = self.SUMMARY_URL.format(title_clean)
            summary_resp = requests.get(
                summary_url,
                headers={"User-Agent": "AURA-MCP/1.0"}
            )

            if summary_resp.status_code != 200:
                raise RuntimeError(f"Wikipedia summary failed: {summary_resp.status_code}")

            data = summary_resp.json()

            # Format as expected by the server
            content = data.get("extract", "")
            if not content:
                raise RuntimeError("No content found in Wikipedia page")

            return f"[SOURCE: Wikipedia]\nTitle: {data.get('title', page_title)}\n{content}"

        except Exception as e:
            raise RuntimeError(f"Wikipedia research failed: {str(e)}")
