import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from typing import List


def normalize_url(url: str) -> str:
    """Normalize the URL by removing trailing slashes and ensuring it has a scheme."""

    if not url:
        return ""
    parsed_url = urlparse(url)
    if not parsed_url.scheme:
        url = 'https://' + url
    return url


HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}


def extract_insight(htms: str)-> List[str]:
    """
    Extract insights from the HTML content.
    
    :param htms: HTML content as a string
    :return: List of insights extracted from the HTML
    """
    soup = BeautifulSoup(htms, 'html.parser')
    tags = soup.find_all(['h1', 'h2', 'h3', 'p',])
    insights = []
    
    for tag in tags:
        text = tag.get_text(strip=True)
        if text and len(text) > 100:  # Only include insights longer than 100 characters
            insights.append(text)
    print(f'[SCRAPER] Extracted {len(insights)} insights from the HTML content.')
    return insights[:3]


def scrape_website(url: str,) -> List[str]:
    """
    Scrape the website for insights.
    :param url: The URL of the website to scrape
    :return: List of insights extracted from the website
    """
    # Normalize the URL to ensure it has a scheme
    normalized_url = normalize_url(url)
    
    if not normalized_url:
        return []
    
    # Define the list of potential "About" page URLs
    about_variants = [
        "/about",
        "/about-us",
        "/about-us/",
        "/about-us/index.html",
        "/about/index.html",
        "/company",
        "/company/",
        "/company/index.html",
        "/about_us",
        "/overview",
    ]

    for about in about_variants:
        about_url = urljoin(normalized_url, about)  # Join the base URL with the about page variant
        try:
            response = requests.get(about_url, headers=HEADERS, timeout=10)
            if response.status_code == 200:
                insights = extract_insight(response.text)
                return insights
            
        except requests.RequestException as e:
            print(f"[SCRAPER ERROR] Error accessing {about_url}: {e}")

            
    # If no specific "About" page is found, scrape the home page
    try:
        home_response = requests.get(normalized_url, headers=HEADERS, timeout=10)
        home_response.raise_for_status()  # Raise an error for HTTP errors
        insights = extract_insight(home_response.text)
        
        return insights
    except requests.RequestException as e:
        print(f"[SCRAPER ERROR] Error accessing {normalized_url}: {e}")
        return []



if __name__ == "__main__":
    # Example usage
    test_url = "apollo.io"
    insights = scrape_website(test_url)
    print(f"Extracted insights: {insights}")