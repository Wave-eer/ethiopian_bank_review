#!/usr/bin/env python3
"""
Task 4: Visualization and Insights Generator
Reads preprocessed & analyzed reviews, generates Seaborn/Matplotlib plots,
and outputs a summary of findings.
"""

import os
import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for publication-quality visuals
sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 12, 'figure.titlesize': 16})

def plot_sentiment_distribution(df, output_dir):
    """
    Plots the distribution of sentiment labels by bank.
    """
    print("Generating Sentiment Distribution Plot...")
    plt.figure(figsize=(10, 6))
    
    # Custom color palette matching premium design aesthetics
    colors = {"Positive": "#2ec4b6", "Neutral": "#ffbf00", "Negative": "#e71d36"}
    
    ax = sns.countplot(
        data=df,
        x="bank_name",
        hue="sentiment_label",
        palette=colors,
        edgecolor="black",
        linewidth=0.8
    )
    
    plt.title("Customer Sentiment Distribution by Ethiopian Bank")
    plt.xlabel("Bank Name")
    plt.ylabel("Number of Reviews")
    plt.legend(title="Sentiment", loc="upper right")
    plt.tight_layout()
    
    plot_path = os.path.join(output_dir, "sentiment_distribution.png")
    plt.savefig(plot_path, dpi=300)
    plt.close()
    print(f"Saved sentiment plot to {plot_path}")

def plot_theme_frequency(df, output_dir):
    """
    Plots the frequency of identified themes by bank.
    """
    print("Generating Theme Frequency Plot...")
    plt.figure(figsize=(12, 7))
    
    ax = sns.countplot(
        data=df,
        y="identified_theme",
        hue="bank_name",
        palette="viridis",
        edgecolor="black",
        linewidth=0.8
    )
    
    plt.title("Distribution of Customer Feedback Themes by Bank")
    plt.xlabel("Number of Reviews")
    plt.ylabel("Identified Theme")
    plt.legend(title="Bank", loc="lower right")
    plt.tight_layout()
    
    plot_path = os.path.join(output_dir, "theme_frequency.png")
    plt.savefig(plot_path, dpi=300)
    plt.close()
    print(f"Saved theme frequency plot to {plot_path}")

def main():
    csv_path = os.path.join("data", "analyzed_reviews.csv")
    if not os.path.exists(csv_path):
        print(f"Error: Analyzed reviews file not found at {csv_path}", file=sys.stderr)
        sys.exit(1)
        
    df = pd.read_csv(csv_path)
    
    # Ensure output directory for images exists
    image_dir = os.path.join("notebooks", "images")
    os.makedirs(image_dir, exist_ok=True)
    
    # Generate plots
    plot_sentiment_distribution(df, image_dir)
    plot_theme_frequency(df, image_dir)
    
    # Output quick database insights
    print("\n=== Dataset Insights ===")
    print(f"Total processed reviews: {len(df)}")
    print("\nMean Star Rating by Bank:")
    print(df.groupby('bank_name')['rating'].mean().round(2))
    
    print("\nSentiment Label Counts by Bank:")
    print(df.groupby(['bank_name', 'sentiment_label']).size().unstack(fill_value=0))

if __name__ == "__main__":
    main()
