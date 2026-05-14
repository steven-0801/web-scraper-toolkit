# Web Scraper Toolkit

A production-ready web scraping toolkit for different scenarios: static pages, dynamic JavaScript-rendered pages, and REST APIs.

## 🎯 What It Does

| Scraper | Target | Technology | Output |
|---------|--------|------------|--------|
| Static Scraper | Books to Scrape | requests + BeautifulSoup | books.csv |
| Dynamic Scraper | Quotes to Scrape (JS) | selenium | quotes.csv |
| API Fetcher | GitHub API | requests | github_repos.csv |

## 🛠️ Tech Stack

- **Python 3.8+** - Core language
- **requests + BeautifulSoup** - Static page scraping
- **selenium** - Dynamic/JavaScript pages
- **pandas** - Data processing and export
- **fake-useragent** - Random User-Agent rotation

## 📁 Project Structure
web-scraper-toolkit/
├── scraper_static.py # Static page scraper
├── scraper_dynamic.py # Dynamic page scraper (Selenium)
├── api_fetcher.py # API data fetcher
├── utils/ # Reusable utilities
│ ├── save_data.py # CSV/JSON/SQLite export
│ ├── common_headers.py # User-Agent management
│ ├── delay.py # Rate limiting & retry
│ ├── logger.py # Logging setup
│ └── validators.py # Data cleaning
├── data/ # Output CSV files
├── logs/ # Log files
└── requirements.txt

text

## 🚀 Quick Start

### Installation

```bash
git clone https://github.com/steven-0801/web-scraper-toolkit.git
cd web-scraper-toolkit
pip install -r requirements.txt
```
Run Static Scraper
```bash
python scraper_static.py
```
Output: data/books.csv

Run Dynamic Scraper
```bash
python scraper_dynamic.py
```
Output: data/quotes.csv

Fetch GitHub Stats
```bash
python api_fetcher.py
```
Output: data/github_repos.csv

📊 Sample Output
books.csv
title	price	rating	in_stock
A Light in the Attic	51.77	3	Yes
Tipping the Velvet	53.74	1	Yes
quotes.csv
text	author	tags
“The world is...”	Albert Einstein	philosophy, inspiration
🔧 Utils Features
Module	Functions
save_data	CSV, JSON, SQLite export with auto directory creation
common_headers	Random User-Agent rotation, request headers
delay	Random delay, retry decorator, rate limiting
logger	File + console logging with timestamps
validators	Price/rating cleaning, deduplication, filtering
⚖️ Legal & Ethical Notes
All scraped websites are public and allow scraping for learning

Rate limiting implemented (time.sleep) to avoid server overload

Respect robots.txt

For production, obtain API keys/tokens

📝 Upwork Keywords
This toolkit demonstrates skills for these job types:

Web Scraper - Product data, contact info, news articles

Data Extraction - CSV/JSON/Excel export

API Integration - REST API data fetching

BeautifulSoup - HTML parsing

Selenium - JavaScript-heavy sites

Python Automation - Scheduled data collection

📝 License
MIT

👤 Author
Steven Xiong - GitHub