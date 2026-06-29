#!/usr/bin/env python3
"""
Task 3: Data Insertion Script
Reads the preprocessed and analyzed reviews from 'data/analyzed_reviews.csv'
and inserts them into the PostgreSQL database using psycopg2.
"""

import os
import sys
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values

# Database connection configuration (can be overridden by environment variables)
DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_PORT = os.environ.get("DB_PORT", "5432")
DB_NAME = os.environ.get("DB_NAME", "bank_reviews_db")
DB_USER = os.environ.get("DB_USER", "postgres")
DB_PASS = os.environ.get("DB_PASS", "postgres")

# Define target banks and their corresponding details
BANKS_METADATA = [
    {"bank_id": "cbe", "bank_name": "Commercial Bank of Ethiopia", "app_name": "CBEBirr Plus"},
    {"bank_id": "boa", "bank_name": "Bank of Abyssinia", "app_name": "BoA Mobile"},
    {"bank_id": "dashen", "bank_name": "Dashen Bank", "app_name": "Dashen Bank Super App"}
]

# Map review bank name strings to bank_ids in the database
BANK_NAME_MAP = {
    "Commercial Bank of Ethiopia": "cbe",
    "Bank of Abyssinia": "boa",
    "Dashen Bank": "dashen"
}

def connect_db():
    """
    Establishes connection to the PostgreSQL database.
    """
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}", file=sys.stderr)
        return None

def insert_banks(cursor):
    """
    Inserts bank metadata into the banks table.
    """
    print("Inserting banks metadata...")
    insert_query = """
    INSERT INTO banks (bank_id, bank_name, app_name)
    VALUES (%s, %s, %s)
    ON CONFLICT (bank_id) DO UPDATE 
    SET bank_name = EXCLUDED.bank_name, app_name = EXCLUDED.app_name;
    """
    for bank in BANKS_METADATA:
        cursor.execute(insert_query, (bank["bank_id"], bank["bank_name"], bank["app_name"]))

def insert_reviews(cursor, df):
    """
    Inserts reviews into the reviews table in bulk.
    """
    print(f"Inserting {len(df)} reviews...")
    
    # Map 'bank_name' column to database 'bank_id'
    df['bank_id'] = df['bank_name'].map(BANK_NAME_MAP)
    
    # Select columns matching the table schema
    # Table columns: review_id, bank_id, review_text, rating, review_date, sentiment_label, sentiment_score, identified_theme, source
    records = df[[
        'review_id', 'bank_id', 'review_text', 'rating', 'date', 
        'sentiment_label', 'sentiment_score', 'identified_theme', 'source'
    ]].values.tolist()
    
    insert_query = """
    INSERT INTO reviews (
        review_id, bank_id, review_text, rating, review_date, 
        sentiment_label, sentiment_score, identified_theme, source
    ) VALUES %s
    ON CONFLICT (review_id) DO NOTHING;
    """
    
    execute_values(cursor, insert_query, records)

def main():
    csv_path = os.path.join("data", "analyzed_reviews.csv")
    if not os.path.exists(csv_path):
        print(f"Error: Analyzed reviews file not found at {csv_path}", file=sys.stderr)
        sys.exit(1)
        
    df = pd.read_csv(csv_path)
    
    print("Connecting to PostgreSQL...")
    conn = connect_db()
    if not conn:
        print("Could not connect to database. Please make sure the PostgreSQL instance is running and configured.", file=sys.stderr)
        print("Note: Skipping execution but script is ready to use.", file=sys.stderr)
        sys.exit(0)
        
    try:
        with conn:
            with conn.cursor() as cursor:
                # 1. Insert bank metadata
                insert_banks(cursor)
                
                # 2. Insert reviews
                insert_reviews(cursor, df)
                
        print("Successfully loaded all reviews into the database!")
    except Exception as e:
        print(f"Database error during load: {e}", file=sys.stderr)
        sys.exit(1)
    finally:
        conn.close()

if __name__ == "__main__":
    main()
