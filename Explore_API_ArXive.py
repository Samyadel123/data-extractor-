import requests
import feedparser
import time
from textwrap import shorten


def get_all_arxiv_papers(query, max_per_request=100):
    """
    Fetch ALL available papers for a query in ArXiv.
    Returns: total_count, all_metadata (list of dicts).
    """
    total_count = 0
    start = 0
    all_metadata = []

    while True:
        # Build request with pagination
        url = f"http://export.arxiv.org/api/query?search_query=all:{query}&start={start}&max_results={max_per_request}"
        response = requests.get(url)
        feed = feedparser.parse(response.text)

        # Stop if no more results
        if not feed.entries:
            break

        # Add to total and store metadata
        for entry in feed.entries:
            total_count += 1
            all_metadata.append(
                {
                    "title": entry.title,
                    "authors": [a.name for a in entry.authors],
                    "published": entry.published.split("T")[0],
                    "summary": entry.summary,
                    "link": entry.link,
                }
            )

        # Update pagination
        start += max_per_request

        # Be nice to ArXiv servers (pause between requests)
        time.sleep(1)

    return total_count, all_metadata


# Example usage
query = "AI"
count, metadata = get_all_arxiv_papers(query, max_per_request=100)

print(f"🔍 Query: {query}")
print(f"📊 Total papers found: {count}\n")

# Pretty display for the first sample paper
if metadata:
    paper = metadata[0]
    print("✅ Sample Paper Metadata")
    print("Title:", paper["title"])
    print("Authors:", ", ".join(paper["authors"]))
    print("Published:", paper["published"])
    print("Abstract:", shorten(paper["summary"], width=300, placeholder="..."))
    print("Link:", paper["link"])
