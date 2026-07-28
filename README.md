# 🚀 Automated Lead Generation & Business Intelligence Scraper

A high-performance, asynchronous Python Web Scraping pipeline designed to extract business leads, validate domain contacts, extract social profiles, and generate clean CSV/Excel datasets for sales outreach and market research.

---

## 🌟 Key Features
- **Concurrent Scraping**: Uses `ThreadPoolExecutor` to extract data from hundreds of websites in parallel.
- **Contact Extraction**: Regex-powered automatic extraction of emails, phone numbers, and social media handles (LinkedIn, Twitter, Facebook, GitHub).
- **Domain Health & Status Tracking**: Validates HTTP response codes and handles timeout/connection errors gracefully.
- **Multi-Format Export**: Exports structured output to both `.csv` and `.xlsx` (Excel) formats.
- **Production Logging**: Comprehensive logging system tracking job progress and diagnostic stats.

---

## 🛠️ Tech Stack & Dependencies
- **Core**: Python 3.9+
- **Scraping**: `BeautifulSoup4`, `requests`
- **Data Engineering**: `pandas`, `openpyxl`
- **Concurrency**: `concurrent.futures`

---

## ⚡ Quick Start

### 1. Installation
```bash
git clone https://github.com/your-username/lead-generation-scraper.git
cd lead-generation-scraper
pip install -r requirements.txt
```

### 2. Usage
Run the main pipeline:
```bash
python main.py
```

---

## 📊 Sample Output Schema

| Domain | URL | Company Name | Emails | Phones | Social Links | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `python.org` | `https://www.python.org` | Welcome to Python.org | `info@python.org` | N/A | `github.com/python` | Active |
| `httpbin.org` | `https://httpbin.org` | httpbin.org | `info@httpbin.org` | N/A | N/A | Active |

---

## 💼 Client Use Cases & Freelance Applications
- **B2B Lead Generation**: Scrape specific local business directories for contact details.
- **Market Research**: Aggregate product prices and competitor metadata.
- **E-Commerce Auditing**: Validate active site links and SEO meta descriptions.
