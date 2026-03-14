import requests
from bs4 import BeautifulSoup
from .base import Tool


class WebResearchTool(Tool):
    name = "web_research"
    description = "Searches the web and returns summarized content with sources"

    def run(self, input: dict) -> str:
        query = input.get("query")
        if not query:
            return "No query provided."

        try:
            # 1️⃣ DuckDuckGo search
            url = "https://duckduckgo.com/html/"
            params = {"q": query}
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            }

            response = requests.get(url, params=params, headers=headers, timeout=10)
            response.raise_for_status()

            # 2️⃣ Parse HTML with BeautifulSoup
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 3️⃣ Extract search results
            results = []
            result_divs = soup.find_all('div', class_='result__body')
            
            for idx, div in enumerate(result_divs[:8]):  # Top 8 results
                try:
                    # Extract title
                    title_tag = div.find('a', class_='result__a')
                    title = title_tag.get_text(strip=True) if title_tag else "No title"
                    
                    # Extract snippet
                    snippet_tag = div.find('a', class_='result__snippet')
                    snippet = snippet_tag.get_text(strip=True) if snippet_tag else ""
                    
                    # Extract source URL
                    url_tag = div.find('a', class_='result__url')
                    source_url = url_tag.get_text(strip=True) if url_tag else "Unknown"
                    
                    # Clean source name from URL
                    source = self._extract_source_name(source_url)
                    
                    # Format result with source
                    result_text = f"""
[SOURCE: {source}]
Title: {title}
{snippet}
"""
                    results.append(result_text.strip())
                    
                except Exception as e:
                    continue  # Skip malformed results
            
            # 4️⃣ Return formatted results
            if not results:
                return "No search results found. The query may be too specific or blocked."
            
            return "\n\n---\n\n".join(results)
        
        except requests.RequestException as e:
            return f"Search failed: {str(e)}"
        except Exception as e:
            return f"Error processing search results: {str(e)}"

    def _extract_source_name(self, url: str) -> str:
        """Extract clean source name from URL"""
        try:
            # Remove protocol and www
            url = url.replace('https://', '').replace('http://', '')
            url = url.replace('www.', '')
            
            # Get domain name
            domain = url.split('/')[0].split('?')[0]
            
            # Map common domains to readable names
            domain_map = {
                'worldwildlife.org': 'WWF',
                'nationalgeographic.com': 'National Geographic',
                'wikipedia.org': 'Wikipedia',
                'britannica.com': 'Britannica',
                'scientificamerican.com': 'Scientific American',
                'nature.com': 'Nature',
                'tigers.org': 'Save Tigers',
                'wwf.org.uk': 'WWF UK',
                'smithsonianmag.com': 'Smithsonian Magazine',
            }
            
            # Check if domain is in our map
            for key, value in domain_map.items():
                if key in domain:
                    return value
            
            # Otherwise return cleaned domain
            # e.g., "example.com" → "Example"
            main_domain = domain.split('.')[0]
            return main_domain.capitalize()
            
        except:
            return "Web Source"