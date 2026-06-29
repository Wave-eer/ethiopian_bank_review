#!/usr/bin/env python3
"""
Performs:
1. Sentiment analysis using VADER.
2. Thematic analysis (keyword extraction) using TF-IDF.
3. Theme identification using the modular NLP Pipeline.

Saves output to 'data/analyzed_reviews.csv'.
"""

import os
import sys
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer

# Import the NLP pipeline
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.nlp_pipeline import process_text

# Theme mapping based on key lemma keywords (3-5 themes per bank)
THEME_KEYWORDS = {
    "App Performance": {"slow", "crash", "freeze", "load", "speed", "lag", "bug", "error", "fail", "network", "server"},
    "Transactions & Payments": {"transfer", "money", "pay", "send", "receive", "transaction", "birr", "deposit", "withdraw"},
    "UI & UX Design": {"easy", "simple", "interface", "design", "clean", "update", "screen", "feature", "navigate"},
    "Customer Support": {"support", "help", "service", "customer", "staff", "branch", "call", "agent", "response"}
}

def identify_theme(text):
    """
    Identifies the review theme using lemmatized tokens from the NLP Pipeline.
    If no keywords match, defaults to 'General Feedback'.
    """
    lemmas = process_text(text)
    
    # Count keyword occurrences for each theme
    theme_scores = {theme: 0 for theme in THEME_KEYWORDS}
    for lemma in lemmas:
        for theme, keywords in THEME_KEYWORDS.items():
            if lemma in keywords:
                theme_scores[theme] += 1
                
    # Find the theme with the highest score
    best_theme = max(theme_scores, key=theme_scores.get)
    if theme_scores[best_theme] > 0:
        return best_theme
    return "General Feedback"

def run_sentiment_analysis(df):
    """
    Performs sentiment analysis using VADER.
    """
    print("Running Sentiment Analysis...")
    analyzer = SentimentIntensityAnalyzer()
    
    scores = []
    labels = []
    
    for text in df['review_text']:
        pol_scores = analyzer.polarity_scores(str(text))
        compound = pol_scores['compound']
        scores.append(compound)
        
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
    banks = df['bank_name'].unique()
    
    for bank in banks:
        print(f"\n--- Top Keywords for {bank} ---")
        bank_reviews = df[df['bank_name'] == bank]['review_text'].tolist()
        
        if len(bank_reviews) < 2:
            print("Not enough reviews to perform TF-IDF.")
            continue
            
        # Use modular NLP pipeline output to join tokens for vectorization
        processed_corpus = [" ".join(process_text(r)) for r in bank_reviews]
        
        vectorizer = TfidfVectorizer(max_features=20)
        tfidf_matrix = vectorizer.fit_transform(processed_corpus)
        
        feature_names = vectorizer.get_feature_names_out()
        sums = tfidf_matrix.sum(axis=0)
        data = []
        for col, term in enumerate(feature_names):
            data.append((term, sums[0, col]))
            
        ranking = pd.DataFrame(data, columns=['term', 'rank'])
        ranking = ranking.sort_values('rank', ascending=False)
        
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
    
    # Run theme identification using NLP Pipeline mapping
    print("Identifying themes using modular NLP Pipeline...")
    df['identified_theme'] = df['review_text'].apply(identify_theme)
    
    # Document distribution of themes per bank
    print("\nTheme distribution by bank:")
    print(df.groupby(['bank_name', 'identified_theme']).size().unstack(fill_value=0))
    
    # Run thematic analysis (TF-IDF keyword extraction)
    run_thematic_analysis(df)
    
    # Save the output
    df.to_csv(output_path, index=False)
    print(f"\nSaved analyzed reviews to {output_path}")

if __name__ == "__main__":
    main()
