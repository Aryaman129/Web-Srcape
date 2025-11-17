# Web-Scrape

A Python web scraper for extracting news headlines from news websites.

## Description

This project demonstrates web scraping techniques using Python, requests, and BeautifulSoup to extract top news headlines from news websites and save them to a text file.

## Features

- Scrapes news headlines from news websites
- Uses requests library for HTTP requests
- Uses BeautifulSoup for HTML parsing
- Saves headlines to a text file
- Handles errors gracefully with fallback sample data

## Requirements

- Python 3.x
- requests
- beautifulsoup4

## Installation

1. Clone this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the scraper:
```bash
python3 news_scraper.py
```

The script will:
1. Scrape headlines from a news website
2. Display the headlines in the console
3. Save all headlines to `headlines.txt`

## Files

- `news_scraper.py` - Main Python script for scraping news headlines
- `requirements.txt` - Python dependencies
- `headlines.txt` - Output file containing scraped headlines

## How It Works

The scraper:
1. Sends an HTTP GET request to a news website
2. Parses the HTML content using BeautifulSoup
3. Extracts headline text from HTML elements (h2, h3 tags)
4. Filters and deduplicates the headlines
5. Saves the results to a text file

## Note

The scraper includes sample headlines for demonstration purposes when live websites are unavailable or blocked. In production, you can modify the URL in the script to scrape from your preferred news source.
