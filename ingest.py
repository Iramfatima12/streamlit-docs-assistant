import os
import re
import time
import requests
from bs4 import BeautifulSoup

SITEMAP_URL = "https://docs.streamlit.io/sitemap-0.xml"

# ---------- STEP 1: Extract all URLs from the sitemap ----------
response = requests.get(SITEMAP_URL)
soup = BeautifulSoup(response.content, "xml")

all_urls = [loc.text for loc in soup.find_all("loc")]
print(f"Total URLs in the sitemap: {len(all_urls)}")

version_pattern = re.compile(r"/\d+\.\d+\.\d+/")

develop_urls = [
    url for url in all_urls
    if "/develop/" in url and not version_pattern.search(url)
]

print(f"Clean '/develop/' URLs (without versions): {len(develop_urls)}")


# ---------- STEP 2: Scraping functions ----------
os.makedirs("data", exist_ok=True)

def scrape_page(url):
    """Extract clean text from a page"""
    try:
        res = requests.get(url, timeout=10)
        page_soup = BeautifulSoup(res.text, "html.parser")
        article = page_soup.find("article")
        if not article:
            return None
        text_parts = article.find_all(["p", "h1", "h2", "h3", "li", "code"])
        full_text = "\n".join([t.get_text() for t in text_parts])
        return full_text
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return None

def url_to_filename(url):
    """Convert a URL into a safe filename"""
    name = url.replace("https://docs.streamlit.io/", "").replace("/", "_")
    return f"data/{name}.txt"


# ---------- STEP 3: Full scraping (all 273 pages) ----------
all_target_urls = develop_urls  # not just the 10 test pages now, all URLs

for i, url in enumerate(all_target_urls):
    print(f"[{i+1}/{len(all_target_urls)}] Scraping: {url}")
    content = scrape_page(url)
    if content:
        filepath = url_to_filename(url)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
    time.sleep(0.5)

print("Full scraping done!")