#!/usr/bin/env python3
"""
Performs:
1. Sentiment analysis using VADER (vaderSentiment).
2. Thematic analysis (keyword extraction) using TF-IDF (scikit-learn).
Saves output to 'data/analyzed_reviews.csv'.
"""

import os
import sys
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer

def run_sentiment_analysis(df):
    """
    Performs sentiment analysis using VADER.
    Adds 'sentiment_score' and 'sentiment_label' columns to the dataframe.
    """
    print("Running Sentiment Analysis...")
    analyzer = SentimentIntensityAnalyzer()
    
    scores = []
    labels = []
    
    for text in df['review_text']:
        # VADER polarity score dictionary: {'neg', 'neu', 'pos', 'compound'}
        pol_scores = analyzer.polarity_scores(text)
        compound = pol_scores['compound']
        scores.append(compound)
        
        # Label classification based on compound score
        if compound >= 0.05:
            labels.append("Positive")
        elif compound <= -0.05:
            labels.append("Negative")
        else:
            labels.append("Neutral")
            
    df['sentiment_score'] = scores
    df['sentiment_label'] = labels
    return df

def run_thematic_analysis(df):
    """
    Extracts top keywords using TF-IDF for each bank.
    """
    print("\nRunning Thematic Analysis (TF-IDF)...")
    
    # We want to extract keywords for each unique bank
    banks = df['bank_name'].unique()
    
    for bank in banks:
        print(f"\n--- Top Keywords for {bank} ---")
        bank_reviews = df[df['bank_name'] == bank]['review_text'].tolist()
        
        if len(bank_reviews) < 2:
            print("Not enough reviews to perform TF-IDF.")
            continue
            
        # Use TfidfVectorizer with English stop words
        vectorizer = TfidfVectorizer(stop_words='english', max_features=20)
        tfidf_matrix = vectorizer.fit_transform(bank_reviews)
        
        # Get feature names (words)
        feature_names = vectorizer.get_feature_names_out()
        
        # Sum TF-IDF scores for each word across all reviews of this bank
        sums = tfidf_matrix.sum(axis=0)
        data = []
        for col, term in enumerate(feature_names):
            data.append((term, sums[0, col]))
            
        # Sort words by TF-IDF score
        ranking = pd.DataFrame(data, columns=['term', 'rank'])
        ranking = ranking.sort_values('rank', ascending=False)
        
        # Print top 10 keywords
        top_10 = ranking.head(10)
        for idx, row in top_10.iterrows():
            print(f"  {row['term']}: {row['rank']:.4f}")

def main():
    input_path = os.path.join("data", "preprocessed_reviews.csv")
    output_path = os.path.join("data", "analyzed_reviews.csv")
    
    if not os.path.exists(input_path):
        print(f"Error: Preprocessed data file not found at {input_path}", file=sys.stderr)
        sys.exit(1)
        
    df = pd.read_csv(input_path)
    print(f"Loaded {len(df)} reviews from {input_path}")
    
    # Run sentiment analysis
    df = run_sentiment_analysis(df)
    
    # Run thematic analysis (TF-IDF keyword extraction)
    run_thematic_analysis(df)
    
    # Save the output
    df.to_csv(output_path, index=False)
    print(f"\nSaved analyzed reviews to {output_path}")

if __name__ == "__main__":
    main()
