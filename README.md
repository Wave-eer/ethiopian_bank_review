# Ethiopian Banks Reviews Scraper & Sentiment Analysis

This project collects, cleans, and analyzes customer reviews from the Google Play Store for three major Ethiopian banks:
1. **Commercial Bank of Ethiopia (CBE)** - App ID: `et.com.cbe.superapp`
2. **Bank of Abyssinia (BOA)** - App ID: `com.boa.mobile`
3. **Dashen Bank** - App ID: `com.dashen.mobile`

It implements data collection, text preprocessing, VADER-based sentiment analysis, and TF-IDF thematic keyword extraction.

## Project Structure
```text
ethiopian_banks_reviews/
├── .github/
│   └── workflows/
│       └── unittests.yml       # CI/CD configuration to run unit tests
├── data/                       # Scraped and processed CSV data (git-ignored)
├── notebooks/                  # Jupyter notebooks for exploration and analysis
├── scripts/
│   ├── scrape_reviews.py       # Scrapes reviews from Google Play Store
│   ├── preprocess_data.py      # Cleans reviews (dedupes, drops missing values, formats date)
│   └── sentiment_thematic_analysis.py # Performs VADER sentiment analysis and TF-IDF
├── src/
│   └── preprocessing.py        # Reusable preprocessing library function
├── tests/
│   └── test_preprocessing.py   # Unit tests for the preprocessing stage
├── .gitignore                  # Prevents committing datasets, virtual envs, etc.
├── requirements.txt            # Project Python dependencies
└── README.md                   # Project documentation
```

## Setup and Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run tests to ensure everything is configured properly:
   ```bash
   pytest
   ```

## Scraping Methodology & Date Range
- **Source:** Google Play Store reviews accessed programmatically via the `google-play-scraper` Python package.
- **Languages:** Focuses primarily on reviews available in the default locale context.
- **Date Range:** The reviews represent the most recent customer reviews spanning back through the historical limit of the API's retrieval scope (typically up to the last 250 latest reviews per app, or approximately the last several months up to the current date).
- **Target Fields Collected:**
  - `review_id`: Unique review ID (hash)
  - `review_text`: The body of the review
  - `rating`: Star rating (1 to 5)
  - `date`: Timestamp normalized to `YYYY-MM-DD`
  - `bank_name`: Identified target bank
  - `source`: Platform source ("Google Play Store")

## Scraping Limitations
- **API Pagination Limits:** Google Play Store pagination limits how far back reviews can be fetched reliably in a single run (capped at standard query count sizes to prevent timeouts).
- **Language / Encoding:** Some reviews are written in Amharic, Latinized Amharic, or English, causing mix-ups in sentiment analysis dictionaries (VADER is primarily tuned for English).
- **Locale Bias:** Play Store reviews vary depending on country IP or user settings; results are targeted with US/Global filters to maximize retrieval consistency.

## Usage
### 1. Scraping
Run the scraping script:
```bash
python scripts/scrape_reviews.py
```
This writes raw data to `data/raw_reviews.csv`.

### 2. Preprocessing
Clean the raw data:
```bash
python scripts/preprocess_data.py
```
This removes duplicate reviews by ID, filters out empty reviews, formats the dates into `YYYY-MM-DD`, and outputs `data/preprocessed_reviews.csv`.

### 3. Sentiment & Thematic Analysis
Run the sentiment and theme analysis:
```bash
python scripts/sentiment_thematic_analysis.py
```
This runs VADER sentiment analysis to compute compound scores and classifies reviews as Positive, Negative, or Neutral. It then runs TF-IDF keyword extraction per bank to highlight common user themes, saving the final table to `data/analyzed_reviews.csv`.
