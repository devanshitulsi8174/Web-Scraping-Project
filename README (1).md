# Web Scraping Project 🕸️

A lightweight, beginner-friendly web scraper built in Python using **Requests** and **BeautifulSoup**. It crawls a target website page-by-page, extracts structured data, and exports it into clean **CSV** and **JSON** datasets — ready for analysis.

## 📌 Overview

This project demonstrates the core web scraping workflow:

1. **Fetch** — Download HTML pages with `requests`.
2. **Parse** — Use `BeautifulSoup` to navigate the HTML/DOM and locate the elements you need (tags, classes, links).
3. **Extract** — Pull out structured fields (text, author, tags, links).
4. **Paginate** — Automatically follow "Next" links to crawl an entire site.
5. **Export** — Save the collected dataset as `.csv` and `.json` for downstream analysis in Excel, Pandas, or a BI tool.

By default it targets [quotes.toscrape.com](https://quotes.toscrape.com/) — a public sandbox site built specifically for scraping practice, so it's safe to run and learn from. Swap in any other site by editing the CSS selectors in `scraper.py`.

## 📁 Project Structure

```
web-scraping-project/
├── scraper.py              # Main scraper (fetch → parse → export)
├── requirements.txt        # Python dependencies
├── fixtures/
│   └── sample_page.html    # Local sample page for offline testing
├── output/
│   ├── quotes.csv          # Generated dataset (CSV)
│   └── quotes.json         # Generated dataset (JSON)
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/devanshitulsi8174/Web-Scraping-Project.git
cd Web-Scraping-Project
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the scraper
```bash
python scraper.py
```

Optional flags:
```bash
python scraper.py --pages 3          # limit to the first 3 pages
python scraper.py --url <target_url> # point at a different site
```

Output is written to `output/quotes.csv` and `output/quotes.json`.

## 🧠 How It Works

| Step | What happens |
|------|---------------|
| `fetch_page()` | Sends a GET request with a browser-like User-Agent and returns parsed HTML |
| `parse_quotes()` | Selects each `.quote` block and extracts text, author, tags, and author link |
| `get_next_page_url()` | Looks for a `.next > a` pagination link and follows it |
| `scrape()` | Loops through all pages until there's no "Next" button (or `--pages` limit is hit) |
| `save_csv()` / `save_json()` | Writes the collected records to disk |

## 📊 Sample Output

| quote | author | tags | author_page |
|---|---|---|---|
| "The world as we have created it..." | Albert Einstein | change, deep-thoughts | /author/Albert-Einstein |
| "It is our choices, Harry..." | J.K. Rowling | abilities, choices | /author/J-K-Rowling |
| "There are only two ways to live..." | Albert Einstein | inspirational, life | /author/Albert-Einstein |

## 🖥️ Live Demo

**Console output while scraping:**

```
[+] Scraping page 1: https://quotes.toscrape.com/
    -> collected 10 records (total so far: 10)
[+] Scraping page 2: https://quotes.toscrape.com/page/2/
    -> collected 10 records (total so far: 20)
[+] Scraping page 3: https://quotes.toscrape.com/page/3/
    -> collected 10 records (total so far: 30)

[✓] Done. 30 records saved to:
    - output/quotes.csv
    - output/quotes.json
```

> 📷 *Add your own terminal/browser screenshot here after running the scraper locally:*
> `![Demo Screenshot](assets/demo-screenshot.png)`

## 🛠️ Tech Stack

- **Python 3.10+**
- **Requests** — HTTP requests
- **BeautifulSoup4** — HTML parsing
- **CSV / JSON** — standard library, for export

## 🧩 No-Code Alternative

Not comfortable with Python? The same data can be collected using visual scraping tools like:
- **[Octoparse](https://www.octoparse.com/)**
- **[ParseHub](https://www.parsehub.com/)**

Both let you point-and-click on page elements to build a scraping workflow without writing code.

## ⚖️ Ethics & Legal Note

Always check a site's `robots.txt` and Terms of Service before scraping. This project targets `quotes.toscrape.com`, which is explicitly built for scraping practice. When scraping real-world sites, scrape responsibly: respect rate limits, avoid scraping personal/private data, and follow the site's usage policy.

## 📄 License

MIT License — free to use and modify.
