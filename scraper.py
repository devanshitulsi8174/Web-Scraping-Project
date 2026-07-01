"""
scraper.py
----------
A simple, well-structured web scraper built with requests + BeautifulSoup.

Target site: https://quotes.toscrape.com/
This is a public sandbox site built specifically for practicing web scraping,
so it's safe and legal to scrape for demo/learning purposes.

What it does:
    1. Requests each page of the site (handles pagination automatically).
    2. Parses the HTML with BeautifulSoup.
    3. Extracts: quote text, author, tags, and the author's bio page link.
    4. Saves the collected dataset to both CSV and JSON in /output.

Usage:
    python scraper.py
    python scraper.py --pages 3          # limit to first 3 pages
    python scraper.py --url <other_site> # point at a different site (structure-dependent)
"""

import argparse
import csv
import json
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}
OUTPUT_DIR = Path(__file__).parent / "output"


def fetch_page(url: str) -> BeautifulSoup:
    """Fetch a URL and return a parsed BeautifulSoup object."""
    resp = requests.get(url, headers=HEADERS, timeout=10)
    resp.raise_for_status()
    return BeautifulSoup(resp.text, "html.parser")


def parse_quotes(soup: BeautifulSoup, page_url: str) -> list[dict]:
    """Extract quote records from a single page's soup object."""
    records = []
    for block in soup.select(".quote"):
        text = block.select_one(".text").get_text(strip=True)
        author = block.select_one(".author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in block.select(".tags .tag")]
        author_link_tag = block.select_one("a")
        author_link = (
            urljoin(page_url, author_link_tag["href"]) if author_link_tag else None
        )
        records.append(
            {
                "quote": text,
                "author": author,
                "tags": ", ".join(tags),
                "author_page": author_link,
            }
        )
    return records


def get_next_page_url(soup: BeautifulSoup, current_url: str) -> str | None:
    """Find the 'Next' pagination link, if it exists."""
    next_btn = soup.select_one(".next > a")
    if next_btn:
        return urljoin(current_url, next_btn["href"])
    return None


def scrape(start_url: str, max_pages: int | None = None) -> list[dict]:
    """Crawl the site page by page and collect all quote records."""
    all_records = []
    url = start_url
    page_num = 1

    while url:
        print(f"[+] Scraping page {page_num}: {url}")
        soup = fetch_page(url)
        page_records = parse_quotes(soup, url)
        all_records.extend(page_records)
        print(f"    -> collected {len(page_records)} records "
              f"(total so far: {len(all_records)})")

        if max_pages and page_num >= max_pages:
            break

        url = get_next_page_url(soup, url)
        page_num += 1
        time.sleep(0.5)  # be polite between requests

    return all_records


def save_csv(records: list[dict], path: Path) -> None:
    if not records:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)


def save_json(records: list[dict], path: Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(description="Scrape quotes.toscrape.com")
    parser.add_argument("--url", default=BASE_URL, help="Starting URL to scrape")
    parser.add_argument("--pages", type=int, default=None, help="Max pages to scrape")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(exist_ok=True)

    records = scrape(args.url, max_pages=args.pages)

    csv_path = OUTPUT_DIR / "quotes.csv"
    json_path = OUTPUT_DIR / "quotes.json"
    save_csv(records, csv_path)
    save_json(records, json_path)

    print(f"\n[✓] Done. {len(records)} records saved to:")
    print(f"    - {csv_path}")
    print(f"    - {json_path}")


if __name__ == "__main__":
    main()
