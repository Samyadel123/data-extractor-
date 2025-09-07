import requests
import feedparser  # ArXiv API returns Atom feeds

"""
import feedparser  
A Python library to read feeds (RSS/Atom) :
The ArXiv API returns results in "Atom feed" format, which looks like XML.
feedparser helps us read that XML easily, like a Python object (like a dict).
"""

"""
feed = feedparser.parse(response.text)  
 Now 'feed' is a structured object where:
    - feed.entries is a list of papers (like a list of dicts)
    - Each entry has fields like title, authors, summary, published, links, etc.
"""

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

# Example usage
query = "quantum computing"
papers = search_arxiv(query)

for i, paper in enumerate(papers, 1):
    print(f"\n📄 Paper {i}")
    print("Title:", paper.title)
    print("Authors:", ", ".join(author.name for author in paper.authors))
    print("Published:", paper.published[:10])
    print("Summary:", paper.summary[:300], "...")
    
    # Get PDF link (usually the last link)
    pdf_links = [link.href for link in paper.links if link.type == "application/pdf"]
    if pdf_links:
        print("✅ PDF Link:", pdf_links[0])
    else:
        print("❌ No PDF link found")
