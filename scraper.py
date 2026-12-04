"""Scrape practice quotes from quotes.toscrape.com and save them locally."""

import json
import time
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "StudentQuoteScraper/1.0 (learning project; polite requests)"
}
REQUEST_TIMEOUT = 10
REQUEST_DELAY = 1
OUTPUT_FOLDER = Path(__file__).resolve().parent
JSON_FILE = OUTPUT_FOLDER / "quotes.json"
TEXT_FILE = OUTPUT_FOLDER / "quotes.txt"


def extract_quotes(html):
    """Extract quote text, author and tags from one HTML page."""
    soup = BeautifulSoup(html, "html.parser")
    page_quotes = []

    for quote_box in soup.select("div.quote"):
        quote_element = quote_box.select_one("span.text")
        author_element = quote_box.select_one("small.author")

        # Skip incomplete records instead of calling get_text() on None.
        if quote_element is None or author_element is None:
            continue

        tags = [
            tag.get_text(strip=True)
            for tag in quote_box.select("a.tag")
        ]

        page_quotes.append({
            "text": quote_element.get_text(strip=True),
            "author": author_element.get_text(strip=True),
            "tags": tags
        })

    next_element = soup.select_one("li.next a")
    next_url = None

    if next_element is not None and next_element.get("href"):
        next_url = urljoin(BASE_URL, next_element["href"])

    return page_quotes, next_url


def scrape_quotes():
    """Visit each page politely and return every quote that was collected."""
    current_url = BASE_URL
    all_quotes = []
    visited_urls = set()
    session = requests.Session()
    session.headers.update(HEADERS)

    try:
        while current_url:
            if current_url in visited_urls:
                print("A repeated page URL was detected. Stopping pagination.")
                break

            visited_urls.add(current_url)
            print(f"Reading: {current_url}")

            try:
                response = session.get(current_url, timeout=REQUEST_TIMEOUT)
                response.raise_for_status()
            except requests.RequestException as error:
                print(f"Could not fetch this page: {error}")
                print("The scraper will save any results collected so far.")
                break

            page_quotes, next_url = extract_quotes(response.text)
            all_quotes.extend(page_quotes)
            print(f"Quotes found on this page: {len(page_quotes)}")

            current_url = next_url
            if current_url:
                time.sleep(REQUEST_DELAY)

    finally:
        session.close()

    return all_quotes


def save_json(quotes):
    """Save scraped quotes as formatted JSON."""
    with JSON_FILE.open("w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=2, ensure_ascii=False)


def save_text(quotes):
    """Save the quotes in a readable text format."""
    with TEXT_FILE.open("w", encoding="utf-8") as file:
        if not quotes:
            file.write("No quotes were collected. Run scraper.py while connected to the internet.\n")
            return

        for number, quote in enumerate(quotes, start=1):
            file.write(f"Quote {number}\n")
            file.write(f"Text: {quote['text']}\n")
            file.write(f"Author: {quote['author']}\n")
            file.write(f"Tags: {', '.join(quote['tags']) if quote['tags'] else 'None'}\n")
            file.write("-" * 70 + "\n")


def print_summary(quotes):
    """Print count, most quoted author and most common tag."""
    print("\n========== SCRAPING SUMMARY ==========")
    print(f"Total quotes collected: {len(quotes)}")

    if not quotes:
        print("No author or tag summary is available.")
        return

    author_counts = Counter(quote["author"] for quote in quotes)
    tag_counts = Counter(
        tag
        for quote in quotes
        for tag in quote["tags"]
    )

    most_common_author, author_count = author_counts.most_common(1)[0]
    print(f"Most quoted author: {most_common_author} ({author_count} quotes)")

    if tag_counts:
        most_common_tag, tag_count = tag_counts.most_common(1)[0]
        print(f"Most common tag: {most_common_tag} ({tag_count} uses)")
    else:
        print("Most common tag: No tags found")


def main():
    """Run the scraper, save both output files and show a summary."""
    print("Starting quote scraper.")
    print("Source: https://quotes.toscrape.com/")
    print("The program waits one second between page requests.")

    quotes = scrape_quotes()
    save_json(quotes)
    save_text(quotes)
    print_summary(quotes)

    print(f"\nJSON saved to: {JSON_FILE.name}")
    print(f"Text saved to: {TEXT_FILE.name}")
    if not quotes:
        print("Check your internet connection and try running the program again.")


if __name__ == "__main__":
    main()
