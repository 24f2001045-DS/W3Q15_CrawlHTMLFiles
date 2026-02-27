import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import string

BASE_URL = "https://sanand0.github.io/tdsdata/crawl_html/"
visited = set()
html_files = set()


def is_valid_link(url):
    parsed = urlparse(url)

    # Stay inside target folder
    if not url.startswith(BASE_URL):
        return False

    # Only .html files
    if not url.endswith(".html"):
        return False

    return True


def crawl(url):
    if url in visited:
        return

    print("Visiting:", url)
    visited.add(url)

    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")

        # Collect this file if it is HTML
        if url.endswith(".html"):
            html_files.add(url)

        # Find links
        for link in soup.find_all("a", href=True):
            full_url = urljoin(url, link["href"])

            if is_valid_link(full_url) and full_url not in visited:
                crawl(full_url)

    except Exception as e:
        print("Error:", e)


def count_O_to_Z():
    count = 0

    for file_url in html_files:
        filename = file_url.split("/")[-1]

        if filename:
            first_letter = filename[0].upper()
            if first_letter in string.ascii_uppercase:
                if first_letter >= "O" and first_letter <= "Z":
                    count += 1

    return count


if __name__ == "__main__":
    crawl(BASE_URL)

    print("\nTotal HTML files found:", len(html_files))

    result = count_O_to_Z()
    print("Files starting with O–Z:", result)