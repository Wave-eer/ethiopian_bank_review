#!/usr/bin/env python3
"""
Preprocesses the scraped review data:
1. Removes duplicates by 'review_id'.
2. Handles missing values (drops rows missing 'review_text' or 'rating').
3. Normalizes dates to YYYY-MM-DD format.
"""

import os
import sys
import pandas as pd

def preprocess_reviews(df):
    """
    Cleans and normalizes review data.
    """
    if df.empty:
        return df

    # Copy DataFrame to avoid modifying original
    cleaned_df = df.copy()

    # 1. Handle missing values: drop rows missing review_text or rating
    # We strip spaces first if it's text
    if 'review_text' in cleaned_df.columns:
        # Cast to string and strip whitespace, handling float/NaN
        cleaned_df['review_text'] = cleaned_df['review_text'].astype(str).str.strip()
        # Drop rows where text is empty string, 'nan', or null
        cleaned_df = cleaned_df[
            (cleaned_df['review_text'] != '') & 
            (cleaned_df['review_text'].notna()) & 
            (cleaned_df['review_text'].str.lower() != 'nan')
        ]
        
    if 'rating' in cleaned_df.columns:
        cleaned_df = cleaned_df[cleaned_df['rating'].notna()]
        # rating should be numerical
        cleaned_df['rating'] = pd.to_numeric(cleaned_df['rating'], errors='coerce')
        cleaned_df = cleaned_df[cleaned_df['rating'].notna()]

    # 2. Duplicate removal by review_id
    if 'review_id' in cleaned_df.columns:
        cleaned_df = cleaned_df.drop_duplicates(subset=['review_id'])

    # 3. Date normalization to YYYY-MM-DD format
    if 'date' in cleaned_df.columns:
        # Convert to datetime (with utc=True or coerce if different formats exist)
        cleaned_df['date'] = pd.to_datetime(cleaned_df['date'], errors='coerce', format='mixed', utc=True)
        # Drop rows with invalid dates
        cleaned_df = cleaned_df[cleaned_df['date'].notna()]
        # Format as YYYY-MM-DD
        cleaned_df['date'] = cleaned_df['date'].dt.strftime('%Y-%m-%d')

    return cleaned_df

def main():
    raw_path = os.path.join("data", "raw_reviews.csv")
    cleaned_path = os.path.join("data", "preprocessed_reviews.csv")

    if not os.path.exists(raw_path):
        print(f"Error: Raw reviews file not found at {raw_path}", file=sys.stderr)
        sys.exit(1)

    print(f"Reading raw data from {raw_path}...")
    df = pd.read_csv(raw_path)
    
    initial_shape = df.shape[0]
    print(f"Initial row count: {initial_shape}")
    
    cleaned_df = preprocess_reviews(df)
    
    final_shape = cleaned_df.shape[0]
    print(f"Final row count after preprocessing: {final_shape}")
    print(f"Removed {initial_shape - final_shape} rows.")

    os.makedirs("data", exist_ok=True)
    cleaned_df.to_csv(cleaned_path, index=False)
    print(f"Saved preprocessed data to {cleaned_path}")

if __name__ == "__main__":
    main()
