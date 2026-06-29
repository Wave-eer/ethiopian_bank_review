#!/usr/bin/env python3
"""
Scrapes customer reviews from Google Play Store for:
1. Commercial Bank of Ethiopia (CBE) - et.com.cbe.superapp
2. Bank of Abyssinia (BOA) - com.boa.mobile
3. Dashen Bank - com.dashen.mobile

Saves the raw output into the 'data/' directory.
"""

import os
import sys
import pandas as pd
from google_play_scraper import Sort, reviews_all, reviews

# Target bank applications on Google Play Store
BANKS = {
    "Commercial Bank of Ethiopia": "prod.cbe.birr",
    "Bank of Abyssinia": "com.boa.boaMobileBanking",
    "Dashen Bank": "com.dashen.dashensuperapp"
}

def scrape_bank_reviews(bank_name, app_id, count=250):
    """
    Scrapes reviews for a single bank app.
    """
    print(f"Scraping reviews for {bank_name} ({app_id})...")
    try:
        # Fetching reviews using google-play-scraper
        # Using reviews() function to fetch a batch of reviews sorted by newest or most relevant
        result, _ = reviews(
            app_id,
            lang='en', # default to English language reviews if possible
            country='et',
            sort=Sort.NEWEST,
            count=count
        )
        
        if not result:
            print(f"No reviews found or retrieved for {bank_name}.")
            return []
            
        processed_reviews = []
        for r in result:
            processed_reviews.append({
                "review_id": r.get("reviewId"),
                "review_text": r.get("content"),
                "rating": r.get("score"),
                "date": r.get("at"),
                "bank_name": bank_name,
                "source": "Google Play Store"
            })
            
        print(f"Successfully scraped {len(processed_reviews)} reviews for {bank_name}.")
        return processed_reviews
    except Exception as e:
        print(f"Error scraping reviews for {bank_name}: {e}", file=sys.stderr)
        return []

def main():
    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)
    
    all_data = []
    for bank_name, app_id in BANKS.items():
        bank_reviews = scrape_bank_reviews(bank_name, app_id, count=250)
        all_data.extend(bank_reviews)
        
    if not all_data:
        print("No data collected. Exiting.")
        sys.exit(1)
        
    # Convert list of dicts to DataFrame
    df = pd.DataFrame(all_data)
    
    # Save raw reviews
    raw_output_path = os.path.join("data", "raw_reviews.csv")
    df.to_csv(raw_output_path, index=False)
    print(f"Saved {len(df)} raw reviews to {raw_output_path}")

if __name__ == "__main__":
    main()
