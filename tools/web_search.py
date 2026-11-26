
import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

if not api_key:
    raise ValueError("TAVILY_API_KEY is missing from .env")

tavily = TavilyClient(api_key=api_key)


KERALA_KEYWORDS = [
    "kerala",
    "munnar",
    "wayanad",
    "thekkady",
    "alleppey",
    "alappuzha",
    "kochi",
    "kovalam",
    "varkala",
    "kannur",
    "kasaragod",
    "vagamon",
    "kumarakom",
    "athirappilly",
    "thiruvananthapuram",
    "kozhikode",
    "calicut",
    "thalassery",
    "bekal",
    "nelliyampathy"
]

EXCLUDED_URL_WORDS = [
    "family-resorts",
    "hotelslist",
    "hotel-list",
    "india/attractions",
    "activities-g293860"
]


def is_relevant_result(item):

    title = item.get("title", "").lower()
    content = item.get("content", "").lower()
    url = item.get("url", "").lower()

    combined_text = title + " " + content

    # Reject irrelevant URL types
    if any(word in url for word in EXCLUDED_URL_WORDS):
        return False

    # Require a Kerala-related keyword
    if not any(
        keyword in combined_text
        for keyword in KERALA_KEYWORDS
    ):
        return False

    return True


def web_search(query):

    try:

        print("\nSearching Tavily for:", query)

        response = tavily.search(
            query=query,
            search_depth="advanced",
            max_results=10,
            include_domains=[
                "keralatourism.org",
                "incredibleindia.gov.in",
                "holidify.com",
                "tripadvisor.in",
                "tripadvisor.com"
            ]
        )

        results = []
        seen_urls = set()

        for item in response.get("results", []):

            title = item.get("title", "")
            content = item.get("content", "")
            url = item.get("url", "")

            if not title or not content or not url:
                continue

            if url in seen_urls:
                continue

            if not is_relevant_result(item):

                print("Skipping unrelated result:", title)
                continue

            seen_urls.add(url)

            results.append({
                "title": title,
                "url": url,
                "content": content[:1500]
            })

        print("\nTotal relevant web results:", len(results))

        return results[:5]

    except Exception as error:

        print("\nWeb search error:", error)

        return []


if __name__ == "__main__":

    query = "Best places to visit in Kerala in November 2026"

    results = web_search(query)

    print("\nLIVE WEB SEARCH RESULTS\n")

    for index, result in enumerate(results, start=1):

        print(f"\nRESULT {index}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Content:", result["content"])
