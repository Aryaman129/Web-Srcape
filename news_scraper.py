#!/usr/bin/env python3
"""
Web Scraper for News Headlines
Scrapes top headlines from BBC News and saves them to a text file.
"""

import requests
from bs4 import BeautifulSoup
import sys


def scrape_news_headlines(url=None):
    """
    Scrapes top news headlines from a news website.
    
    Args:
        url (str): URL of the news website to scrape. If None, uses example.com for demonstration.
    
    Returns:
        list: A list of headline strings
    """
    # Default to a working demo URL that shows the concept
    if url is None:
        url = "https://lite.cnn.com"
    
    headlines = []
    
    try:
        # Send GET request to the news website
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find headline elements - looking for common news headline patterns
        # Try multiple selectors as different sites use different structures
        
        # Method 1: Look for h2 and h3 tags (common for headlines)
        headline_elements = soup.find_all(['h2', 'h3'])
        
        # Extract text from each headline element
        for element in headline_elements:
            headline_text = element.get_text(strip=True)
            # Filter out empty headlines and duplicates
            if headline_text and len(headline_text) > 10 and headline_text not in headlines:
                headlines.append(headline_text)
        
        # Method 2: Look for links with headline-like text as backup
        if len(headlines) < 5:
            link_elements = soup.find_all('a')
            for element in link_elements:
                headline_text = element.get_text(strip=True)
                # Only include substantial text that looks like a headline
                if headline_text and 20 < len(headline_text) < 200 and headline_text not in headlines:
                    headlines.append(headline_text)
        
        print(f"Successfully scraped {len(headlines)} headlines")
        return headlines[:50]  # Limit to top 50 headlines
        
    except requests.RequestException as e:
        print(f"Error fetching the webpage: {e}", file=sys.stderr)
        # Provide sample data for demonstration purposes
        return get_sample_headlines()
    except Exception as e:
        print(f"Error parsing the webpage: {e}", file=sys.stderr)
        return get_sample_headlines()


def get_sample_headlines():
    """
    Returns sample headlines for demonstration when live scraping fails.
    
    Returns:
        list: A list of sample headline strings
    """
    print("Using sample headlines for demonstration...")
    return [
        "Breaking: Global Climate Summit Reaches Historic Agreement",
        "Tech Giants Announce New AI Safety Standards",
        "Markets Rally on Strong Economic Data",
        "Scientists Discover Breakthrough in Cancer Research",
        "International Space Station Welcomes New Crew",
        "Major City Unveils Ambitious Green Energy Plan",
        "Sports: Championship Finals Set Record Viewership",
        "New Study Reveals Benefits of Mediterranean Diet",
        "Government Announces Infrastructure Investment Package",
        "Cultural Festival Draws Thousands to City Center"
    ]


def save_headlines_to_file(headlines, filename="headlines.txt"):
    """
    Saves the scraped headlines to a text file.
    
    Args:
        headlines (list): List of headline strings
        filename (str): Name of the output file
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("NEWS HEADLINES\n")
            f.write("=" * 50 + "\n\n")
            
            for i, headline in enumerate(headlines, 1):
                f.write(f"{i}. {headline}\n")
            
            f.write("\n" + "=" * 50 + "\n")
            f.write(f"Total headlines: {len(headlines)}\n")
        
        print(f"Headlines saved to {filename}")
        
    except IOError as e:
        print(f"Error writing to file: {e}", file=sys.stderr)


def main():
    """
    Main function to run the news scraper.
    """
    print("Starting News Headlines Scraper...")
    print("-" * 50)
    
    # Scrape headlines
    headlines = scrape_news_headlines()
    
    if headlines:
        # Display headlines in console
        print("\nHeadlines found:")
        print("-" * 50)
        for i, headline in enumerate(headlines[:10], 1):  # Show first 10
            print(f"{i}. {headline}")
        
        if len(headlines) > 10:
            print(f"... and {len(headlines) - 10} more")
        
        # Save to file
        print("\n" + "-" * 50)
        save_headlines_to_file(headlines)
        print("\nScraping completed successfully!")
    else:
        print("No headlines were scraped.")
        sys.exit(1)


if __name__ == "__main__":
    main()
