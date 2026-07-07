import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin 
import sys

def webCrawl(url, currentDepth, maxDepth):
    # Base Case 1: max depth reached
    if currentDepth > maxDepth:
        return

    # Base Case 2: URL already visited
    if url in visitedURLS:
        return

    # Add to visited set
    visitedURLS.add(url)

    # Print with indentation to visualize subpage structure
    print(f"{'      ' * currentDepth} Crawling: {url}")

    try:
        # Defines headers to imitate a regular browser since some sites block crawling without it
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Verify content is HTML aka a webpage and not a file
        contentType = response.headers.get("Content-Type", "")
        if "text/html" not in contentType:
            print(f"{'      ' * currentDepth} [!] SKIPPING NON-HTML CONTENT [!] {contentType}")
            return

        # Use imported library to process and interpret the current page 
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Extract hyperlink data in the current page 
        linksList = [a.get("href") for a in soup.find_all("a", href=True)]
        
        recurseList(linksList, url, currentDepth + 1, maxDepth)

    except Exception as excp:
        # Error message for invalid inputs like files
        print(f"{'  ' * currentDepth} [!] ERROR [!] {excp}")
        return

# Secondary recursive helper function to help with avoiding iteration as per directions
def recurseList(links, baseUrl, nextDepth, maxDepth):
    # Base Case: list is empty
    if not links:
        return

    # Process first element
    currentLink = links[0]
    
    # Convert shortened URL to full usable URL
    fullUrl = urljoin(baseUrl, currentLink)

    # Recursive call to visit the current link
    webCrawl(fullUrl, nextDepth, maxDepth)

    # Cut off the first element in the list that's already been processed 
    otherLinks = links[1:]
    
    # Recursively process the rest of the list at the current level of recursion after finishing with the first one
    recurseList(otherLinks, baseUrl, nextDepth, maxDepth)

# Tracks visited URLs to stop infinite loops and reprocessing
visitedURLS = set()
#The starting URL can be changed for testing purposes
startURL = "http://books.toscrape.com" 
maxDepth = 2

# Sets recursion limit, program jumps back immediately if a page contains more links
sys.setrecursionlimit(10000)

print(f"Starting crawl on {startURL}...")
webCrawl(startURL, 0, maxDepth)