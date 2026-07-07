# Recursive Web Crawler

This project is a simple web crawler designed to browse, index, and navigate through content on the internet. Because webpages naturally link to other webpages, the process of navigating deeper into a website is uniquely suited for a recursive approach. The program chooses a starting page, processes its details, and automatically navigates down the chain of links it finds.

To meet project constraints that forbid the use of traditional loops, this program utilizes Mutual Recursion (two separate functions calling each other) to handle both depth navigation and horizontal link list parsing.

## Features
* **Recursive Path Finding:** Uses a dual-function system (`webCrawl` and `recurseList`) to systematically move down subpages and work through link lists without a single `for` or `while` loop.
* **Infinite Loop Prevention:** Keeps track of all visited addresses so the crawler never gets trapped running in circles on the same pages.
* **Depth Hard-Limits:** Uses a strict max-depth threshold to cleanly cut off operations before the script gets lost in the near-infinite depths of the internet.
* **Content Validation:** Safely checks page headers to verify content is HTML, meaning it will automatically reject and skip non-text items like JPEG files or PDFs.
* **Graceful Error Handling:** Catches dead links or invalid pages (like 404 errors) safely, allowing the script to log the issue and instantly move to the next target.

## Code Architecture

The crawler relies entirely on a mutually recursive relationship between two core functions:

1. **`webCrawl`**: Targets a single URL, confirms it hasn't been visited, checks its content type, downloads the page, and parses out all available hyperlinks. It then hands that list of links over to `recurseList`.
2. **`recurseList`**: Processes the extracted link collection. It takes the first link from the list, resolves it into a complete URL, calls `webCrawl` to dive deeper, and then recursively calls itself to handle the remaining links in the array.

## System Dependencies
This script uses standard Python libraries alongside two common web scraping tools:
* `requests`: For sending HTTP commands and retrieving webpage data.
* `beautifulsoup4`: For filtering and extracting structural anchor tags (`<a>`) out of the page layout.

You can install these dependencies using `pip`:
```bash
pip install requests beautifulsoup4
