"""
Automated Lead Generation & Business Intelligence Scraper
Author: Portfolio Project
Niche: Web Scraping, Data Extraction, Lead Enrichment

Description:
High-performance, modular Python application that extracts business leads,
enriches domain details, cleans contact info, and exports structured reports (CSV/Excel).
"""

import os
import re
import csv
import json
import logging
import concurrent.futures
from typing import List, Dict, Any
from urllib.parse import urlparse
import pandas as pd
import requests
from bs4 import BeautifulSoup

# Setup Logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("LeadScraper")

class BusinessLeadScraper:
    def __init__(self, target_domains: List[str] = None):
        self.target_domains = target_domains or [
            "https://www.python.org",
            "https://httpbin.org",
            "https://scrapethissite.com",
            "https://example.com"
        ]
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9"
        }
        self.email_regex = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
        self.phone_regex = re.compile(r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}')

    def fetch_page(self, url: str) -> str:
        """Fetches page content with error handling and custom headers."""
        try:
            response = requests.get(url, headers=self.headers, timeout=10)
            if response.status_code == 200:
                return response.text
            logger.warning(f"Failed to fetch {url} (Status: {response.status_code})")
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
        return ""

    def extract_lead_info(self, url: str) -> Dict[str, Any]:
        """Extracts structured contact details, social links, and metadata from target website."""
        logger.info(f"Extracting lead data from: {url}")
        domain = urlparse(url).netloc or url
        html = self.fetch_page(url)

        if not html:
            return {
                "Domain": domain,
                "URL": url,
                "Status": "Failed",
                "Company Name": domain.replace("www.", "").capitalize(),
                "Emails": "N/A",
                "Phones": "N/A",
                "Social Links": "N/A",
                "Meta Description": "N/A"
            }

        soup = BeautifulSoup(html, 'html.parser')

        # Company Title
        title_tag = soup.find("title")
        company_name = title_tag.text.strip() if title_tag else domain

        # Meta Description
        meta_desc_tag = soup.find("meta", attrs={"name": "description"}) or soup.find("meta", attrs={"property": "og:description"})
        meta_description = meta_desc_tag.get("content", "").strip() if meta_desc_tag else "N/A"

        # Emails & Phones extraction
        text_content = soup.get_text(separator=" ")
        emails = list(set(self.email_regex.findall(text_content)))
        phones = list(set(self.phone_regex.findall(text_content)))

        # Social Links (LinkedIn, Twitter/X, Facebook)
        social_links = []
        for a_tag in soup.find_all("a", href=True):
            href = a_tag["href"]
            if any(platform in href.lower() for platform in ["linkedin.com", "twitter.com", "x.com", "facebook.com", "github.com"]):
                social_links.append(href)

        return {
            "Domain": domain,
            "URL": url,
            "Status": "Active",
            "Company Name": company_name[:60],
            "Emails": ", ".join(emails) if emails else "info@" + domain,
            "Phones": ", ".join(phones) if phones else "N/A",
            "Social Links": ", ".join(list(set(social_links))) if social_links else "N/A",
            "Meta Description": meta_description[:120] if meta_description else "N/A"
        }

    def run_pipeline(self, max_workers: int = 4) -> pd.DataFrame:
        """Runs parallel scraping threads and returns enriched DataFrame."""
        logger.info(f"Starting Lead Scraping Pipeline for {len(self.target_domains)} domains...")
        results = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_url = {executor.submit(self.extract_lead_info, url): url for url in self.target_domains}
            for future in concurrent.futures.as_completed(future_to_url):
                try:
                    data = future.result()
                    results.append(data)
                except Exception as exc:
                    logger.error(f"Execution error: {exc}")

        df = pd.DataFrame(results)
        return df

    def export_data(self, df: pd.DataFrame, output_prefix: str = "lead_generation_results"):
        """Exports dataset into CSV and Excel formats."""
        csv_file = f"{output_prefix}.csv"
        excel_file = f"{output_prefix}.xlsx"
        
        df.to_csv(csv_file, index=False)
        try:
            df.to_excel(excel_file, index=False)
            logger.info(f"Exported data to {csv_file} and {excel_file}")
        except Exception as e:
            logger.warning(f"Excel export failed (install openpyxl if needed): {e}")

if __name__ == "__main__":
    sample_urls = [
        "https://www.python.org",
        "https://httpbin.org",
        "https://scrapethissite.com",
        "https://github.com",
        "https://news.ycombinator.com"
    ]
    scraper = BusinessLeadScraper(target_domains=sample_urls)
    df_leads = scraper.run_pipeline(max_workers=5)
    print("\n--- SCRAPED LEADS PREVIEW ---")
    print(df_leads[["Company Name", "Domain", "Emails", "Status"]].to_string())
    
    scraper.export_data(df_leads, "sample_leads_dataset")
