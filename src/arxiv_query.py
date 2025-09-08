import requests
import feedparser 


def search_arxiv(query, max_results=3):
    base_url = "http://export.arxiv.org/api/query"
    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results
    }
    response = requests.get(base_url, params=params)
    
    if response.status_code == 200:
        feed = feedparser.parse(response.text)
        return feed.entries
    else:
        print("❌ Error fetching from arXiv:", response.status_code)
        return []
